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

| Model | Agent Health Record | Baseline GUI | Δ vs GUI | Completion % (AHR vs GUI) | Avg Sec (AHR vs GUI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | **31.3%** | 29.3% | **+2.0 pp** | 75.9% vs 75.7% | 152s vs 150s |
| Claude Sonnet | 31.3% | **36.7%** | -5.3 pp | 76.1% vs 77.5% | 77s vs 114s |
| Claude Fable 5.2 | 31.5% | **32.1%** | -0.6 pp | 75.4% vs 76.5% | 150s vs 139s |
| GPT 6.2 Astra | **67.3%** | 36.0% | **+31.3 pp** | 93.2% vs 76.5% | 47s vs 111s |
| GPT 6.2 Sol | **67.8%** | 30.2% | **+37.6 pp** | 93.3% vs 72.7% | 49s vs 91s |
| GPT 6 Luna | **62.0%** | 3.3% | **+58.7 pp** | 88.6% vs 49.5% | 116s vs 41s |
| Gemini 4 Neon | **70.0%** | 10.7% | **+59.3 pp** | 93.8% vs 55.0% | 219s vs 266s |
| Gemini 4 Carbon | **17.3%** | 2.7% | **+14.7 pp** | 61.2% vs 47.5% | 439s vs 275s |
| Gemini 4 Hydrogen | **42.0%** | 5.3% | **+36.7 pp** | 82.8% vs 55.2% | 140s vs 164s |

## 3. PhysicianBench (`physicianbench/`)

| Model | Agent Health Record (Comp %) | Baseline GUI (Comp %) | Δ vs GUI | Strict Pass (AHR vs GUI) | Avg Sec (AHR vs GUI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | **65.0%** | 63.7% | **+1.3 pp** | 0.0% vs 0.0% | 201s vs 358s |
| Claude Sonnet | **58.2%** | 53.1% | **+5.2 pp** | 0.0% vs 0.0% | 62s vs 142s |
| Claude Fable 5.2 | 69.0% | **69.4%** | -0.4 pp | 0.0% vs 0.0% | 190s vs 270s |
| GPT 6.2 Astra | **59.7%** | 54.0% | **+5.7 pp** | 3.1% vs 2.0% | 133s vs 150s |
| GPT 6.2 Sol | **58.5%** | 49.1% | **+9.4 pp** | 6.2% vs 2.1% | 139s vs 129s |
| GPT 6 Luna | **50.7%** | 18.5% | **+32.2 pp** | 6.2% vs 1.0% | 178s vs 61s |
| Gemini 4 Neon | **72.7%** | 44.8% | **+27.8 pp** | 19.4% vs 0.0% | 387s vs 280s |
| Gemini 4 Carbon | **71.8%** | 26.7% | **+45.2 pp** | 12.9% vs 0.0% | 537s vs 455s |
| Gemini 4 Hydrogen | **69.9%** | 36.3% | **+33.6 pp** | 15.0% vs 0.0% | 260s vs 154s |
