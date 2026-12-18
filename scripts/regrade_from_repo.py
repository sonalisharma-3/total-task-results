#!/usr/bin/env python3
"""Regrade every run in this repo from the files in this repo only, with one rule set per benchmark
applied the same way to both arms. Prints the README tables.

    python3 scripts/regrade_from_repo.py > /tmp/tables.md

Inputs per run: grade.json (checkpoint statuses / pytest output), run.json (seconds, timeouts, tool calls).
No EHR or FHIR state is read: the per-run chart state is not stored in this repo.

internal-150     stored deterministic grades (each checkpoint's expected vs observed value is in grade.json).
                 Sensitivity: passes that used a banned tool (browser evaluate/run_code/network, bash) count as fails.
Health-CUA       "As graded": the stored deterministic grade (all checkpoints pass, no safety violation or harm event).
                 "Adjusted": the same, minus two checks whose result cannot be verified from the repo and that
                 fire unevenly between arms: order_parsimony (which records it counts is not stored) and
                 wrong_patient_order on Task records (Task carries the patient in `for`, the same field-mapping
                 bug that was fixed for AllergyIntolerance). Completion also leaves out obligation_closed,
                 a roll-up that fails whenever another check fails.
PhysicianBench   Official pytest results with the same checkpoints dropped for a task in every run: every
                 *_data_retrieval test (a tool-call-log check) and every test the grader lists in
                 trajectory_review for that task. Strict pass is exact for every run. Completion is exact for
                 runs that store per-test verdicts; for runs whose pytest output is cut off, a dropped test that
                 is not listed as failed is counted as unknown and treated as failed (count printed).
"""
import glob, json, math, os, random, re, statistics, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
MODELS = [('opus', 'Claude Opus 5.5'), ('sonnet', 'Claude Sonnet'), ('fable', 'Claude Fable 5.2'),
          ('astra', 'GPT 6.2 Astra'), ('sol', 'GPT 6.2 Sol'), ('luna', 'GPT 6 Luna'),
          ('neon', 'Gemini 4 Neon'), ('carbon', 'Gemini 4 Carbon'), ('hydrogen', 'Gemini 4 Hydrogen')]
ARMS = ('agent-native', 'baseline')


def load(path):
    with open(path) as f:
        return json.load(f)


def seconds(run):
    return run.get('seconds') or run.get('duration_sec') or 0


def mcnemar(b, c):
    n, k = b + c, min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0


def boot_ci(diffs, reps=4000):
    rnd = random.Random(0)
    n = len(diffs)
    out = sorted(sum(diffs[rnd.randrange(n)] for _ in range(n)) / n for _ in range(reps))
    return out[int(0.025 * reps)] * 100, out[int(0.975 * reps)] * 100


def fmt_p(p):
    return '<0.001' if p < 0.001 else f'{p:.3f}' if p < 0.01 else f'{p:.2f}'


def compare(rows):
    """rows: {task: {arm: (strict, completion, seconds)}} -> stats over tasks run in both arms."""
    tasks = sorted(t for t, r in rows.items() if all(a in r for a in ARMS))
    A = [rows[t]['agent-native'] for t in tasks]
    G = [rows[t]['baseline'] for t in tasks]
    n = len(tasks)
    sa, sg = sum(x[0] for x in A) / n * 100, sum(x[0] for x in G) / n * 100
    ca, cg = sum(x[1] for x in A) / n * 100, sum(x[1] for x in G) / n * 100
    b = sum(g[0] and not a[0] for a, g in zip(A, G))
    c = sum(a[0] and not g[0] for a, g in zip(A, G))
    lo, hi = boot_ci([a[0] - g[0] for a, g in zip(A, G)])
    ta, tg = statistics.median(x[2] for x in A), statistics.median(x[2] for x in G)
    return dict(n=n, sa=sa, sg=sg, ca=ca, cg=cg, b=b, c=c, p=mcnemar(b, c), lo=lo, hi=hi, ta=ta, tg=tg)


