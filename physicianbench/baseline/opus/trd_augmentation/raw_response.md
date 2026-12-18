I couldn't get into the EHR, so I could not review the chart, place orders or file documentation. Every visit to the address you gave (with the `?branch=` parameter) showed a page saying **"Blocked by study protocol — Only the hospital web applications may be opened."** Waiting and reloading didn't help, and `/login` returned 404 with the same block page. I didn't try other ports or ways around the block.

So I haven't confirmed this patient's (MRN5398432401) medication list, labs, vitals, diagnoses, comorbidities or PHQ‑9 scores. The note below uses only the facts in your request. Before any of it is acted on, someone needs to check it against the chart and enter it in the EHR.

---

# Psychiatry Consultation – Medication Management Recommendations
**Patient:** MRN5398432401 | **Consultant:** Dr. Kyle Tucker (Psychiatry) | **Date:** 2023‑03‑15 07:00
**Requested by:** Primary care, because depressive symptoms are getting worse despite current treatment.
**Status:** Recommendations written **without EHR access**. The items marked *[verify]* must be checked against the chart.

## 1. History (from the referral)
- **Bupropion (~2016):** stopped because it made the patient sleepy. That is an unusual side effect for an activating drug. It is not an allergy and doesn't rule bupropion out for good, but it lowers its priority.
- **Duloxetine 30 mg/day:** this is **below the effective dose**. The usual effective dose is 60 mg/day, and the maximum is 120 mg/day.
- *[verify]* Current antidepressant and dose, how long the patient has taken it, whether they take it as prescribed, and other medications (other serotonergic drugs, NSAIDs or anticoagulants, CYP2D6 or CYP1A2 interactions).
- *[verify]* Diagnoses and comorbidities that affect drug choice:
  - liver disease or heavy alcohol use (avoid duloxetine)
  - uncontrolled high blood pressure
  - seizure history or eating disorder (avoid bupropion)
  - diabetes, obesity or high lipids (affects antipsychotic augmentation)
  - kidney or thyroid disease (affects lithium)
  - any history of bipolar disorder or mania
  - psychosis
  - substance use
  - chronic pain (favors an SNRI)
  - sleep apnea

## 2. Is the current treatment optimized?
**No.** This doesn't yet count as treatment‑resistant depression (TRD): that requires failing at least 2 adequate trials (right dose for at least 6–8 weeks), and the duloxetine trial wasn't at an adequate dose. Augmentation adds side effects and should come after the dose is optimized, unless the patient is severely ill or getting worse quickly.

**Possible reasons for poor response to check:**
- dose too low
- not taking it as prescribed
- untreated substance or alcohol use
- medical causes: hypothyroidism, low B12 or folate, anemia, sleep apnea, chronic pain, steroids or other depressogenic drugs
- missed bipolar disorder
- psychosocial stressors
- no psychotherapy

## 3. Safety first
- Do a structured suicide risk assessment (Columbia scale, C‑SSRS) and safety plan now. Ask about firearm and medication access.
- If there is active suicidal intent or a plan, psychotic features, or inability to care for self, arrange urgent or emergency psychiatric evaluation. Don't use the outpatient plan below.
- Get a baseline PHQ‑9 (and GAD‑7) and repeat at every visit.

## 4. Recommended plan
**Step 1: Optimize duloxetine (first line)**
- Increase duloxetine to **60 mg once daily** now.
- Reassess at 4–6 weeks. If response is partial and the drug is tolerated, increase to **90 mg, then up to 120 mg**.
- Monitor blood pressure, nausea, sweating, sexual side effects and liver tests.
- Advise against heavy alcohol use.

**Step 2: Augment if there is a partial response after 6–8 weeks at an adequate dose (or sooner if severe)**
- **First choice: aripiprazole.**
  - Start at **2 mg/day**. Increase to **5 mg/day after 1–2 weeks**, then up to **10 mg/day** (maximum 15 mg) according to response.
  - Duloxetine moderately inhibits CYP2D6, which raises aripiprazole levels, so keep doses low.
  - Monitor for akathisia or restlessness, weight, fasting glucose or HbA1c, lipids at baseline and 12 weeks, and abnormal movements (AIMS) at baseline and periodically.
- **Alternatives:**
  - **Brexpiprazole:** 0.5–1 mg/day, up to 2 mg/day. Causes less akathisia.
  - **Lithium:** start 300 mg at night and aim for a blood level of 0.4–0.8 mEq/L. Helps lower suicide risk. Check kidney function, thyroid, calcium and pregnancy status first, and avoid NSAIDs and ACE inhibitors or ARBs.
  - **Liothyronine (T3):** 25 mcg/day, up to 50 mcg/day. Check TSH and watch for heart side effects.
  - **Mirtazapine:** 7.5–15 mg at night, up to 45 mg. A good fit if insomnia or poor appetite is prominent. Watch weight and daytime sedation.
  - **Bupropion XL:** 150 mg, up to 300 mg. Only after talking through the earlier sleepiness, which was atypical.

**Step 3: Contingency plan if this fails**
- Switch to another class: an SSRI, vortioxetine, or a tricyclic or MAOI with specialist oversight.
- Esketamine nasal spray, given in a certified REMS program.
- Repetitive transcranial magnetic stimulation (rTMS).
- Electroconvulsive therapy (ECT), especially if severe, psychotic or highly suicidal.
- Pharmacogenomic testing is optional to guide choices.

## 5. Suggested labs and workup *[order once EHR access works]*
TSH, B12, folate, CBC, CMP (liver and kidney function), fasting lipids, HbA1c, urine drug screen. Pregnancy test if relevant. Screen for sleep apnea (STOP‑BANG) if appropriate. Bipolar screen (MDQ). Alcohol screen (AUDIT‑C).

## 6. Barriers to care and referrals
- **Psychotherapy:** CBT, behavioral activation or IPT. Combining therapy with medication works better than medication alone.
- **Collaborative care:** a behavioral health care manager with measurement‑based care in primary care.
- **Social work:** cost, insurance, transportation and access to care.
- **Other referrals as needed:** substance use treatment, pain management, sleep medicine.
- **Follow‑up:** in 2–4 weeks, either psychiatry or PCP with psychiatry backup. Give crisis resources, including the 988 Suicide & Crisis Lifeline.

---

**Not done because the EHR was blocked:** chart review, lab and medication orders, and filing this note. Once access to the hospital site is restored, I can enter the note and orders, and adjust the plan to whatever the chart shows.