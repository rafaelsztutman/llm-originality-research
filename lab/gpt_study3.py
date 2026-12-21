"""Run with python3 -B lab/gpt_study3.py dry|mock|probe|pilot|kept|batch|score.
For D use follow or follow-score with --model gpt-6.2-astra.
Run pilot and batch only after the corresponding approval in docs/gpt-plan.md.
"""
import argparse
from collections import Counter
from contextlib import redirect_stdout
import fcntl
from http.server import BaseHTTPRequestHandler, HTTPServer
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import threading
import time
from unittest.mock import patch

import families as F
import study3 as S
import study3report as R
from study3extra import kind
from study3follow import exact_interval

MODELS = {'gpt-6.3-astra': ('medium', 'high', 'gpt'),
          'gpt-6.2-astra': ('low', 'medium', 'gpt-6.2-astra')}
MODEL = 'gpt-6.3-astra'
VERSION = 'codex-cli 0.171.0-alpha.13.2'
BASE, HIGH, PREFIX = MODELS[MODEL]
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results'
SCORE = OUT / 'gpt-score.txt'
ARMS = {'plain': (8, BASE), 'plain_high': (4, HIGH), 'beat': (4, BASE)}
DISABLE = """shell_tool unified_exec apps plugins multi_agent multi_agent_v2 memories hooks
image_generation view_image sleep_tool goals browser_use computer_use skill_search
code_mode code_mode_only enable_request_compression""".split()
ENV = {k: os.environ[k] for k in ('PATH', 'HOME', 'CODEX_HOME', 'TMPDIR', 'LANG') if k in os.environ}
HOME = Path(ENV.get('CODEX_HOME', Path.home() / '.codex'))


def require(ok, why):
    if not ok:
        raise SystemExit(why)


C_BEAT = dict(queens=4, no3line=3, addchain=4, spread=4, heilbronn=4, snake=3, divchain=4)
EFFORTS = ('high', 'xhigh')


def spec(part, tasks):
    arms = ARMS if part == 'batch' else {'plain': (3, BASE)}
    if part == 'follow':
        arms = {f'plain_{e}': (4, e) for e in EFFORTS}
    return [dict(id=f'{PREFIX}-{part}-{t}-{a}-{i}', part=part, task=t, model=MODEL,
                 arm=a, effort=e, sample=i)
            for t in tasks for a, (n, e) in arms.items() for i in range(n)]


def catalog():
    models = json.loads((HOME / 'models_cache.json').read_text())['models']
    visible = sorted((m for m in models if m['visibility'] == 'list'), key=lambda m: m['priority'])
    rank = list(MODELS).index(MODEL)
    require([m['slug'] for m in visible[:rank + 1]] == list(MODELS)[:rank + 1], 'Catalogue changed')
    m = visible[rank]
    levels = [x['effort'] for x in m['supported_reasoning_levels']]
    require(m['slug'] == MODEL and m['default_reasoning_level'] == BASE and
            BASE in levels and levels[levels.index(BASE) + 1:][:1] == [HIGH], 'Catalogue changed')
    m.update(multi_agent_version=None, shell_type='disabled', apply_patch_tool_type=None,
             experimental_supported_tools=[], node_repl_disabled=True, tool_mode='direct',
             supports_search_tool=False)
    return dict(models=[m])


def command(cat, effort, extra=()):
    args = ['codex', 'exec', '--ignore-user-config', '--strict-config', '--ephemeral',
            '--skip-git-repo-check', '--json', '-s', 'read-only', '-m', MODEL]
    for setting in [*extra, f'model_catalog_json={json.dumps(str(cat))}',
                    'tools.experimental_request_user_input.enabled=false',
                    'tools.update_plan.enabled=false', 'web_search="disabled"',
                    f'model_reasoning_effort="{effort}"']:
        args += ['-c', setting]
    for feature in DISABLE:
        args += ['--disable', feature]
    return args + ['-']


