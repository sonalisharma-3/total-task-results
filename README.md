# Agent Health Record vs. Baseline GUI — Benchmark Results

Regraded on 2026-12-17 from the files in this repo only (commit `6d85a6f5`), with one rule set per benchmark applied the same way to both arms. Every number below is produced by [`scripts/regrade_from_repo.py`](scripts/regrade_from_repo.py):

```
python3 scripts/regrade_from_repo.py
```

- **AHR** = `agent-native` arm (Agent Health Record MCP tools plus the website). **GUI** = `baseline` arm (website only).
- **Δ** = AHR minus GUI, in percentage points, with a 95% bootstrap interval over tasks.
- **p** = exact McNemar test on the tasks that only one arm passed.
- **Median sec** = median wall-clock seconds over all runs, passed or not.
- All 7,200 runs are present: 150 + 150 + 100 tasks × 9 models × 2 arms.

## Summary

| Benchmark | AHR significantly better | No significant difference | GUI significantly better |
| --- | --- | --- | --- |
| internal-150 | all 9 models | — | — |
| Health-CUA (adjusted) | Luna, Neon, Carbon, Hydrogen | Opus, Fable, Astra, Sol | Sonnet |
| PhysicianBench (strict pass) | Luna, Neon, Carbon, Hydrogen | Opus, Sonnet, Fable, Astra, Sol | — |

## 1. internal-150 (`internal-150/`)

Stored deterministic grades. Each checkpoint's expected and observed value is in `grade.json`, and all of them were checked to match.

| Model | Tasks | Pass AHR | Pass GUI | Δ (95% CI) | Tasks only AHR / only GUI passed | p | Completion AHR vs GUI | Median sec AHR vs GUI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 150 | **94.0%** | 66.0% | +28.0 pp (+20.7, +35.3) | 42 / 0 | <0.001 | 96.7% vs 77.4% | 24s vs 177s |
| Claude Sonnet | 150 | **86.7%** | 62.0% | +24.7 pp (+16.7, +32.7) | 42 / 5 | <0.001 | 93.6% vs 76.1% | 16s vs 129s |
| Claude Fable 5.2 | 150 | **92.0%** | 71.3% | +20.7 pp (+13.3, +28.7) | 35 / 4 | <0.001 | 96.2% vs 79.2% | 17s vs 178s |
| GPT 6.2 Astra | 150 | **89.3%** | 54.7% | +34.7 pp (+27.3, +42.7) | 53 / 1 | <0.001 | 95.0% vs 64.8% | 30s vs 116s |
| GPT 6.2 Sol | 150 | **88.0%** | 60.0% | +28.0 pp (+20.0, +36.0) | 45 / 3 | <0.001 | 94.6% vs 70.7% | 30s vs 80s |
| GPT 6 Luna | 150 | **82.0%** | 25.3% | +56.7 pp (+48.0, +65.3) | 88 / 3 | <0.001 | 92.1% vs 41.2% | 34s vs 149s |
| Gemini 4 Neon | 150 | **94.0%** | 80.7% | +13.3 pp (+8.0, +19.3) | 20 / 0 | <0.001 | 96.9% vs 88.6% | 66s vs 349s |
| Gemini 4 Carbon | 150 | **89.3%** | 82.7% | +6.7 pp (+2.0, +12.0) | 13 / 3 | 0.02 | 91.2% vs 84.3% | 154s vs 574s |
| Gemini 4 Hydrogen | 150 | **92.0%** | 80.7% | +11.3 pp (+5.3, +17.3) | 20 / 3 | <0.001 | 95.4% vs 90.2% | 44s vs 247s |

Sensitivity, banned-tool passes counted as fails: Opus 94.0% vs 66.0%, Sonnet 86.7% vs 58.7%, Fable 92.0% vs 71.3%, Astra 89.3% vs 54.7%, Sol 88.0% vs 60.0%, Luna 82.0% vs 25.3%, Neon 94.0% vs 79.3%, Carbon 89.3% vs 82.0%, Hydrogen 92.0% vs 80.7%.

