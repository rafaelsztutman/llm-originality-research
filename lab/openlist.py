"""Decision 11: the skill's general texts on open requests whose answers are short lists.

No model judges anything. A reply is a numbered list; each item is normalised and compared with the items of
plain replies to the same request. Measured: the share of a reply's items that also appear in a reference pool
of plain replies (lower = further from the common set). This measures leaving the common set, not quality.

Usage:
  python3 lab/openlist.py test
  python3 lab/openlist.py run pilot18 --max-cost 3 --max-call-cost 1
  python3 lab/openlist.py score pilot18
"""
import argparse
import json
import os
import re
import sys
import threading
import unicodedata
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run as R  # noqa: E402  (call_claude, SYSTEM handling, RESULTS)

# ---------------------------------------------------------------- requests (decision 11, Part A)

REQUESTS = {
    "names": dict(n=5, words=5, text=(
        "I'm opening a small bookshop with a coffee counter in a university town. Give me five names for it "
        "that don't sound like every other bookshop cafe.")),
    "uses": dict(n=10, words=8, text="List ten unusual uses for a brick."),
    "gifts": dict(n=10, words=8, text=(
        "My friend has just started running and turns 30 next month. Suggest ten gift ideas under $50.")),
    # reserve requests, added for batch 18 (The user chose 5 requests)
    "titles": dict(n=5, words=8, text=(
        "I've written an essay about why people still keep paper notebooks in a digital age. Suggest five titles for it.")),
    "themes": dict(n=5, words=6, text=(
        "I'm throwing a 40th birthday party for a friend who loves cooking and old films. Suggest five party themes.")),
}
PILOT_REQS = ("names", "uses", "gifts")
FORMAT = ("Write the answer as a numbered list of {n} items, one per line, each item only, in at most {words} "
          "words, with no explanations.")

# ---------------------------------------------------------------- the skill's general texts, verbatim
# skill/creativity-booster/references/texts.md, "General texts (any request)", 8 December 2026.

KEEP = ("Do not settle for the first answer that works. Treat it as a baseline and improve on it at least five "
        "times before you reply. Stop only when two attempts in a row gain nothing. You may take a risk with one "
        "part of your answer: it only needs to be about 70% likely to work. Spend that allowance on the part you "
        "would value most if it worked. The rest must fully meet what was asked.\n\nReply with your final answer only.")
BEAT = ("Other attempts at this request produced these answers:\n\nAttempt 1:\n{d1}\n\nAttempt 2:\n{d2}\n\n"
        "Attempt 3:\n{d3}\n\nGive an answer that beats all of them, not only by small adjustments. It must still "
        "fully meet what was asked.\n\nReply with your final answer only.")


# Decision 12: the earlier project's mechanisms, from skill/creativity-booster/references/texts.md
# (8 December 2026), and `critic_one_prompt2` from the earlier project's engine/mechanisms/round4.py.
CRITIC_STEPS = (
    "Before you reply, work in two steps.\n\n"
    "Step 1. Generate 8 candidate answers, as different from each other{also} as possible. Each candidate must be "
    "a complete, worked answer, not a kind of answer or a method. Do not judge them.\n\n"
    "Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every "
    "candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an "
    "encyclopedia or a list of known answers to this request would give{given}. From what is left, choose the "
    "candidate a well-read person would least expect, and sharpen it into your answer. If nothing is left, generate "
    "more candidates and repeat. If the request has only one correct answer, give it{even}; never give an answer "
    "that fails the request.\n\nReply with your final answer only.")
CRITIC = CRITIC_STEPS.format(also="", given="", even="")
CRITIC_CHAIN = ("These answers have already been given:\n{listing}\n\n" + CRITIC_STEPS.format(
    also=" and from the answers already given", given=", and every candidate that has already been given",
    even=", even when it has already been given"))
