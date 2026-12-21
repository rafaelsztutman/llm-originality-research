"""Two after-the-fact counts on the installed-skill records. Neither is a planned test, and neither makes a model call.

  open   The open requests with no level named on the fourth frozen text (results/skilluse-fz4unnamed.jsonl), beside
         the earlier installed-skill batches' open-request replies: fit to the request's stated limits, overlap with the
         plain (no-skill) replies of the first installed-skill batch, and answers repeated across the three replies of
         one request and model.
  bound  Original replies on the two bound tasks (graphs, permutations) in every installed-skill record, by text,
         batch, model, task and arm, with the draft writers and program-writing subagents each call started; then the
         cells behind Opus's figures on permutations, side by side.
  all    Both, and the figures as results/skilluse-extra.json.

  python3 -B lab/skilluse_extra.py all > results/skilluse-extra.txt

The scoring is skilluse.py's (judge_bound, width, draft_writers, subagents, triggered, usable) and openlist.py's
(reply_items, parse_items, format_ok, tokens, same_b, same_c). Nothing here scores a reply in a new way.

Which file holds which text. The fz2, fz3 and fz4 records carry the hash of the text they were made on
(skill_sha256); the summary code checks it against FROZEN_SECOND, FROZEN_THIRD and FROZEN. The five calls on the first
frozen text carry no hash: they are the files skilluse.py names FZ_EARLIER, which skillfrozen-plan.md ("Second freeze",
point 3) says hold the calls of the first check. The first installed-skill batch (skilluse-plan.md) predates the
freezes, carries no hash, and its text was changed twice while it ran; its open part ran after both changes.
"""
import argparse
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openlist as O  # noqa: E402
import skilluse as S  # noqa: E402
from run import RESULTS  # noqa: E402

FIRST_FROZEN = "afac319b174a22f2ef0afe67d9d23f43fc50fcf12c4c3c6773c09cab4e66a523"   # skillfrozen-plan.md, "The frozen text"
TEXTS = {   # part -> (text, how it is known)
    "open": ("before the freezes", "skilluse-plan.md; no hash in the records"),
    "fz1scored": ("first frozen text", "skillfrozen-plan.md, Second freeze, point 3; no hash in the records"),
    "fz1unnamed": ("first frozen text", "skillfrozen-plan.md, Second freeze, point 3; no hash in the records"),
    "fzscored": ("second frozen text", "skill_sha256 in every record"),
    "fzunnamed": ("second frozen text", "skill_sha256 in every record"),
    "fz3scored": ("third frozen text", "skill_sha256 in every record"),
    "fz3unnamed": ("third frozen text", "skill_sha256 in every record"),
    "fz3nocap": ("third frozen text", "skill_sha256 in every record"),
    "fz4scored": ("fourth frozen text", "skill_sha256 in every record"),
    "fz4unnamed": ("fourth frozen text", "skill_sha256 in every record"),
}
HASH = {"first frozen text": FIRST_FROZEN, "second frozen text": S.FROZEN_SECOND, "third frozen text": S.FROZEN_THIRD,
        "fourth frozen text": S.FROZEN["SKILL.md"]}
OPEN_PARTS = ("open", "fzunnamed", "fz3unnamed", "fz4unnamed")
BOUND_PARTS = ("fz1scored", "fz1unnamed", "fzscored", "fzunnamed", "fz3scored", "fz3unnamed", "fz3nocap", "fz4scored",
               "fz4unnamed")
ARM_ORDER = ("no_skill", "max", "xhigh", "one_line", "unnamed", "l2", "l3", "l4")
# What the reviewer named, as phrases looked for in the replies' items (case ignored)
REVIEWER_PHRASES = (("opus", "names", "foxing"), ("opus", "gifts", "thirty sealed envelopes"),
                    ("opus", "gifts", "thirty sealed"), ("sonnet", "names", "reading week"))


def hashes_check():
    """Every record of a part carries the hash its text should have; the parts with no hash say so."""
    out = {}
    for part, (text, _) in TEXTS.items():
        got = {r.get("skill_sha256") for r in S.load(part).values()}
        out[part] = "no hash in the records" if got == {None} else (
            "all match" if got == {HASH.get(text)} else f"mismatch {sorted(map(str, got))}")
    return out