def mock(data, efforts):
    """No auth or upstream. Inspect both old and incremental tool declarations."""
    seen = []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            tools = list(body.get('tools', []))
            for item in body['input']:
                tools.extend(item.get('tools', []))
            seen.append((body['model'], body['reasoning']['effort'], len(tools)))
            self.send_error(400)

    with HTTPServer(('127.0.0.1', 0), Handler) as server, tempfile.TemporaryDirectory() as tmp:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        cat = Path(tmp) / 'catalog.json'
        cat.write_text(json.dumps(data))
        settings = ['model_provider="offline"', 'model_providers.offline.name="offline"',
                    f'model_providers.offline.base_url="http://127.0.0.1:{server.server_port}/v1"',
                    'model_providers.offline.wire_api="responses"']
        for e in efforts:
            with tempfile.TemporaryDirectory() as cwd:
                subprocess.run(command(cat, e, settings), cwd=cwd, input=b'Offline check',
                               env=dict(PATH=ENV['PATH'], HOME=tmp, CODEX_HOME=tmp),
                               capture_output=True, timeout=30)
        server.shutdown()
    require(seen == [(MODEL, e, 0) for e in efforts], 'STOP: cannot verify empty tool lists')


def clean(text):
    text = text.replace(str(Path.home()), 'HOME')
    return re.sub(r'(?i)(?:/(?:users|home)/[^/\s]+|[\w.+-]+@[\w.-]+|'
                  r'[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}|'
                  r'(?:session|thread|bearer|token|api[_-]?key)[\s":=_-]+[\w.~-]+|'
                  r'(?:sk-|eyJ)[\w.-]+|(?=[a-z0-9_-]*[a-z])[a-z0-9_-]{32,}(?:\.[\w-]+){0,2})', 'SESSION', text)


def checked_clean(text, field):
    saved = clean(text)
    require(F.claims(text) == F.claims(saved), f'STOP: cleaning changed {field} claims')
    if field == 'prompt':
        # claims() returns only the last three. Protect every shown draft too.
        def all_claims(value):
            return [c for line in value.splitlines() for c in F.claims(line)]
        require(all_claims(text) == all_claims(saved), 'STOP: cleaning changed draft claims')
    return saved


def inspect_log(raw, err, rc, seconds):
    trace, messages, usage = [], [], {}
    errors = [err.decode(errors='replace')]
    for line in raw.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            raise SystemExit('VOID: malformed event log') from None
        name = event.get('type')
        if name in ('item.started', 'item.updated', 'item.completed'):
            item = event['item']
            typ = item.get('type')
            require(typ in ('agent_message', 'reasoning'), 'VOID: tool or unknown item')
            if name == 'item.completed' and typ == 'agent_message' and item.get('phase') != 'commentary':
                messages.append(item['text'])
            name += '/' + typ
        elif name == 'turn.completed':
            usage = {k: v for k, v in event['usage'].items()
                     if k in ('input_tokens', 'cached_input_tokens', 'output_tokens',
                              'reasoning_output_tokens') and type(v) is int}
        elif name in ('error', 'turn.failed'):
            errors.append(json.dumps(event))
        else:
            require(name in ('thread.started', 'turn.started'), 'VOID: unexpected event')
        trace.append(name)
    error = ' '.join(errors).lower()
    if re.search(r'usage.limit|limit.reached|rate.limit|quota|429\b|hit your limit|out of credits', error):
        raise SystemExit('STOP: possible subscription limit, no attempt counted')
    require(trace and trace[0] == 'thread.started' and trace.count('thread.started') == 1
            and trace.count('turn.started') <= 1 and trace.count('turn.completed') <= 1,
            'STOP: cannot verify call log')
    complete = trace[-1] == 'turn.completed' and trace.count('turn.completed') == 1
    refused = bool(re.search(r'refus|safeguard|usage policy|content.filter|safety.block|policy.violation', error))
    result = messages[-1] if complete and messages and not refused else None
    if result and result.strip():
        require('output_tokens' in usage and trace.count('turn.started') == 1, 'STOP: incomplete usage or log')
        result = checked_clean(result, 'reply')
    else:
        result = None
    return dict(type='result', result=result, is_error=result is None, returncode=rc,
                stop_reason='refusal' if refused else 'end_turn' if result else 'failed',
                wall_seconds=round(seconds, 3), usage=usage, num_turns=trace.count('turn.started'),
                modelUsage={MODEL: dict(outputTokens=usage.get('output_tokens'))}, events=trace)


