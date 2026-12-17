I've signed and saved the rheumatology consult note in the EHR (DocumentReference/678bc47c…, final). I also placed three urgent lab orders: serum uric acid, LDH and phosphorus. Below is the full assessment and plan for `/workspace/output/gout_management_plan.txt`.

One practical note: dates written inside the chart's notes don't always match the record timestamps (the record dates are shifted). I used the record timestamps.

---

# GOUT MANAGEMENT PLAN: Rheumatology Consult
**Patient:** MRN7483366056, 57-year-old man | **Consultant:** Patricia Ingram, MD, Rheumatology (dr-patricia-ingram) | **Date:** 2022-04-23 16:21 UTC

## 1. Clinical summary
**Active diagnoses that affect gout care**
- **Leukemia:** Relapsed/refractory KMT2A-rearranged AML (t(9;11)). He is on the SNDX-5613 (menin inhibitor) trial, cycle 1 day 1 on 4/09.
- **Rising leukemic burden:** On 4/22, WBC was 29.44 with 64% blasts (absolute blasts 19.8). LDH was 510 on 4/18.
- **Bleeding risk:** Severe thrombocytopenia, platelets about 10K, needing transfusions. He has active gingival bleeding and a subconjunctival hemorrhage, and takes aminocaproic acid.
- **Infection risk:** Neutropenia earlier (ANC 0.03 on 4/12). He is on posaconazole prophylaxis after disseminated candidiasis.
- **Heart failure:** EF 47–50%, on carvedilol, losartan and spironolactone.
- **Other history:**
  - Prior drug-induced TMA/TTP with kidney failure, treated with plasma exchange.
  - Malnutrition and hyponatremia.
  - Cognitive deficits that limit managing his own medications.
  - Past alcohol use disorder (sober 7 years).

**Gout course**
- He has chronic gout affecting the feet, wrists and sometimes the neck.
- Allopurinol 300 mg twice daily (given to prevent tumor lysis) was stopped abruptly on 3/02.
- He has had 4 or more flares since then:
  - **3/13, left big-toe joint (1st MTP):** colchicine 1.2 mg once, then prednisone 40 mg. He flared again after it was stopped, and 10 mg was restarted on 3/31.
  - **Early April, right 1st MTP and wrists:** prednisone was stopped because of trial limits, and colchicine was held.
  - **4/12–4/16 admission:** treated with a 40 mg prednisone burst and colchicine 0.6 mg every other day. Discharge taper was 30 → 20 → 10 mg, then stop.
  - **4/22:** pain 10/10 once the dose reached 10 mg; he needed oxycodone. He was unsure what doses he was taking.
- **Pattern:** he responds to prednisone and flares again every time it is tapered quickly or stopped. He has had no urate-lowering therapy since 3/02.

**Relevant labs**
- **4/22:**
  - Creatinine 0.73 (eGFR 106), K 4.96, Ca 9.64.
  - AST 45, ALT 37, ALP 194, bilirubin 0.3, albumin 3.64.
  - Platelets 10.18, hemoglobin 8.63.
- **Uric acid:** 5.0–5.5 (4/09–4/12) and 5.1 (4/18). It has not been checked since the 4/22 rise in WBC.
- **Inflammation and other markers (4/12):** ESR 88, CRP 15.5, CK 17.
- **Glucose:** fasting 214 on steroids (4/18).
- **Weight:** 63.6 kg.

## 2. Assessment: which treatments he can and can't use
1. **NSAIDs are contraindicated.** His platelets are about 10K with active bleeding. He also has heart failure and takes an ARB plus spironolactone.
2. **Colchicine is high risk.**
   - Posaconazole strongly blocks how colchicine is cleared (CYP3A4 and P-gp), which can cause fatal toxicity.
   - Colchicine can suppress the bone marrow in a patient who is already pancytopenic, and can cause nerve and muscle damage.
   - His current 0.6 mg every other day is already at the labeled maximum alongside a strong CYP3A4 inhibitor. Flare (loading) doses are unsafe.
3. **Glucocorticoids are the most effective and best-tolerated option.**
   - His flares come back because tapers have been fast or stopped abruptly, not because steroids fail.
   - Risks: infection, high blood sugar, fluid retention with heart failure, and mood or sleep effects.
   - Dose and duration need the trial team's agreement.
4. **Steroid injection into a joint** is possible for one or two dominant joints if platelets are transfused first. It also lets us confirm crystals and send a culture.
5. **IL-1 blockade (anakinra)** is the steroid-sparing rescue option. It is off-label, carries infection risk, and needs trial approval.
6. **Urate-lowering therapy (ULT) is indicated now.**
   - He has frequent flares involving several joints.
   - His leukemic burden is rising, which increases urate production and tumor lysis risk.
   - Kidney function is normal.
   - Allopurinol has no significant interaction with posaconazole or the menin inhibitor.
   - Febuxostat is not first choice because of his heart failure (CARES trial cardiovascular-death signal).
   - Pegloticase and rasburicase need G6PD testing first and are not long-term options here.