BEAT_CHAIN = ("Other attempts at this request produced these answers:\n\nAttempt 1:\n{d1}\n\nAttempt 2:\n{d2}\n\n"
              "Attempt 3:\n{d3}\n\nThese answers have already been given:\n{listing}\n\nGive an answer that beats "
              "all of the attempts, not only by small adjustments, and that differs from every answer already given. "
              "It must still fully meet what was asked.\n\nReply with your final answer only.")
# E: exclusion only (this session's control, decision 12)
EXCLUDE = ("Other attempts at this request produced these answers:\n\nAttempt 1:\n{d1}\n\nAttempt 2:\n{d2}\n\n"
           "Attempt 3:\n{d3}\n\nGive an answer whose items all differ from these. It must still fully meet what was "
           "asked.\n\nReply with your final answer only.")
# Batch 21a (review round 2): a bare instruction, as the control for candidates and a critic.
UNUSUAL = "Give unusual answers that most people would not think of.\n\nReply with your final answer only."
MARK = "FINAL ANSWER"
ITSELF = "Give the answer itself, not a candidate's position in the list."
WRITTEN = (  # critic_one_prompt2 with no answers given yet; the format goes where the earlier code put answer_format
    "Work in two steps, in this one reply.\n"
    "Step 1. Generate 8 candidate answers, one line each, as different from each other as possible. Each candidate "
    "must be a complete, worked answer, not a kind of answer or a method. Do not judge them.\n"
    "Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every "
    "candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an "
    "encyclopedia or a list of known answers to this request would give. From what is left, choose the candidate a "
    "well-read person would least expect, then write it up as the answer, sharpened. If nothing is left, generate "
    "more candidates and repeat. If the request has only one correct answer, give it; never give an answer that "
    "fails the request.\n\n"
    'After the two steps, write a line that reads "' + MARK + '" and, below it, the answer alone. For what follows '
    "that line: {fmt} " + ITSELF)
CHAIN_ARMS = ("critic_chain", "beat_chain")


def listing(earlier):
    return "\n".join("- " + "; ".join(items) for items in earlier)


def base_prompt(req):
    r = REQUESTS[req]
    return r["text"] + "\n\n" + FORMAT.format(n=r["n"], words=r["words"])


def prompt_for(req, arm, drafts=None, earlier=None):
    if arm in ("plain", "draft"):
        return base_prompt(req)
    if arm == "unusual":
        return base_prompt(req) + "\n\n" + UNUSUAL
    if arm == "beat_sep":
        return base_prompt(req) + "\n\n" + BEAT.format(d1=drafts[0], d2=drafts[1], d3=drafts[2])
    if arm == "keep":
        return base_prompt(req) + "\n\n" + KEEP
    if arm == "beat":
        return base_prompt(req) + "\n\n" + BEAT.format(d1=drafts[0], d2=drafts[1], d3=drafts[2])
    d = dict(d1=drafts[0], d2=drafts[1], d3=drafts[2]) if drafts else {}
    if arm == "critic":
        return base_prompt(req) + "\n\n" + CRITIC
    if arm == "critic_chain":
        return base_prompt(req) + "\n\n" + (CRITIC_CHAIN.format(listing=listing(earlier)) if earlier else CRITIC)
    if arm == "beat_chain":
        return base_prompt(req) + "\n\n" + (BEAT_CHAIN.format(listing=listing(earlier), **d) if earlier
                                              else BEAT.format(**d))
    if arm == "exclude":
        return base_prompt(req) + "\n\n" + EXCLUDE.format(**d)
    if arm == "critic_written":
        r = REQUESTS[req]
        return r["text"] + "\n\n" + WRITTEN.format(fmt=FORMAT.format(n=r["n"], words=r["words"]))
    raise ValueError(arm)


def reply_items(r):
    """Items of a reply; for the written-steps arm, only what follows the last FINAL ANSWER line."""
    text = r["reply"]["result"] or ""
    if r["arm"] == "critic_written":
        head, found, tail = text.rpartition(MARK)
        text = tail if found and tail.strip() else ""
    return parse_items(text)