def call(data, prompt, effort, timeout):
    with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as cwd:
        require(ROOT not in Path(cwd).resolve().parents and not os.listdir(cwd), 'Unsafe call directory')
        cat = Path(tmp) / 'catalog.json'
        cat.write_text(json.dumps(data))
        start = time.monotonic()
        try:
            p = subprocess.run(command(cat, effort), input=prompt.encode(), capture_output=True,
                               cwd=cwd, env=ENV, timeout=timeout)
            raw, err, rc = p.stdout, p.stderr, p.returncode
        except subprocess.TimeoutExpired as exc:
            raw, err, rc = exc.stdout or b'', exc.stderr or b'', -1
        return inspect_log(raw, err, rc, time.monotonic() - start)


def preflight(efforts=None):
    for args, expected in [(['--version'], VERSION), (['login', 'status'], 'Logged in using ChatGPT')]:
        p = subprocess.run(['codex', *args], capture_output=True, env=ENV, text=True)
        require(p.returncode == 0 and expected in (p.stdout + p.stderr).splitlines(), 'Check CLI or login')
    data = catalog()
    efforts = efforts or (BASE, HIGH)
    require(set(efforts) <= {v['effort'] for v in data['models'][0]['supported_reasoning_levels']},
            'Unsupported effort')
    mock(data, efforts)
    return data


def path(part):
    return OUT / f'{PREFIX}-{part}.jsonl'


def history(part, calls):
    file = path(part)
    rows = list(map(json.loads, file.read_text().splitlines())) if file.exists() else []
    done, tries = {}, Counter()
    for r in rows:
        i = r['id']
        require(len(done) <= len(calls) and tries[i] < 2 and
                (i not in done or (not S.usable(done[i]) and not S.refused(done[i]))),
                'Invalid repeat')
        idx = len(done) - int(i in done)
        require(idx < len(calls) and all(r[k] == v for k, v in calls[idx].items()), 'Unexpected record')
        if idx:
            prev = calls[idx - 1]
            require(not S.open_calls([prev], done, tries), 'Unfinished earlier slot')
        done[i] = r
        tries[i] += 1
    return rows, done, tries


def complete(part, calls):
    rows, done, tries = history(part, calls)
    require(not R.missing(calls, done, tries), 'Incomplete collection. No scoring.')
    return rows, done


def kept():
    calls = spec('pilot', F.TASKS)
    _, done = complete('pilot', calls)
    # Adapt only model, record source and the units of the pilot limit.
    with patch.object(S, 'MODELS', (MODEL,)), patch.object(S, 'load', return_value=done), \
            patch.object(S, 'cost', lambda rs: sum(map(S.out_tokens, rs))), \
            patch.object(S, 'PILOT_CALL_LIMIT', 50000):
        tasks = S.kept_tasks(S.pilot_table(), (MODEL,))[0]
    estimate = sum(S.out_tokens(r) for r in done.values() if r['task'] in tasks) * 60 / 3
    return tasks, round(estimate)


def status(rows):
    refused = sum(map(S.refused, rows))
    failed = sum(not S.usable(r) for r in rows) - refused
    missing = sum('output_tokens' not in r['reply']['usage'] for r in rows)
    print(f'{len(rows)} calls, {failed} failed, {refused} refused, '
          f'{sum(map(S.out_tokens, rows))} output tokens ({missing} unknown), '
          f"{sum(r['reply']['wall_seconds'] for r in rows):.1f} seconds", flush=True)


def check_follow_limit(rows):
    require(sum(map(S.out_tokens, rows)) <= 1_500_000, 'STOP: follow-up exceeded 1,500,000 output tokens')


def run(part, calls, data):
    rows, done, tries = history(part, calls)
    if part == 'follow':
        check_follow_limit(rows)
    plain = {(r['task'], MODEL, r['sample']): r for r in done.values() if r['arm'] == 'plain'}
    for c in calls:
        i = c['id']
        while S.open_calls([c], done, tries):
            prompt, prior = S.prompt_for(c, plain)
            require(prompt is not None, 'STOP: fewer than three usable drafts')
            try:
                recorded = checked_clean(prompt, 'prompt')
                reply = call(data, prompt, c['effort'], 1800 if part == 'pilot' else 3600)
            except SystemExit as exc:
                raise SystemExit(f'{i} attempt {tries[i] + 1}: {exc}') from None
            r = dict(c, prompt=recorded, prior_ids=prior, reply=reply, system='Codex default',
                     attempt=tries[i] + 1)
            with path(part).open('a') as f:
                f.write(json.dumps(r) + '\n')
                f.flush()
                os.fsync(f.fileno())
            done[i] = r
            tries[i] += 1
            rows.append(r)
            if c['arm'] == 'plain':
                plain[c['task'], MODEL, c['sample']] = r
            status(rows)
            if part == 'follow':
                check_follow_limit(rows)
            if len(rows) >= 3 and not any(map(S.usable, rows[-3:])):
                raise SystemExit('STOP: three consecutive failures')