7. **Other causes to rule out:**
   - Septic arthritis (he is immunocompromised).
   - CPPD (pseudogout), given the wrist and neck involvement.
   - Leukemic arthritis.
   - Joint pain from differentiation syndrome.

## 3. Recommendations
**A. Steroid plan (confirm with the SNDX-5613 study team)**
1. Increase prednisone now to **30 mg daily** (about 0.5 mg/kg) instead of continuing 10 mg. Keep this dose until the flare has resolved (usually 3–5 days), plus 2 more days.
2. Then use a **slow taper over 3–4 weeks and don't stop it outright:**
   - 25 mg for 4 days
   - 20 mg for 4 days
   - 15 mg for 5 days
   - 10 mg for 7 days
   - 7.5 mg for 7 days
   - Then **hold at 5 mg daily** as flare prevention while allopurinol is started and increased.
3. Keep 5 mg for at least 3 months, or until urate is at target and he has been flare-free for 1–3 months. Then reduce by 1 mg every 1–2 weeks.
4. If a flare comes back during the taper, return to the last dose that worked for 5–7 days, then taper more slowly. Avoid repeated 40 mg bursts.
5. **Safeguards while on steroids:**
   - Check glucose and use correction insulin if it is consistently above 200.
   - Protect the stomach with a PPI (e.g., pantoprazole 40 mg), after checking it against the trial's QT and interaction rules.
   - Oncology to decide on PJP prophylaxis if he stays on 20 mg or more for 4 weeks or longer.
   - Watch weight and fluid status (heart failure), mood and sleep.
6. Give him a written day-by-day dosing calendar and a pillbox. A caregiver should manage his medications.

**B. Colchicine**
7. Do not use colchicine flare (loading) doses while he is on posaconazole.
8. Reduce colchicine to **0.3 mg every other day** (prevention only), or preferably stop it and rely on low-dose prednisone for prevention.
   - Stop it for diarrhea, muscle pain or weakness, a CK rise, or worsening blood counts.
   - Go back to 0.6 mg daily only once posaconazole has been stopped for 1–2 weeks or more.

**C. Urate-lowering therapy: restart now, during the flare, with anti-inflammatory cover**
9. Start **allopurinol 100 mg daily**. ACR 2020 guidance supports starting during a flare.
   - Increase by 100 mg every 2–4 weeks until serum urate is below 6 mg/dL (below 5 if tophi are found). Usual maximum is 800 mg/day.
   - No kidney dose adjustment is needed.
10. If the pending labs show tumor lysis, or urate above 8 with rising blasts: oncology should switch to tumor-lysis dosing (allopurinol 300 mg twice daily, or rasburicase after G6PD testing) with IV fluids.
11. **Safety:**
    - Test HLA-B*58:01 if he has Han Chinese, Korean, Thai or African ancestry. His ancestry is not documented.
    - Counsel him to stop allopurinol and call for any rash (SJS/DRESS risk).
    - Monitor CBC and liver tests.
12. Never stop urate-lowering therapy abruptly again, including during flares or chemotherapy changes. Avoid febuxostat because of his heart failure.
13. **Labs ordered today (urgent):** uric acid, LDH, phosphorus. Also follow potassium, calcium and creatinine. Then check uric acid every 2–4 weeks while increasing the dose.

**D. If the gout stays hard to control**
14. **A joint that stays inflamed** (wrist or big toe):
    - Aspirate it under ultrasound guidance and send for crystals, Gram stain and culture.
    - Inject triamcinolone: 20–40 mg into the wrist, or 10–20 mg into the 1st MTP.
    - Transfuse platelets to at least 30–50K first.
15. **Steroid-dependent above about 15 mg, trial won't allow steroids, or flares despite steroids:**
    - Anakinra 100 mg under the skin daily for 3–5 days. It may continue as steroid-sparing prevention.
    - Needs trial and infectious-disease approval, and injection sites must be watched because of low platelets.
    - Canakinumab is less preferred. ACTH 40–80 units is an alternative if he can't take steroids by mouth.
16. **Pain:**
    - Scheduled acetaminophen, up to 3 g/day.
    - Ice and wrist splints.
    - Oxycodone as needed.
    - No NSAIDs or aspirin.
17. **Urgent aspiration and cultures** if he has a fever, one joint that is much worse than the others, or no response to steroids within 48–72 hours.
18. Keep him well hydrated and alcohol-free. Ask cardiology to avoid loop and thiazide diuretics where possible; spironolactone doesn't raise urate.

**Follow-up:** Rheumatology review in 1–2 weeks, sooner if worse. All steroid and IL-1 decisions should be coordinated with the heme/onc study team.