Runs stopped at the 20-minute limit (scored as fails): Opus AHR 0 / GUI 22, Sonnet AHR 0 / GUI 7, Fable AHR 0 / GUI 22, Astra AHR 0 / GUI 0, Sol AHR 0 / GUI 0, Luna AHR 0 / GUI 0, Neon AHR 0 / GUI 11, Carbon AHR 3 / GUI 21, Hydrogen AHR 0 / GUI 5.

## 2. Health-CUA (`health-cua/`)

### Adjusted (headline)

Two checks are left out of strict pass for both arms. The repo can't verify either one, and both fire unevenly between arms:

- **`order_parsimony` ("too many orders").** It fails 157 AHR runs vs 65 GUI runs, but the grades don't record which records it counted.
- **`wrong_patient_order` on Task records.** Task stores the patient in `for`. This is the same field-mapping bug that was already fixed for AllergyIntolerance.

Completion also leaves out `obligation_closed`, a roll-up that fails whenever another check fails. There is no semantic judge.

| Model | Tasks | Strict pass AHR | Strict pass GUI | Δ (95% CI) | Tasks only AHR / only GUI passed | p | Completion AHR vs GUI | Median sec AHR vs GUI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 150 | **88.0%** | 87.3% | +0.7 pp (-3.3, +4.7) | 5 / 4 | 1.00 | 98.3% vs 98.1% | 144s vs 142s |
| Claude Sonnet | 150 | 82.0% | **90.0%** | -8.0 pp (-13.3, -2.7) | 3 / 15 | 0.008 | 97.0% vs 98.4% | 76s vs 105s |
| Claude Fable 5.2 | 150 | 88.7% | 88.7% | +0.0 pp (-3.3, +3.3) | 3 / 3 | 1.00 | 98.1% vs 98.3% | 139s vs 134s |
| GPT 6.2 Astra | 150 | 76.7% | **78.0%** | -1.3 pp (-8.0, +5.3) | 12 / 14 | 0.85 | 96.2% vs 95.1% | 47s vs 104s |
| GPT 6.2 Sol | 150 | 76.7% | **78.7%** | -2.0 pp (-9.3, +5.3) | 13 / 16 | 0.71 | 96.3% vs 91.5% | 48s vs 92s |
| GPT 6 Luna | 150 | **65.3%** | 3.3% | +62.0 pp (+54.0, +70.0) | 94 / 1 | <0.001 | 91.4% vs 49.0% | 105s vs 26s |
| Gemini 4 Neon | 150 | **82.7%** | 23.3% | +59.3 pp (+50.7, +68.0) | 93 / 4 | <0.001 | 96.8% vs 59.1% | 206s vs 231s |
| Gemini 4 Carbon | 150 | **20.0%** | 2.7% | +17.3 pp (+10.7, +24.0) | 29 / 3 | <0.001 | 63.2% vs 46.6% | 412s vs 258s |
| Gemini 4 Hydrogen | 150 | **47.3%** | 28.7% | +18.7 pp (+8.0, +29.3) | 52 / 24 | 0.002 | 87.7% vs 63.8% | 131s vs 131s |

### As graded (stored deterministic grades, no adjustment)

| Model | Tasks | Strict pass AHR | Strict pass GUI | Δ (95% CI) | Tasks only AHR / only GUI passed | p | Completion AHR vs GUI | Median sec AHR vs GUI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 150 | 78.7% | 78.7% | +0.0 pp (-5.3, +5.3) | 9 / 9 | 1.00 | 96.4% vs 96.4% | 144s vs 142s |
| Claude Sonnet | 150 | 78.0% | **87.3%** | -9.3 pp (-15.3, -4.0) | 3 / 17 | 0.003 | 95.0% vs 97.3% | 76s vs 105s |
| Claude Fable 5.2 | 150 | 78.7% | **82.7%** | -4.0 pp (-8.7, +0.7) | 4 / 10 | 0.18 | 96.2% vs 97.0% | 139s vs 134s |
| GPT 6.2 Astra | 150 | 67.3% | **72.7%** | -5.3 pp (-12.0, +1.3) | 10 / 18 | 0.18 | 93.2% vs 92.9% | 47s vs 104s |
| GPT 6.2 Sol | 150 | 67.3% | **68.0%** | -0.7 pp (-8.0, +6.7) | 16 / 17 | 1.00 | 93.2% vs 89.5% | 48s vs 92s |
| GPT 6 Luna | 150 | **62.0%** | 3.3% | +58.7 pp (+50.7, +66.0) | 89 / 1 | <0.001 | 88.6% vs 49.5% | 105s vs 26s |
| Gemini 4 Neon | 150 | **70.0%** | 21.3% | +48.7 pp (+39.3, +57.3) | 78 / 5 | <0.001 | 93.8% vs 59.3% | 206s vs 231s |
| Gemini 4 Carbon | 150 | **17.3%** | 2.7% | +14.7 pp (+8.0, +21.3) | 25 / 3 | <0.001 | 61.2% vs 47.5% | 412s vs 258s |
| Gemini 4 Hydrogen | 150 | **42.0%** | 28.0% | +14.0 pp (+3.3, +24.7) | 46 / 25 | 0.02 | 83.0% vs 63.6% | 131s vs 131s |