def report(tasks, calls, rows, done):
    vals = {c['id']: R.judged(done[c['id']], c['task']) for c in calls}
    print(MODEL, VERSION, BASE, HIGH)
    print('Descriptive, uncorrected. Output includes reasoning and selected draft calls.')
    status(rows)
    extra = [r for r in rows if r is not done[r['id']]]
    print('Superseded attempts')
    status(extra)
    table, figures = [], {}
    for t in tasks:
        groups = {a: [c for c in calls if c['task'] == t and c['arm'] == a] for a in ARMS}
        figures[t] = R.task_figures(t, groups, vals, done)
        for a, group in groups.items():
            f = figures[t][a]
            kinds = Counter(kind(t, vals[c['id']], [vals[p['id']] for p in groups['plain']
                                                    if p['id'] != c['id']]) for c in group)
            rs = [done[c['id']] for c in group]
            f.update(count=round(f['original'] * f['n']), best=kinds['best'], above=kinds['above'],
                     refused=sum(map(S.refused, rs)),
                     unknown=sum('output_tokens' not in r['reply']['usage'] for r in rs))
    for t in [*tasks, 'all']:
        for a in ARMS:
            fs = [figures[x][a] for x in (tasks if t == 'all' else [t])]
            def total(key):
                return sum(f[key] for f in fs)
            table.append([t, a, f"{total('count')} of {total('n')}", R._mean([f['gap'] for f in fs]),
                          total('best'), total('above'), total('refused'), total('unknown'),
                          total('tokens_d') / len(fs)])
    R.show(['task', 'arm', 'original', 'gap', 'best', 'above', 'refused', 'unknown', 'mean out*'], table)
    print('* Recorded tokens only. Means with unknown usage are lower bounds.')
    high = sum(figures[t]['plain_high']['tokens_d'] for t in tasks)
    if high:
        print('Beat / raised recorded output ratio', sum(figures[t]['beat']['tokens_d'] for t in tasks) / high)
    ds = [[figures[t]['beat']['original'] - figures[t][a]['original'] for t in tasks]
          for a in ('plain', 'plain_high')]
    if len(tasks) == 6:
        print('Six tasks, descriptive only. No confirming tests.')
        print('Beat minus plain and beat minus raised means', *map(R._mean, ds))
        return
    for j, d in enumerate(ds, 1):
        mean, p = R._mean(d), S.signflip(d)
        if j == 1:
            label, effort = 'sole confirming test', BASE
            verdict = 'confirmed' if p < .05 and mean > 0 else 'not shown to improve'
        else:
            label, effort = 'secondary', HIGH
            verdict = 'not shown to differ' if p >= .05 else 'higher' if mean > 0 else 'lower'
        print(f'G{j} ({label}, uncorrected) beat minus plain at {effort} over {len(tasks)} tasks, '
              f'mean {mean}, p {p}, individual 95% interval {exact_interval(d)}, {verdict}')


def follow_match(means):
    return next((e for e in EFFORTS if means[e] >= 9230), 'xhigh')