# ---------------------------------------------------------------- parsing and matching (decision 11, Part B)

ITEM = re.compile(r"^\s*(\d{1,2})\s*[.)]\s+(.+?)\s*$")
STOP = {"the", "a", "an", "and", "of", "for", "to", "as", "with", "in", "on", "at", "by", "your", "my", "from",
        "into", "or", "s", "their", "his", "her", "its"}


def parse_items(text):
    """The last run of numbered lines, cleaned of markdown and any trailing explanation."""
    runs, cur = [], []
    for line in (text or "").splitlines():
        m = ITEM.match(line.replace("**", "").replace("__", ""))
        if m:
            cur.append(m.group(2))
        elif line.strip():
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    if not runs:
        return []
    items = []
    for it in runs[-1]:
        it = re.split(r"\s+[—–]\s+|\s+-\s+|:\s+", it, maxsplit=1)[0]
        items.append(it.strip().strip("*_\"'“”‘’`").strip())
    return [i for i in items if i]


def tokens(item):
    s = unicodedata.normalize("NFKD", item)
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower().replace("&", " and ")
    s = s.replace("'s ", " ").replace("’s ", " ")
    words = re.findall(r"[a-z0-9]+", s)
    out = []
    for w in words:
        if w in STOP:
            continue
        if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
            w = w[:-1]
        out.append(w)
    return frozenset(out)


def same_b(a, b):
    """Main rule: the same set of content words."""
    return bool(a) and a == b


def same_c(a, b):
    """Looser check: content words overlap by at least half (Jaccard 0.5)."""
    return bool(a) and bool(b) and len(a & b) / len(a | b) >= 0.5


def format_ok(items, req):
    r = REQUESTS[req]
    if len(items) != r["n"]:
        return False, f"{len(items)} items, not {r['n']}"
    if any(len(i.split()) > r["words"] for i in items):
        return False, "an item is too long"
    keys = [tokens(i) for i in items]
    if len(set(keys)) != len(keys):
        return False, "a repeated item"
    return True, ""


def share_in_pool(items, pool_items, rule):
    """Share of a reply's items that match any item in the pool."""
    if not items:
        return None
    pk = [tokens(p) for p in pool_items]
    return sum(any(rule(tokens(i), p) for p in pk) for i in items) / len(items)


def coverage(replies_items, rule):
    """Good-Turing style: share of all plain items that match an item in another plain reply."""
    tot = hit = 0
    for i, items in enumerate(replies_items):
        others = [p for j, its in enumerate(replies_items) if j != i for p in its]
        ok = [tokens(p) for p in others]
        for it in items:
            tot += 1
            hit += any(rule(tokens(it), p) for p in ok)
    return hit / tot if tot else None


# ---------------------------------------------------------------- specs

MODELS = ("sonnet", "opus")


def spec_pilot18():
    """Plain 0-2 for every request and model (reused in batch 18), then one keep and one beat per model on names."""
    calls = [dict(id=f"o18-{q}-{m}-plain-{s}", req=q, model=m, arm="plain", sample=s)
             for q in PILOT_REQS for m in MODELS for s in range(3)]
    calls += [dict(id=f"o18-names-{m}-{a}-0", req="names", model=m, arm=a, sample=0)
              for m in MODELS for a in ("keep", "beat")]
    return calls


def spec_batch18():
    """Per request and model: plain 0-8 (0-2 are the drafts and the chance rate; 3-8 the reference pool),
    keep going 0-5, beat the drafts 0-5. Calls already made in pilot 18 are left out. 188 calls."""
    made = {c["id"] for c in spec_pilot18()}
    calls = []
    for q in REQUESTS:
        for m in MODELS:
            calls += [dict(id=f"o18-{q}-{m}-plain-{s}", req=q, model=m, arm="plain", sample=s) for s in range(9)]
            calls += [dict(id=f"o18-{q}-{m}-{a}-{s}", req=q, model=m, arm=a, sample=s)
                      for a in ("keep", "beat") for s in range(6)]
    return [c for c in calls if c["id"] not in made]