def arm_of(r):
    """The arm's label: the level asked for, the effort, or the arm itself."""
    if r.get("label"):
        return r["label"]
    if r["arm"] == "skill":
        return f"l{r['level']}"
    return r["arm"]


# ---------------------------------------------------------------- open requests

def plain_installed():
    """The plain replies of the first installed-skill batch: (request, model) -> [(id, items)]."""
    out = {}
    for r in S.load("open").values():
        if r["arm"] == "no_skill" and S.usable(r):
            out.setdefault((r["task"], r["model"]), []).append((r["id"], O.reply_items(r)))
    return out


def plain_earlier():
    """The plain pool the existing summaries use (openlist's batches), as summary_frozen builds it."""
    out = {}
    for b in ("pilot18", "batch18", "pilot19", "batch19", "batch21a"):
        for r in O.load(b).values():
            if r["arm"] in ("plain", "draft") and (r["reply"].get("result")):
                out.setdefault((r["req"], r["model"]), []).extend(O.tokens(i) for i in O.reply_items(r))
    return out


def numbered_lines(text):
    """The last run of numbered lines, whole: parse_items's run before it cuts an item at a colon or a dash.
    Used only to show where that cut hides words from the word limit."""
    runs, cur = [], []
    for line in (text or "").splitlines():
        m = O.ITEM.match(line.replace("**", "").replace("__", ""))
        if m:
            cur.append(m.group(2))
        elif line.strip():
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return runs[-1] if runs else []


def fit(r):
    """Fit to the stated limits, by format_ok, with what breaks it."""
    q = O.REQUESTS[r["task"]]
    items = O.reply_items(r)
    ok, why = O.format_ok(items, r["task"])
    long_ = [(i, len(i.split())) for i in items if len(i.split()) > q["words"]]
    keys = [O.tokens(i) for i in items]
    whole = numbered_lines(r["reply"]["result"])
    cut_long = [(w, len(w.split())) for w, i in zip(whole, items) if len(whole) == len(items)
                and len(w.split()) > q["words"] >= len(i.split())]
    return dict(fits=ok, why=why, items=len(items), asked=q["n"], word_limit=q["words"],
                over_word_limit=[f"{i} ({n} words)" for i, n in long_],
                repeated_item=len(set(keys)) != len(keys),
                over_limit_before_parser_cut=[f"{w} ({n} words)" for w, n in cut_long])


def overlap(items, pool, rule):
    """Share of items that match any pool item (share_in_pool), or None for a reply with no items."""
    return O.share_in_pool(items, pool, rule)