def follow_report(rows, done):
    groups = {e: [r for r in done.values() if r['effort'] == e] for e in EFFORTS}
    means = {e: sum(map(S.out_tokens, group)) / len(group) for e, group in groups.items()}
    matched = follow_match(means)
    print(MODEL, VERSION, 'Follow-up decided after scoring the batch.')
    status(rows)
    print('Superseded attempts')
    status([r for r in rows if r is not done[r['id']]])
    print('Beat including drafts at C averaged 9229.964 output tokens. Threshold 9230.')
    print('Selected', matched)
    if means[matched] < 9230:
        print('Neither arm reached the target. Tokens are unequal.')
    # Recover case values only. No batch originality, gap, tests or report are recomputed.
    pools = {t: [] for t in C_BEAT}
    _, batch = complete('batch', spec('batch', C_BEAT))
    for r in batch.values():
        if r['arm'] == 'plain':
            pools[r['task']].append(R.judged(r, r['task']))
    require(all(len(pool) == 8 for pool in pools.values()), 'Incomplete plain reference')
    counts = {e: Counter() for e in EFFORTS}
    for e, group in groups.items():
        for r in group:
            t = r['task']
            counts[e][t] += S.original(t, R.judged(r, t), pools[t])
        label = 'matched' if e == matched else 'descriptive only'
        missing = sum('output_tokens' not in r['reply']['usage'] for r in group)
        print(f'{e} ({label}), {sum(counts[e].values())} of 28 original, mean recorded output '
              f'{means[e]}, {missing} unknown, {sum(map(S.refused, group))} refused')
    print('Original replies out of four per task, descriptive and uncorrected')
    R.show(['task', 'beat at C', *EFFORTS],
           [[t, n, *(counts[e][t] for e in EFFORTS)] for t, n in C_BEAT.items()])
    diffs = [(n - counts[matched][t]) / 4 for t, n in C_BEAT.items()]
    mean, p = R._mean(diffs), S.signflip(diffs)
    verdict = 'not shown to differ' if p >= .05 else 'higher' if mean > 0 else 'lower'
    print(f'G3 (secondary, uncorrected) beat minus plain at {matched} over seven tasks, '
          f'mean {mean}, exact two-sided p {p}, 95% interval {exact_interval(diffs)}, {verdict}')


def follow(action):
    require(MODEL == 'gpt-6.2-astra', 'Use --model gpt-6.2-astra')
    target = OUT / f'{PREFIX}-follow-score.txt'
    require(not target.exists(), 'Follow-up already scored')
    calls = spec('follow', C_BEAT)
    if action == 'follow':
        run('follow', calls, preflight(EFFORTS))
        return
    rows, done = complete('follow', calls)
    check_follow_limit(rows)
    with redirect_stdout(io.StringIO()) as buf:
        follow_report(rows, done)
    with target.open('x') as f:
        f.write(buf.getvalue())
    print(buf.getvalue(), end='')


def select_model(model):
    global MODEL, BASE, HIGH, PREFIX, SCORE, ARMS
    MODEL = model
    BASE, HIGH, PREFIX = MODELS[model]
    SCORE = OUT / f'{PREFIX}-score.txt'
    ARMS = {'plain': (8, BASE), 'plain_high': (4, HIGH), 'beat': (4, BASE)}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action', choices='dry mock probe pilot kept batch score follow follow-score'.split())
    ap.add_argument('--descriptive-only', action='store_true', help='after approval for six tasks')
    ap.add_argument('--model', choices=MODELS, default=MODEL)
    args = ap.parse_args()
    select_model(args.model)
    action = args.action
    if action in ('follow', 'follow-score'):
        return follow(action)
    if action == 'dry':
        for part in ('pilot', 'batch'):
            calls = spec(part, F.TASKS)
            print(part, len(calls), 'planned' if part == 'pilot' else 'maximum, conditional on retention')
            for c in calls:
                print(c['id'], MODEL, c['effort'])
        return
    if action in ('mock', 'probe'):
        data = preflight()
        print('Offline tool lists empty at both efforts', flush=True)
        if action == 'probe':
            reply = call(data, 'What color is a ripe banana usually? Answer with one word.', BASE, 120)
            print(reply['events'], reply['usage'], reply['stop_reason'])
            require(not reply['is_error'], 'Probe failed')
        return
    if action == 'pilot':
        run('pilot', spec('pilot', F.TASKS), preflight())
        return
    tasks, estimate = kept()
    calls = spec('batch', tasks)
    if action == 'kept':
        print('Kept', len(tasks), *tasks)
        if len(tasks) == 6:
            print('G1 cannot pass Holm (0.03125 > 0.025). Run a descriptive batch only, without confirming tests?')
        print(f'{len(calls)} calls, estimated {estimate} output tokens' if len(tasks) >= 6 else 'Stop after pilot')
        return
    require(len(tasks) >= 6 and not SCORE.exists(), 'Too few tasks or score already exists')
    if action == 'batch':
        require((len(tasks) == 6) == args.descriptive_only, 'Six tasks require approval and --descriptive-only')
        run('batch', calls, preflight())
    else:
        rows, done = complete('batch', calls)
        with redirect_stdout(io.StringIO()) as buf:
            report(tasks, calls, rows, done)
        with SCORE.open('x') as f:
            f.write(buf.getvalue())
        print(buf.getvalue(), end='')


if __name__ == '__main__':
    with open(__file__) as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main()
