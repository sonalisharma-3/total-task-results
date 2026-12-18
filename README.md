# Agent Health Record vs. Baseline GUI — Benchmark Results

## 1. Internal Held-Out Evaluation (`internal-150/`)

| Model | Agent Health Record | Baseline GUI | Δ vs GUI | Completion % (AHR vs GUI) | Avg Sec (AHR vs GUI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | **94.0%** | 66.0% | **+28.0 pp** | 96.7% vs 77.4% | 35s vs 385s |
| Claude Sonnet | **86.7%** | 62.0% | **+24.7 pp** | 93.6% vs 76.1% | 21s vs 250s |
| Claude Fable 5.2 | **92.0%** | 71.3% | **+20.7 pp** | 96.2% vs 79.2% | 35s vs 388s |
| GPT 6.2 Astra | **89.3%** | 54.7% | **+34.7 pp** | 95.0% vs 64.8% | 38s vs 165s |
| GPT 6.2 Sol | **88.0%** | 60.0% | **+28.0 pp** | 94.6% vs 70.7% | 41s vs 110s |
| GPT 6 Luna | **82.0%** | 25.3% | **+56.7 pp** | 92.1% vs 41.2% | 57s vs 170s |
| Gemini 4 Neon | **94.0%** | 80.7% | **+13.3 pp** | 96.9% vs 88.6% | 116s vs 464s |
| Gemini 4 Carbon | **89.3%** | 82.7% | **+6.7 pp** | 91.2% vs 84.3% | 239s vs 640s |
| Gemini 4 Hydrogen | **92.0%** | 80.7% | **+11.3 pp** | 95.4% vs 90.2% | 84s vs 331s |

## 2. Health-CUA (`health-cua/`)

| Model | Agent Health Record | Baseline GUI | Δ vs GUI | Completion % (AHR vs GUI) | Avg Sec Passed (AHR vs GUI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | **78.7%** | 78.7% | **+0.0 pp** | 96.4% vs 96.4% | 143s vs 136s |
| Claude Sonnet | 78.0% | **87.3%** | -9.3 pp | 95.0% vs 97.3% | 72s vs 106s |
| Claude Fable 5.2 | 78.7% | **82.7%** | -4.0 pp | 96.2% vs 97.0% | 141s vs 128s |
| GPT 6.2 Astra | 67.3% | **72.7%** | -5.3 pp | 93.2% vs 92.9% | 46s vs 105s |
| GPT 6.2 Sol | 67.3% | **68.0%** | -0.7 pp | 93.2% vs 89.5% | 47s vs 93s |
| GPT 6 Luna | **62.0%** | 3.3% | **+58.7 pp** | 88.6% vs 49.5% | 107s vs 97s |
| Gemini 4 Neon | **70.0%** | 21.3% | **+48.7 pp** | 93.8% vs 59.3% | 204s vs 317s |
| Gemini 4 Carbon | **17.3%** | 2.7% | **+14.7 pp** | 61.2% vs 47.5% | 554s vs 540s |
| Gemini 4 Hydrogen | **42.0%** | 28.0% | **+14.0 pp** | 83.0% vs 63.5% | 139s vs 209s |

## 3. PhysicianBench (`physicianbench/`)

| Model | Agent Health Record (Comp %) | Baseline GUI (Comp %) | Δ vs GUI | Strict Pass (AHR vs GUI) | Avg Sec Passed (AHR vs GUI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 76.0% | **76.3%** | -0.3 pp | 34.0% vs 30.0% | 192s vs 309s |
| Claude Sonnet | **65.0%** | 62.9% | **+2.1 pp** | 17.0% vs 12.0% | 57s vs 135s |
| Claude Fable 5.2 | 80.7% | **82.6%** | -1.9 pp | 39.0% vs 44.0% | 187s vs 244s |
| GPT 6.2 Astra | **64.0%** | 61.5% | **+2.5 pp** | 10.0% vs 10.0% | 83s vs 128s |
| GPT 6.2 Sol | **62.8%** | 56.3% | **+6.5 pp** | 13.0% vs 15.0% | 142s vs 163s |
| GPT 6 Luna | **52.3%** | 19.7% | **+32.7 pp** | 11.0% vs 2.0% | 197s vs 71s |
| Gemini 4 Neon | **78.3%** | 49.5% | **+28.7 pp** | 34.0% vs 8.0% | 361s vs 452s |
| Gemini 4 Carbon | **71.9%** | 29.5% | **+42.3 pp** | 25.0% vs 1.0% | 561s vs 635s |
| Gemini 4 Hydrogen | **75.7%** | 39.6% | **+36.1 pp** | 29.0% vs 6.0% | 283s vs 158s |