def repeated(replies, rule):
    """Answers found in 2 or 3 of a cell's replies: items joined when they match across two different replies."""
    nodes = [(k, it, O.tokens(it)) for k, items in enumerate(replies) for it in items]
    parent = list(range(len(nodes)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for a in range(len(nodes)):
        for b in range(a + 1, len(nodes)):
            if nodes[a][0] != nodes[b][0] and rule(nodes[a][2], nodes[b][2]):
                parent[root(a)] = root(b)
    groups = {}
    for i, n in enumerate(nodes):
        groups.setdefault(root(i), []).append(n)
    out = []
    for g in groups.values():
        k = len({n[0] for n in g})
        if k >= 2:
            out.append(dict(replies=k, items=sorted({n[1] for n in g})))
    share = (sum(1 for i, n in enumerate(nodes) if len({m[0] for m in groups[root(i)]}) >= 2) / len(nodes)
             if nodes else None)
    return sorted(out, key=lambda x: (-x["replies"], x["items"])), share


def open_cells():
    plain = plain_installed()
    earlier = plain_earlier()
    cells = []
    for part in OPEN_PARTS:
        recs = [r for r in S.load(part).values() if r["kind"] == "open"]
        keys = sorted({(arm_of(r), r["task"], r["model"]) for r in recs},
                      key=lambda k: (ARM_ORDER.index(k[0]), O.PILOT_REQS.index(k[1]), O.MODELS.index(k[2])))
        for arm, task, model in keys:
            rs = sorted([r for r in recs if (arm_of(r), r["task"], r["model"]) == (arm, task, model)],
                        key=lambda r: r["id"])
            ok = [r for r in rs if S.usable(r)]
            replies = []
            for r in ok:
                items = O.reply_items(r)
                own = [its for i, its in plain.get((task, model), []) if i != r["id"]]   # a plain reply is not its own bar
                pool = [p for its in own for p in its]
                both = [p for m in O.MODELS for i, its in plain.get((task, m), []) if i != r["id"] for p in its]
                replies.append(dict(
                    id=r["id"], items=items, fit=fit(r), skill_called=S.triggered(r),
                    plain_replies_in_pool=len(own),
                    overlap_b=overlap(items, pool, O.same_b), overlap_c=overlap(items, pool, O.same_c),
                    overlap_b_both_models=overlap(items, both, O.same_b),
                    overlap_b_earlier_pool=(sum(1 for i in items if any(O.same_b(O.tokens(i), q)
                                                                       for q in earlier.get((task, model), [])))
                                            / len(items) if items else None)))
            rep_b, share_b = repeated([x["items"] for x in replies], O.same_b)
            rep_c, share_c = repeated([x["items"] for x in replies], O.same_c)
            phrases = {p: sum(any(p in i.lower() for i in x["items"]) for x in replies)
                       for m, t, p in REVIEWER_PHRASES if (m, t) == (model, task)}
            mean = lambda k: (sum(x[k] for x in replies if x[k] is not None) / len([x for x in replies if x[k] is not None])
                              if any(x[k] is not None for x in replies) else None)
            cells.append(dict(part=part, text=TEXTS[part][0], arm=arm, task=task, model=model, calls=len(rs),
                              usable=len(ok), fits=sum(x["fit"]["fits"] for x in replies),
                              overlap_b=mean("overlap_b"), overlap_c=mean("overlap_c"),
                              overlap_b_both_models=mean("overlap_b_both_models"),
                              overlap_b_earlier_pool=mean("overlap_b_earlier_pool"),
                              repeated_b=rep_b, repeated_c=rep_c, repeated_share_b=share_b, repeated_share_c=share_c,
                              phrases=phrases, replies=replies))
    return cells


def pct(x):
    return "  -  " if x is None else f"{100 * x:3.0f}%"


def print_open(cells):
    print("OPEN REQUESTS (after the fact; no test)")
    print("  Fit: openlist.format_ok (number of items, every item within the word limit, no repeated item).")
    print("  Overlap: share of a reply's items that match an item of a plain (no-skill) reply of the first installed-skill")
    print("  batch (skilluse-open.jsonl, 3 replies per request and model), same request and same model, rule b (the same")
    print("  content words, as skilluse.py's summaries use) and rule c (half the content words, as opencells.py uses).")
    print("  A plain reply of that batch is scored against the other two only. 'b both' pools both models' plain replies.")
    print("  'b earlier' is the pool the existing summaries use (openlist's batches 18, 19 and 21a), for reference.")
    print("  Repeated: answers found in 2 or 3 of the cell's 3 replies (items joined across replies by the rule).")
    print()
    print(f"  {'part':10s} {'text':19s} {'arm':9s} {'request':6s} {'model':6s} fits  overlap b    c  b both b earlier"
          f"  repeated (b: in 2, in 3 | c: in 2, in 3)")
    for c in cells:
        b2 = sum(g["replies"] == 2 for g in c["repeated_b"])
        b3 = sum(g["replies"] == 3 for g in c["repeated_b"])
        c2 = sum(g["replies"] == 2 for g in c["repeated_c"])
        c3 = sum(g["replies"] == 3 for g in c["repeated_c"])
        print(f"  {c['part']:10s} {c['text']:19s} {c['arm']:9s} {c['task']:6s} {c['model']:6s} {c['fits']} of {c['usable']}"
              f"   {pct(c['overlap_b'])} {pct(c['overlap_c'])}  {pct(c['overlap_b_both_models'])}   "
              f"{pct(c['overlap_b_earlier_pool'])}     {b2}, {b3} | {c2}, {c3}")
    print()
    print("  Per arm, over its cells (mean of cell means; fits summed):")
    arms = {}
    for c in cells:
        arms.setdefault((c["part"], c["arm"]), []).append(c)
    for (part, arm), cs in arms.items():
        m = lambda k: sum(c[k] for c in cs if c[k] is not None) / len(cs)
        print(f"    {part:10s} {arm:9s} {len(cs)} cells: fits {sum(c['fits'] for c in cs)} of "
              f"{sum(c['usable'] for c in cs)}, overlap b {pct(m('overlap_b'))}, c {pct(m('overlap_c'))}, "
              f"b earlier pool {pct(m('overlap_b_earlier_pool'))}, items repeated in another reply of the cell "
              f"b {pct(m('repeated_share_b'))}, c {pct(m('repeated_share_c'))}, cells with an answer in 2 or 3 replies "
              f"(b) {sum(bool(c['repeated_b']) for c in cs)}, (c) {sum(bool(c['repeated_c']) for c in cs)}")
    print()
    print("  Replies that break a stated limit (format_ok), every part:")
    for c in cells:
        for x in c["replies"]:
            f = x["fit"]
            if not f["fits"]:
                print(f"    {x['id']}: {f['why']}; {f['items']} items (asked {f['asked']}); over {f['word_limit']} words: "
                      f"{f['over_word_limit'] or 'none'}" + ("; a repeated item" if f["repeated_item"] else ""))
    print("  Items cut by the parser at a colon or dash whose whole line is over the word limit (not counted by format_ok):")
    for c in cells:
        for x in c["replies"]:
            if x["fit"]["over_limit_before_parser_cut"]:
                print(f"    {x['id']}: {x['fit']['over_limit_before_parser_cut']}")
    print()
    print("  Fourth frozen text, each reply:")
    for c in cells:
        if c["part"] != "fz4unnamed":
            continue
        for x in c["replies"]:
            print(f"    {x['id']}: skill called {x['skill_called']}, fits {x['fit']['fits']} {x['fit']['why']}, "
                  f"overlap b {pct(x['overlap_b'])}, c {pct(x['overlap_c'])} (against {x['plain_replies_in_pool']} "
                  f"plain replies)")
        for rule in ("b", "c"):
            for g in c[f"repeated_{rule}"]:
                print(f"      repeated (rule {rule}) in {g['replies']} of {c['usable']}: {g['items']}")
        for p, n in c["phrases"].items():
            print(f"      phrase \"{p}\" in the items of {n} of {c['usable']} replies")


# ---------------------------------------------------------------- bound tasks

def bound_rows():
    """One row per call on graphs or permutations: the last attempt of each id, as the summaries count it."""
    rows = []
    for part in BOUND_PARTS:
        tries = S.attempts(part)
        for i, r in S.load(part).items():
            if r["kind"] != "bound" or r["task"] not in S.FZ_WORLDS:
                continue
            ok = S.usable(r)
            true, orig, fl = S.judge_bound(r) if ok else (0, False, False)
            dw, same = S.draft_writers(r)
            subs = S.subagents(r)
            rows.append(dict(part=part, text=TEXTS[part][0], id=i, model=r["model"], task=r["task"], arm=arm_of(r),
                             cap=r.get("cap"), effort=r.get("effort"), usable=ok, original=fl, original_with_rounding=orig,
                             claims_true=true, skill_called=S.triggered(r), subagents=subs, draft_writers=dw,
                             draft_writers_unchanged=same, program_subagents=subs - dw,
                             level_reported=S.level_reported(r) if ok else None,
                             won=round(S.width(r), 4) if ok and fl and r["task"] == "permutations" else None,
                             cost=(r.get("reply") or {}).get("total_cost_usd") or 0,
                             attempts=len(tries.get(i, [])),
                             cli=((r.get("init") or {}).get("claude_code_version")),
                             model_id=((r.get("init") or {}).get("model"))))
    return rows


def bound_cells(rows):
    keys = []
    for r in rows:
        k = (r["part"], r["model"], r["task"], r["arm"])
        if k not in keys:
            keys.append(k)
    keys.sort(key=lambda k: (BOUND_PARTS.index(k[0]), S.FZ_WORLDS.index(k[2]), k[1] != "sonnet", ARM_ORDER.index(k[3])))
    cells = []
    for k in keys:
        rs = [r for r in rows if (r["part"], r["model"], r["task"], r["arm"]) == k]
        ok = [r for r in rs if r["usable"]]
        cells.append(dict(part=k[0], text=TEXTS[k[0]][0], model=k[1], task=k[2], arm=k[3], calls=len(rs),
                          usable=len(ok), original=sum(r["original"] for r in rs),
                          original_with_rounding=sum(r["original_with_rounding"] for r in rs),
                          claims_true=sum(r["claims_true"] for r in ok), claims=S.K * len(ok),
                          skill_called=sum(r["skill_called"] for r in ok),
                          draft_writers=[r["draft_writers"] for r in ok],
                          calls_with_draft_writers=sum(r["draft_writers"] >= 1 for r in ok),
                          calls_with_three=sum(r["draft_writers"] >= 3 for r in ok),
                          calls_all_unchanged=sum(r["draft_writers"] >= 1 and r["draft_writers_unchanged"] == r["draft_writers"]
                                                  for r in ok),
                          calls_with_program_subagent=sum(r["program_subagents"] >= 1 for r in ok),
                          program_subagents=sum(r["program_subagents"] for r in ok),
                          caps=sorted({str(r["cap"]) for r in rs}), effort=sorted({str(r["effort"]) for r in rs}),
                          attempts=sum(r["attempts"] for r in rs),
                          median_cost=round(S.median([r["cost"] for r in ok]), 3)))
    return cells


def print_bound(rows, cells):
    print("BOUND TASKS: ORIGINAL REPLIES ACROSS THE SKILL'S TEXTS (after the fact; no test)")
    print("  Original: skilluse.judge_bound, rounding removed, against the same model's plain claims of the confirming")
    print("  batch, as every frozen-text summary counts it; out of the calls in the cell (a call with no usable reply")
    print("  counts as not original). 'rnd' is the count without removing rounding.")
    print("  Draft writers: skilluse.draft_writers, top-level subagents whose prompt does not mention python or script;")
    print("  'prog' counts the other top-level subagents (asked to write or run a program). In no-skill arms the same")
    print("  count is shown, though no skill asked for drafts there.")
    print(f"  CLI versions {sorted({str(r['cli']) for r in rows})}, model ids {sorted({str(r['model_id']) for r in rows})}")
    print()
    print(f"  {'part':10s} {'text':19s} {'model':6s} {'task':12s} {'arm':8s} original  rnd  claims true  skill  "
          f"drafts>=1  three  all unchanged  prog  draft writers per call   cap    median $")
    for c in cells:
        print(f"  {c['part']:10s} {c['text']:19s} {c['model']:6s} {c['task']:12s} {c['arm']:8s} {c['original']} of "
              f"{c['calls']}   {c['original_with_rounding']:3d}   {c['claims_true']:2d} of {c['claims']:2d}   "
              f"{c['skill_called']} of {c['usable']}   {c['calls_with_draft_writers']}       {c['calls_with_three']}      "
              f"{c['calls_all_unchanged']}            {c['calls_with_program_subagent']}  {str(c['draft_writers']):22s}  "
              f"{','.join(c['caps']):6s} {c['median_cost']:.3f}"
              + (f"  (effort {','.join(c['effort'])})" if c["effort"] != ["None"] else "")
              + (f"  ({c['usable']} usable)" if c["usable"] < c["calls"] else "")
              + (f"  ({c['attempts']} attempts)" if c["attempts"] > c["calls"] else ""))


def pooled(cells, **want):
    """Original over calls for the cells matching every field given (a value may be a tuple of choices)."""
    cs = [c for c in cells if all(c[k] in (v if isinstance(v, tuple) else (v,)) for k, v in want.items())]
    return sum(c["original"] for c in cs), sum(c["calls"] for c in cs)


def reviewer_bound(rows, cells):
    """The reviewer's two figures for permutations, each by model, and what the records show about those cells."""
    L = ("l2", "l3", "l4")
    out = {}
    for name, want in (
            ("second text, levels 2-4, both models", dict(part="fzscored", task="permutations", arm=L)),
            ("second text, levels 2-4, Opus", dict(part="fzscored", task="permutations", arm=L, model="opus")),
            ("second text, levels 2-4, Sonnet", dict(part="fzscored", task="permutations", arm=L, model="sonnet")),
            ("second text, levels 3-4, Opus", dict(part="fzscored", task="permutations", arm=("l3", "l4"), model="opus")),
            ("third text, level 4, Opus", dict(part="fz3scored", task="permutations", arm="l4", model="opus")),
            ("third text, levels 3-4, Sonnet (with cap)", dict(part="fz3scored", task="permutations", arm=("l3", "l4"),
                                                               model="sonnet")),
            ("third text, level 3, Sonnet, no cap", dict(part="fz3nocap", task="permutations", model="sonnet")),
            ("fourth text, levels 3-4, both models", dict(part="fz4scored", task="permutations", arm=("l3", "l4"))),
            ("fourth text, levels 3-4, Opus", dict(part="fz4scored", task="permutations", arm=("l3", "l4"), model="opus")),
            ("fourth text, level 3, Sonnet (level 4 not run)", dict(part="fz4scored", task="permutations", arm="l3",
                                                                    model="sonnet")),
            ("no skill, second text, Opus", dict(part="fzscored", task="permutations", arm="no_skill", model="opus")),
            ("no skill at xhigh, second text, Opus", dict(part="fzscored", task="permutations", arm="xhigh", model="opus")),
            ("level not named, second / third / fourth text, Opus",
             dict(part=("fzunnamed", "fz3unnamed", "fz4unnamed"), task="permutations", arm="unnamed", model="opus"))):
        out[name] = pooled(cells, **want)
    for part in ("fzunnamed", "fz3unnamed", "fz4unnamed"):
        out[f"level not named, {TEXTS[part][0]}, Opus"] = pooled(cells, part=part, task="permutations", model="opus")
    detail = [r for r in rows if r["model"] == "opus" and r["task"] == "permutations" and r["arm"] in L + ("unnamed",)]
    return out, detail


def print_reviewer_bound(out, detail):
    print()
    print("  The reviewer's figures on permutations, and their parts:")
    for k, (a, n) in out.items():
        print(f"    {k}: {a} of {n}")
    print()
    print("  Opus on permutations, every call at a named level or with no level named (what the records show):")
    print(f"    {'id':40s} {'text':19s} cap  original won     claims drafts unchanged prog skill level cost")
    for r in sorted(detail, key=lambda r: (BOUND_PARTS.index(r["part"]), ARM_ORDER.index(r["arm"]), r["id"])):
        won = "" if r["won"] is None else f"{100 * r['won']:.1f}%"
        print(f"    {r['id']:40s} {r['text']:19s} {str(r['cap']):4s} {str(r['original']):5s}    "
              f"{won:7s} {r['claims_true']}      {r['draft_writers']}      "
              f"{r['draft_writers_unchanged']}         {r['program_subagents']}    {str(r['skill_called']):5s} "
              f"{str(r['level_reported']):5s} ${r['cost']:.2f}")


# ---------------------------------------------------------------- main

def do_open():
    cells = open_cells()
    print_open(cells)
    return cells


def do_bound():
    rows = bound_rows()
    cells = bound_cells(rows)
    print_bound(rows, cells)
    out, detail = reviewer_bound(rows, cells)
    print_reviewer_bound(out, detail)
    return rows, cells, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("open", "bound", "all"))
    a = ap.parse_args()
    print("No model call is made. After-the-fact counts; none is a planned test.")
    print("Which text each record file holds:")
    checks = hashes_check()
    for part, (text, how) in TEXTS.items():
        print(f"  skilluse-{part}.jsonl: {text} ({how}; hash check: {checks[part]})")
    print()
    data = dict(texts={p: dict(text=t, how=h, hash_check=checks[p]) for p, (t, h) in TEXTS.items()})
    if a.cmd in ("open", "all"):
        data["open"] = do_open()
        print()
    if a.cmd in ("bound", "all"):
        rows, cells, out = do_bound()
        data["bound"] = dict(cells=cells, calls=rows,
                             reviewer_permutations={k: dict(original=v[0], calls=v[1]) for k, v in out.items()})
    if a.cmd == "all":
        with open(os.path.join(RESULTS, "skilluse-extra.json"), "w") as f:
            json.dump(data, f, indent=1)


if __name__ == "__main__":
    main()