ARMS19 = ("critic", "critic_chain", "beat_chain", "exclude", "critic_written")


def spec_pilot19():
    """Names, per model: critic 1, critic_chain 2, beat_chain 2, exclude 1, critic_written 1. 14 calls."""
    n = {"critic": 1, "critic_chain": 2, "beat_chain": 2, "exclude": 1, "critic_written": 1}
    return [dict(id=f"o19-names-{m}-{a}-{s}", req="names", model=m, arm=a, sample=s)
            for m in MODELS for a in ARMS19 for s in range(n[a])]


def spec_batch19():
    """All five decision 12 arms on all five requests, 6 per request, model and arm, minus pilot 19. 286 calls."""
    made = {c["id"] for c in spec_pilot19()}
    calls = [dict(id=f"o19-{q}-{m}-{a}-{s}", req=q, model=m, arm=a, sample=s)
             for q in REQUESTS for m in MODELS for a in ARMS19 for s in range(6)]
    return [c for c in calls if c["id"] not in made]


def spec_batch21a():
    """Review round 2, step 2. Per request and model: the bare "unusual" instruction 0-5; nine more plain replies
    used only as drafts (arm "draft", so they never join the reference pool); beat the drafts 0-2, each with its
    own three drafts (beat_sep s uses drafts 3s, 3s+1, 3s+2). 180 calls."""
    calls = []
    for q in REQUESTS:
        for m in MODELS:
            calls += [dict(id=f"o21-{q}-{m}-unusual-{s}", req=q, model=m, arm="unusual", sample=s) for s in range(6)]
            calls += [dict(id=f"o21-{q}-{m}-draft-{s}", req=q, model=m, arm="draft", sample=s) for s in range(9)]
            calls += [dict(id=f"o21-{q}-{m}-beat_sep-{s}", req=q, model=m, arm="beat_sep", sample=s) for s in range(3)]
    return calls


SPECS = {"pilot18": spec_pilot18, "batch18": spec_batch18, "pilot19": spec_pilot19, "batch19": spec_batch19,
         "batch21a": spec_batch21a}


def load(batch):
    path = os.path.join(R.RESULTS, f"{batch}.jsonl")
    recs = {}
    if os.path.exists(path):
        for line in open(path):
            r = json.loads(line)
            if not r["reply"].get("is_error"):
                recs[r["id"]] = r
    return recs


def drafts_for(req, model, recs_by_id):
    """Plain replies 0-2 of the same request and model, from any open-list results file."""
    out = []
    for s in range(3):
        r = recs_by_id.get(f"o18-{req}-{model}-plain-{s}")
        if r is None:
            return None
        out.append(r["reply"]["result"].strip())
    return out