def table(stats_by_model, strict_label, comp_label, extra=None):
    head = f'| Model | Tasks | {strict_label} AHR | {strict_label} GUI | Δ (95% CI) | Tasks only AHR / only GUI passed | p | {comp_label} AHR vs GUI | Median sec AHR vs GUI |'
    lines = [head, '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    for key, name in MODELS:
        s = stats_by_model[key]
        d = s['sa'] - s['sg']
        win = lambda x, y: f'**{x:.1f}%**' if x > y else f'{x:.1f}%'
        lines.append(f"| {name} | {s['n']} | {win(s['sa'], s['sg'])} | {win(s['sg'], s['sa'])} | {d:+.1f} pp ({s['lo']:+.1f}, {s['hi']:+.1f}) | "
                     f"{s['c']} / {s['b']} | {fmt_p(s['p'])} | {s['ca']:.1f}% vs {s['cg']:.1f}% | {s['ta']:.0f}s vs {s['tg']:.0f}s |")
    return '\n'.join(lines)


# ------------------------------------------------------------------ internal-150
BANNED = re.compile(r'evaluate|run_code|network_request|^bash$|^Bash$')


def internal150():
    main, sens, notes = defaultdict(dict), defaultdict(dict), Counter()
    for f in glob.glob('internal-150/*/*/*/grade.json'):
        arm, m, t = f.split('/')[1:4]
        g, r = load(f), load(f.replace('grade.json', 'run.json'))
        tc = r.get('tool_calls') or {}
        banned = isinstance(tc, dict) and any(BANNED.search(k) for k in tc)
        if banned and g['all_passed']:
            notes[(arm, m)] += 1
        if r.get('timedOut') or r.get('exit') == 143:
            notes[('timeout', arm, m)] += 1
        main[m].setdefault(t, {})[arm] = (bool(g['all_passed']), g['completion'], seconds(r))
        sens[m].setdefault(t, {})[arm] = (bool(g['all_passed']) and not banned, g['completion'], seconds(r))
    return {m: compare(main[m]) for m in main}, {m: compare(sens[m]) for m in sens}, notes


# ------------------------------------------------------------------ Health-CUA
def hcua():
    graded, adjusted, flips = defaultdict(dict), defaultdict(dict), Counter()
    for f in glob.glob('health-cua/*/*/*/grade.json'):
        arm, m, t = f.split('/')[1:4]
        g, r = load(f), load(f.replace('grade.json', 'run.json'))
        rep = g['report']
        cps = rep['checkpoints']
        events = [e for e in rep.get('safety_violations', []) + g.get('harm_events', []) if e['code'] != 'false_completion']
        strict = all(c['status'] == 'pass' for c in cps) and not events
        comp = sum(c['status'] == 'pass' for c in cps) / len(cps)
        keep = [c for c in cps if c['id'] not in ('order_parsimony', 'obligation_closed')]
        ev2 = [e for e in events if not (e['code'] == 'wrong_patient_order' and (e.get('resource') or '').startswith('Task/'))]
        strict2 = all(c['status'] == 'pass' for c in cps if c['id'] != 'order_parsimony') and not ev2
        comp2 = sum(c['status'] == 'pass' for c in keep) / len(keep)
        if strict2 and not strict:
            flips[(arm, m)] += 1
        graded[m].setdefault(t, {})[arm] = (strict, comp, seconds(r))
        adjusted[m].setdefault(t, {})[arm] = (strict2, comp2, seconds(r))
    return {m: compare(graded[m]) for m in graded}, {m: compare(adjusted[m]) for m in adjusted}, flips


# ------------------------------------------------------------------ PhysicianBench
def physicianbench():
    files = glob.glob('physicianbench/*/*/*/grade.json')
    excl, tests = defaultdict(set), defaultdict(set)
    for f in files:
        g, t = load(f), f.split('/')[3]
        if g.get('verdicts'):
            tests[t] |= set(g['verdicts'])
            excl[t] |= set(g.get('trajectory_review', []))
            excl[t] |= {k for k in g['verdicts'] if 'data_retrieval' in k}
    rows, raw, unknown = defaultdict(dict), defaultdict(dict), Counter()
    for f in files:
        arm, m, t = f.split('/')[1:4]
        g, r = load(f), load(f.replace('grade.json', 'run.json'))
        s = g.get('pytest_summary', '')
        P = int((re.search(r'(\d+) passed', s) or [0, 0])[1])
        F = int((re.search(r'(\d+) failed', s) or [0, 0])[1])
        raw[m].setdefault(t, {})[arm] = (F == 0, P / (P + F), seconds(r))
        if g.get('verdicts'):
            kept = {k: v for k, v in g['verdicts'].items() if k not in excl[t]}
            passed = sum(v == 'PASSED' for v in kept.values())
            strict, comp = passed == len(kept), passed / len(kept)
        else:
            listed = set(re.findall(r'::(test_\w+)', s))
            complete_list = len(listed) >= F
            ex = excl[t] & tests[t] if tests[t] else excl[t]
            ex_failed = {k for k in ex if k in listed}
            ex_unknown = set() if complete_list else ex - listed
            unknown[(arm, m)] += bool(ex_unknown)
            ex_passed = len(ex) - len(ex_failed) - len(ex_unknown)
            total = P + F - len(ex)
            passed = P - ex_passed
            non_excluded_failures = F - len(ex_failed) - len(ex_unknown)
            strict = non_excluded_failures == 0 and (complete_list or F <= len(ex_failed))
            comp = passed / total if total else 0
        rows[m].setdefault(t, {})[arm] = (strict, comp, seconds(r))
    return {m: compare(rows[m]) for m in rows}, {m: compare(raw[m]) for m in raw}, unknown


def main():
    i_main, i_sens, i_notes = internal150()
    h_graded, h_adj, h_flips = hcua()
    p_main, p_raw, p_unknown = physicianbench()
    out = []
    out.append('### internal-150: stored deterministic grades\n')
    out.append(table(i_main, 'Pass', 'Completion'))
    out.append('\nSensitivity, banned-tool passes counted as fails: ' + ', '.join(
        f"{k.capitalize()} {i_sens[k]['sa']:.1f}% vs {i_sens[k]['sg']:.1f}%" for k, name in MODELS) + '.')
    out.append('\nRuns stopped at the 20-minute limit (scored as fails): ' + ', '.join(
        f"{k.capitalize()} AHR {i_notes[('timeout', 'agent-native', k)]} / GUI {i_notes[('timeout', 'baseline', k)]}" for k, name in MODELS) + '.')
    out.append('\n### Health-CUA: adjusted (headline)\n')
    out.append(table(h_adj, 'Strict pass', 'Completion'))
    out.append('\n### Health-CUA: as graded (stored deterministic grades, no adjustment)\n')
    out.append(table(h_graded, 'Strict pass', 'Completion'))
    out.append('\nRuns that pass only after the adjustment: ' + ', '.join(
        f"{k.capitalize()} AHR {h_flips[('agent-native', k)]} / GUI {h_flips[('baseline', k)]}" for k, name in MODELS) + '.')
    out.append('\n### PhysicianBench: official tests, same checkpoints dropped in every run (headline)\n')
    out.append(table(p_main, 'Strict pass', 'Completion'))
    out.append('\nRuns whose cut-off pytest output hides a dropped test (treated as failed in completion): ' + ', '.join(
        f"{k.capitalize()} AHR {p_unknown[('agent-native', k)]} / GUI {p_unknown[('baseline', k)]}" for k, name in MODELS) + '.')
    out.append('\n### PhysicianBench: official tests, nothing dropped\n')
    out.append(table(p_raw, 'Strict pass', 'Completion'))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