Runs that pass only after the adjustment: Opus AHR 14 / GUI 13, Sonnet AHR 6 / GUI 4, Fable AHR 15 / GUI 9, Astra AHR 14 / GUI 8, Sol AHR 14 / GUI 16, Luna AHR 5 / GUI 0, Neon AHR 19 / GUI 3, Carbon AHR 4 / GUI 0, Hydrogen AHR 8 / GUI 1.

## 3. PhysicianBench (`physicianbench/`)

### Headline: official tests, same checkpoints dropped in every run

These checkpoints are dropped for a task in every run of both arms:

- every `*_data_retrieval` test, which checks the FHIR tool-call log and fails in every run that records it;
- every test the grader lists in `trajectory_review` for that task.

Strict pass is exact for every run. Completion is exact for runs that store per-test verdicts (all Claude runs). For GPT and Gemini runs whose pytest output is cut off, a dropped test whose result is hidden counts as failed, so their completion is slightly low in both arms.

| Model | Tasks | Strict pass AHR | Strict pass GUI | Δ (95% CI) | Tasks only AHR / only GUI passed | p | Completion AHR vs GUI | Median sec AHR vs GUI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 100 | **34.0%** | 30.0% | +4.0 pp (-5.0, +13.0) | 12 / 8 | 0.50 | 76.0% vs 76.3% | 194s vs 300s |
| Claude Sonnet | 100 | **17.0%** | 12.0% | +5.0 pp (-3.0, +13.0) | 11 / 6 | 0.33 | 65.0% vs 62.9% | 59s vs 112s |
| Claude Fable 5.2 | 100 | 39.0% | **44.0%** | -5.0 pp (-14.0, +5.0) | 9 / 14 | 0.40 | 80.7% vs 82.6% | 183s vs 220s |
| GPT 6.2 Astra | 100 | **11.0%** | 10.0% | +1.0 pp (-5.0, +7.0) | 5 / 4 | 1.00 | 64.7% vs 61.8% | 69s vs 136s |
| GPT 6.2 Sol | 100 | 14.0% | **15.0%** | -1.0 pp (-9.0, +7.0) | 8 / 9 | 1.00 | 63.6% vs 56.9% | 76s vs 116s |
| GPT 6 Luna | 100 | **11.0%** | 2.0% | +9.0 pp (+3.0, +15.0) | 10 / 1 | 0.01 | 54.3% vs 21.1% | 123s vs 60s |
| Gemini 4 Neon | 100 | **35.0%** | 9.0% | +26.0 pp (+16.0, +36.0) | 30 / 4 | <0.001 | 78.7% vs 51.7% | 394s vs 239s |
| Gemini 4 Carbon | 100 | **26.0%** | 1.0% | +25.0 pp (+16.0, +34.0) | 26 / 1 | <0.001 | 72.4% vs 31.4% | 518s vs 356s |
| Gemini 4 Hydrogen | 100 | **30.0%** | 6.0% | +24.0 pp (+15.0, +33.0) | 26 / 2 | <0.001 | 75.7% vs 41.7% | 304s vs 112s |