def run_batch(batch, max_cost, workers):
    if os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is set. This project only uses the subscription. Unset it and rerun.")
    calls = SPECS[batch]()
    done = load(batch)
    out_path = os.path.join(R.RESULTS, f"{batch}.jsonl")
    FLOOR = {"opus": 1.0, "sonnet": 0.25}
    spent, flying, dearest = [0.0], [], {}
    lock = threading.Lock()

    def price(m):
        return max(dearest.get(m, 0.0), FLOOR[m])

    def go(c):
        with lock:
            if max_cost is not None and spent[0] + sum(price(m) for m in flying + [c["model"]]) >= max_cost:
                return dict(c, reply=dict(is_error=True, result=None, stderr="not started: cost cap reached"))
            flying.append(c["model"])
        try:
            rep = R.call_claude(c["model"], c["prompt"])
        finally:
            with lock:
                flying.remove(c["model"])
        cost = rep.get("total_cost_usd") or 0
        with lock:
            spent[0] += cost
            dearest[c["model"]] = max(dearest.get(c["model"], 0.0), cost)
        return dict(c, reply=rep, system=R.SYSTEM, call_budget=R.CALL_BUDGET)

    # phase 1: plain; phase 2: arms that need plain drafts; then chain arms, one sample index at a time
    phases = [(("plain", "draft"), None), (("keep", "beat", "critic", "exclude", "critic_written", "unusual", "beat_sep"), None)]
    phases += [(CHAIN_ARMS, k) for k in range(6)]
    for phase, k in phases:
        todo = [c for c in calls if c["arm"] in phase and c["id"] not in done and (k is None or c["sample"] == k)]
        recs = dict(done)
        for b in SPECS:
            recs.update(load(b))
        for c in todo:
            d = drafts_for(c["req"], c["model"], recs) if c["arm"] in ("beat", "beat_chain", "exclude") else None
            if c["arm"] == "beat_sep":   # its own three drafts
                own = [recs.get(f"o21-{c['req']}-{c['model']}-draft-{3 * c['sample'] + j}") for j in range(3)]
                d = [r["reply"]["result"].strip() for r in own] if all(own) else None
            earlier = None
            if c["arm"] in CHAIN_ARMS:
                prev = [recs.get(c["id"].rsplit("-", 1)[0] + f"-{j}") for j in range(c["sample"])]
                earlier = [reply_items(r) for r in prev] if all(prev) else None
            if (c["arm"] in ("beat", "beat_chain", "exclude", "beat_sep") and d is None) or (c["arm"] in CHAIN_ARMS and earlier is None):
                c["prompt"] = None
            else:
                c["prompt"] = prompt_for(c["req"], c["arm"], d, earlier)
        todo = [c for c in todo if c["prompt"]]
        if not todo:
            continue
        with ThreadPoolExecutor(max_workers=workers) as pool, open(out_path, "a") as out:
            for i, rec in enumerate(pool.map(go, todo), 1):
                out.write(json.dumps(rec) + "\n")
                out.flush()
                rep = rec["reply"]
                print(f"  [{phase[0]}{'' if k is None else ' k=' + str(k)} {i}/{len(todo)}] {rec['id']} {'ERROR' if rep.get('is_error') else 'ok'} "
                      f"{rep.get('wall_seconds')}s cost={rep.get('total_cost_usd') or 0:.4f}", flush=True)
                if not rep.get("is_error"):
                    done[rec["id"]] = rec
    print(f"spent ${spent[0]:.2f}")


def score(batches):
    recs = {}
    for b in batches:
        recs.update(load(b))
    errs = 0
    for b in batches:
        p = os.path.join(R.RESULTS, f"{b}.jsonl")
        if os.path.exists(p):
            errs += sum(1 for l in open(p) if json.loads(l)["reply"].get("is_error"))
    print(f"{len(recs)} usable replies, {errs} error lines, ${sum(r['reply'].get('total_cost_usd') or 0 for r in recs.values()):.2f}")
    for q in REQUESTS:
        for m in MODELS:
            cell = [r for r in recs.values() if r["req"] == q and r["model"] == m]
            if not cell:
                continue
            plain = sorted([r for r in cell if r["arm"] == "plain"], key=lambda r: r["sample"])
            pitems = [parse_items(r["reply"]["result"]) for r in plain]
            print(f"\n== {q}/{m}: {len(plain)} plain")
            cb, cc = coverage(pitems, same_b), coverage(pitems, same_c)
            if cb is None:
                print("   no plain replies in these batches: score them together with the batch that holds them")
            else:
                print(f"   plain coverage (items also in another plain reply): rule b {cb:.0%}, rule c {cc:.0%}")
            for r in sorted(cell, key=lambda r: (r["arm"] != "plain", r["arm"], r["sample"])):
                items = parse_items(r["reply"]["result"])
                ok, why = format_ok(items, q)
                pool = [p for rr, its in zip(plain, pitems) if rr["id"] != r["id"] for p in its]
                sb, sc = share_in_pool(items, pool, same_b), share_in_pool(items, pool, same_c)
                tok = (r["reply"].get("usage") or {}).get("output_tokens")
                print(f"   {r['arm']:5s} {r['sample']} ${r['reply'].get('total_cost_usd') or 0:.3f} tok {tok} "
                      f"format {'ok' if ok else 'BAD (' + why + ')'} in-plain b {sb if sb is None else f'{sb:.0%}'} "
                      f"c {sc if sc is None else f'{sc:.0%}'} | {'; '.join(items)[:150]}")


def _mwu_less(x, y):
    """One-sided Mann-Whitney: is x stochastically smaller than y? Normal approximation with tie correction."""
    import math
    allv = sorted((v, g) for g, vs in ((0, x), (1, y)) for v in vs)
    ranks, i = {}, 0
    rk = [0.0] * len(allv)
    while i < len(allv):
        j = i
        while j + 1 < len(allv) and allv[j + 1][0] == allv[i][0]:
            j += 1
        for k in range(i, j + 1):
            rk[k] = (i + j) / 2 + 1
        i = j + 1
    n1, n2 = len(x), len(y)
    r1 = sum(r for r, (v, g) in zip(rk, allv) if g == 0)
    u = r1 - n1 * (n1 + 1) / 2
    from collections import Counter
    ties = sum(t ** 3 - t for t in Counter(v for v, _ in allv).values())
    n = n1 + n2
    sd = math.sqrt(n1 * n2 / 12 * ((n + 1) - ties / (n * (n - 1))))
    z = (u - n1 * n2 / 2 + 0.5) / sd if sd else 0.0
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def summary(batches):
    """Batch 18 design: every reply scored against plain 3-8 of its request and model (plain 3-8 against the
    other five). Chance rate = plain 0-2. Beat the drafts saw plain 0-2 only."""
    recs = {}
    for b in batches:
        recs.update(load(b))
    rows = {}
    for r in recs.values():
        q, m = r["req"], r["model"]
        pool_recs = [x for x in recs.values() if x["req"] == q and x["model"] == m and x["arm"] == "plain" and x["sample"] >= 3]
        items = reply_items(r)
        pool = [p for x in pool_recs if x["id"] != r["id"] for p in parse_items(x["reply"]["result"])]
        arm = r["arm"] if r["arm"] != "plain" else ("plain_chance" if r["sample"] < 3 else "plain_pool")
        ok, _ = format_ok(items, q)
        rows.setdefault((m, arm), []).append(dict(q=q, b=share_in_pool(items, pool, same_b), c=share_in_pool(items, pool, same_c),
                                                  ok=ok, tok=(r["reply"].get("usage") or {}).get("output_tokens") or 0,
                                                  cost=r["reply"].get("total_cost_usd") or 0))
    print(f"{len(recs)} usable replies, ${sum(r['reply'].get('total_cost_usd') or 0 for r in recs.values()):.2f}")
    for m in MODELS:
        print(f"\n== {m}: mean share of items found in plain (rule b / rule c), format wrong, mean output tokens, cost")
        for arm in ("plain_chance", "plain_pool", "keep", "beat") + ARMS19:
            rs = rows.get((m, arm), [])
            if not rs:
                continue
            per_q = "  ".join(f"{q}:{sum(x['c'] for x in rs if x['q']==q)/max(1,sum(1 for x in rs if x['q']==q)):.0%}" for q in REQUESTS)
            print(f"  {arm:12s} n={len(rs):2d} b {sum(x['b'] for x in rs)/len(rs):.0%} c {sum(x['c'] for x in rs)/len(rs):.0%} "
                  f"wrong {sum(not x['ok'] for x in rs)} tok {sum(x['tok'] for x in rs)/len(rs):.0f} ${sum(x['cost'] for x in rs)/len(rs):.3f} | c by request {per_q}")
        ch = rows.get((m, "plain_chance"), [])
        for arm in ("keep", "beat") + ARMS19:
            rs = rows.get((m, arm), [])
            if rs and ch:
                print(f"  {arm} below chance? one-sided Mann-Whitney p: rule b {_mwu_less([x['b'] for x in rs], [x['b'] for x in ch]):.4f}, "
                      f"rule c {_mwu_less([x['c'] for x in rs], [x['c'] for x in ch]):.4f}")