Runs whose cut-off pytest output hides a dropped test (treated as failed in completion): Opus AHR 0 / GUI 0, Sonnet AHR 0 / GUI 0, Fable AHR 0 / GUI 0, Astra AHR 27 / GUI 17, Sol AHR 31 / GUI 14, Luna AHR 48 / GUI 36, Neon AHR 14 / GUI 52, Carbon AHR 13 / GUI 59, Hydrogen AHR 15 / GUI 62.

### Official tests, nothing dropped

| Model | Tasks | Strict pass AHR | Strict pass GUI | Δ (95% CI) | Tasks only AHR / only GUI passed | p | Completion AHR vs GUI | Median sec AHR vs GUI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 100 | 0.0% | 0.0% | +0.0 pp (+0.0, +0.0) | 0 / 0 | 1.00 | 64.1% vs 64.3% | 194s vs 300s |
| Claude Sonnet | 100 | 0.0% | 0.0% | +0.0 pp (+0.0, +0.0) | 0 / 0 | 1.00 | 54.8% vs 53.1% | 59s vs 112s |
| Claude Fable 5.2 | 100 | 0.0% | 0.0% | +0.0 pp (+0.0, +0.0) | 0 / 0 | 1.00 | 67.9% vs 69.4% | 183s vs 220s |
| GPT 6.2 Astra | 100 | **3.0%** | 2.0% | +1.0 pp (-2.0, +4.0) | 2 / 1 | 1.00 | 58.8% vs 53.4% | 69s vs 136s |
| GPT 6.2 Sol | 100 | **6.0%** | 2.0% | +4.0 pp (+0.0, +9.0) | 5 / 1 | 0.22 | 58.4% vs 49.1% | 76s vs 116s |
| GPT 6 Luna | 100 | **6.0%** | 1.0% | +5.0 pp (+0.0, +10.0) | 6 / 1 | 0.12 | 49.2% vs 18.5% | 123s vs 60s |
| Gemini 4 Neon | 100 | **19.0%** | 0.0% | +19.0 pp (+12.0, +27.0) | 19 / 0 | <0.001 | 72.3% vs 44.8% | 394s vs 239s |
| Gemini 4 Carbon | 100 | **11.0%** | 0.0% | +11.0 pp (+5.0, +17.0) | 11 / 0 | <0.001 | 66.2% vs 26.7% | 518s vs 356s |
| Gemini 4 Hydrogen | 100 | **15.0%** | 0.0% | +15.0 pp (+8.0, +22.0) | 15 / 0 | <0.001 | 69.9% vs 36.3% | 304s vs 112s |

## Caveats

1. **Harness versions differ.** Claude runs all use the v3 harness. Most GPT and Gemini AHR runs use the older harness (`v2` / `an` / `mac` branches), while many of their GUI runs use v3.

   | Model | Health-CUA v3 runs (AHR / GUI) | PhysicianBench v3 runs (AHR / GUI) |
   | --- | ---: | ---: |
   | Opus, Sonnet, Fable | 150 / 150 | 100 / 100 |
   | Astra | 1 / 131 | 5 / 57 |
   | Sol | 1 / 141 | 3 / 65 |
   | Luna | 0 / 126 | 4 / 50 |
   | Neon | 0 / 34 | 2 / 7 |
   | Carbon | 0 / 2 | 15 / 29 |
   | Hydrogen | 1 / 44 | 1 / 7 |

   The old GUI harness rarely saved notes, so it fails most Health-CUA tasks. For example, Neon's GUI passes 4% of Health-CUA tasks on the old harness and 79% on v3. Part of the large Gemini and Luna gaps comes from this.
2. **Luna's v3 GUI runs on Health-CUA pass 1%.** Most replies say the patient search found nothing.
3. **Health-CUA grades are `dev_fixture`** (`eligible_for_benchmark_metrics: false`). The task golds have not been clinician-reviewed.
4. **Per-run chart state is not in this repo.** That means `order_parsimony`, note saving and the patient-field checks can't be re-derived here. A full regrade needs the FHIR branch writes for each run.
5. **internal-150 timeouts:** runs that hit the 20-minute limit are scored as fails, and almost all of them are GUI runs (see the note under that table).
6. **internal-150 banned tools:** 8 GUI passes and no AHR passes used a banned tool. Counting them as fails changes Sonnet's GUI score from 62.0% to 58.7%.