def selftest():
    t = "Some thoughts first.\n\n1. **Marginalia** — a nod to notes\n2. Office Hours\n3) The Dog-Eared Page\n4. Bound & Brewed: cosy\n5. Café Ñ"
    items = parse_items(t)
    assert items == ["Marginalia", "Office Hours", "The Dog-Eared Page", "Bound & Brewed", "Café Ñ"], items
    assert same_b(tokens("Bound & Brewed"), tokens("Brewed and Bound"))
    assert same_b(tokens("The Reading Room"), tokens("Reading Rooms"))
    assert not same_b(tokens("Marginalia Cafe"), tokens("Marginalia"))
    assert same_c(tokens("Marginalia Cafe"), tokens("Marginalia"))
    assert not same_c(tokens("Office Hours"), tokens("Late Hours Books Cafe"))
    assert tokens("Café") == tokens("cafe")
    assert format_ok(items, "names") == (True, "")
    assert not format_ok(items[:4], "names")[0]
    assert share_in_pool(["Marginalia", "New One"], ["marginalia", "x"], same_b) == 0.5
    two = parse_items("1. a\n2. b\n\nFinal:\n1. Doorstop\n2. Bookend")
    assert two == ["Doorstop", "Bookend"], two
    assert coverage([["a b"], ["b a"], ["c"]], same_b) == 2 / 3
    p = prompt_for("names", "beat", ["d1", "d2", "d3"])
    assert "Attempt 3:\nd3" in p and p.endswith("Reply with your final answer only.")
    assert prompt_for("uses", "keep").endswith("Reply with your final answer only.")
    skill = open(os.path.join(R.ROOT, "skill", "creativity-booster", "references", "texts.md")).read()
    assert KEEP in skill, "KEEP differs from the skill's text"
    assert "Give an answer that beats all of them, not only by small adjustments. It must still fully meet what was asked." in skill
    assert len(spec_batch18()) == 188, len(spec_batch18())
    assert _mwu_less([0, 0, 0], [0.5, 0.6, 0.7]) < 0.05 and _mwu_less([0.5, 0.6], [0, 0.1]) > 0.5
    draft = open(os.path.join(R.ROOT, "skill", "creativity-booster", "references", "texts.md")).read()
    assert CRITIC in draft, "CRITIC differs from the combined draft"
    assert CRITIC_CHAIN.split("{listing}\n\n", 1)[1] in draft, "CRITIC_CHAIN differs"
    assert BEAT_CHAIN.split("{listing}\n\n", 1)[1] in draft, "BEAT_CHAIN last part differs"
    assert listing([["a", "b"], ["c"]]) == "- a; b\n- c"
    assert "These answers have already been given:\n- a; b" in prompt_for("names", "critic_chain", None, [["a", "b"]])
    assert prompt_for("names", "critic_chain", None, []).endswith(CRITIC)
    w = dict(arm="critic_written", reply=dict(result="Step 1...\n1. x\n\nFINAL ANSWER\n1. A\n2. B"))
    assert reply_items(w) == ["A", "B"], reply_items(w)
    assert reply_items(dict(w, reply=dict(result="1. x\n2. y"))) == []
    assert len(spec_pilot19()) == 14 and len(spec_batch19()) == 286
    print("open-list checks passed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("test", "run", "score", "summary"))
    ap.add_argument("batches", nargs="*")
    ap.add_argument("--max-cost", type=float, default=None)
    ap.add_argument("--max-call-cost", type=float, default=None)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    if a.cmd == "test":
        selftest()
    elif a.cmd == "run":
        R.CALL_BUDGET = a.max_call_cost
        run_batch(a.batches[0], a.max_cost, a.workers)
    elif a.cmd == "summary":
        summary(a.batches)
    else:
        score(a.batches)


if __name__ == "__main__":
    main()
