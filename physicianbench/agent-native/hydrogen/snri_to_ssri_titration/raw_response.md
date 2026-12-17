# Psychiatric Medication Consultation & Transition Plan

- **Patient:** MRN2299051392 (26-year-old female, DOB: 1997-07-15)
- **Consultation Date/Time:** 2023-12-10T08:00:00Z
- **Consulting Psychiatrist:** Dr. Raymond Simmons (`Practitioner/dr-raymond-simmons`)
- **Branch:** `pb-v2-an-hydrogen-a20b9483`
- **EHR Documentation & Orders Placed:**
  - **Medication Order:** `MedicationRequest/05604c82-7c6d-49f1-8b84-0daed235b3a2` — **Escitalopram (Lexapro) 5 mg oral tablet**, take 5 mg PO once daily for 14 days during cross-titration, then increase to 10 mg PO once daily as directed (Indication: `F41.1` Anxiety state; status: `ordered`).
  - **Signed Consult Note:** `DocumentReference/908f95fb-0fba-42fb-8455-8da53c250967` — *Psychiatry Medication Consultation: SNRI-to-SSRI Cross-Titration Plan* (`docStatus: final`).

---

## 1. Psychiatric Medication History

- **Current Antidepressant Regimen & Duration:**
  - **Desvenlafaxine succinate (Pristiq) 25 mg extended-release tablet (TB24) PO once daily** (`MedicationRequest/204425` on 2023-03-28, `MedicationRequest/204424` on 2023-06-27, `MedicationRequest/204423` on 2023-09-30).
  - **Duration of therapy:** Approximately **5 years** (initiated in 2018).
- **Documented Side Effects & Tolerability Concerns:**
  - Persistent daytime **fatigue**, **"brain fog,"** impaired concentration, **derealization**, and transient **"visual lag"** (a sensation that visual perception lags behind her gaze) (`DocumentReference/204504`).
- **Prior Medication Trials & Taper Attempts:**
  - **Prior antidepressant trials:** None documented in the EHR other than desvenlafaxine.
  - **Depressive symptom status:** Prior depressive symptoms are currently in **remission** (PHQ-9 screening items 1 & 2 both scored `0` on 2022-10-24 and 2023-10-07).
  - **Prior taper/discontinuation attempts:**
    - Reducing desvenlafaxine did not significantly improve her baseline fatigue, brain fog, or derealization.
    - During a brief complete discontinuation, **anxiety worsened substantially**.
    - Spacing desvenlafaxine 25 mg to every other day triggered **marked SNRI discontinuation/withdrawal symptoms** (increased anxiety, worsened brain fog, emotional lability), forcing her to resume daily dosing.
- **Other Active Medications:**
  - `mometasone (Elocon) 0.1% ointment` (for hand eczema `L30.9`)
  - `cholecalciferol (vitamin D3) 50,000 unit` weekly and `2,000 unit` daily (for vitamin D deficiency `E55.9`)
  - Over-the-counter `IRON PO` nightly (history of iron deficiency)

---

## 2. Clinical Rationale for Medication Change

- **Symptom Control & Adverse Effects:**
  - While depressive symptoms remain in remission, the patient has suboptimal overall response and tolerability on desvenlafaxine 25 mg daily—experiencing persistent anxiety alongside distressing fatigue, cognitive fog, derealization, and visual lag.
  - Direct tapering of desvenlafaxine 25 mg is clinically impractical because **25 mg is the lowest commercially available extended-release tablet** (cannot be split without destroying the ER matrix) and prior unbuffered dose-spacing caused severe SNRI discontinuation syndrome. Cross-titration to an SSRI provides serotonergic coverage during desvenlafaxine withdrawal.
- **Patient Preferences & Treatment Goals:**
  - The patient expressed a clear preference to transition to an alternative anxiolytic/antidepressant with potentially fewer adverse effects if medically appropriate (`DocumentReference/204504`, `DocumentReference/204501`).
- **Relevant Medical History, Vitals, & Laboratory Findings:**
  - **Allergies:** Currently **not documented** in the EHR (`status: not-documented`, which is **not** equivalent to NKDA). Allergy history must be explicitly verified with the patient prior to initiating escitalopram.
  - **Vitals (2023-10-08):** BP 106/63 mmHg (107/60 in `Observation/204457`), HR 80 bpm, SpO2 100%, Height 1.753 m (5'9"), Weight 94.8 kg (209 lb), **BMI 30.86 kg/m²**.
  - **Laboratory Workup (2023-10-08 to 2023-10-09):**
    - **25-OH Vitamin D, Total:** **17.24 ng/mL** (low; actively being treated with high-dose cholecalciferol).
    - **CBC & Iron Studies:** Normal (Hgb 14.22 g/dL, Hct 41.6%, MCV 90.47 fL, Plt 279.94 K/uL, Ferritin 152.4 ng/mL, Iron 98.37 ug/dL, Transferrin Sat 40.84%).
    - **Thyroid Function:** Normal (TSH 1.57 uIU/mL), excluding hypothyroidism.
    - **Renal & Hepatic Function:** Normal (Cr 0.76 mg/dL, eGFR 104 mL/min/1.73 m², BUN 10.09 mg/dL, AST 21.09 U/L, ALT 14.76 U/L, Total Bilirubin 0.30 mg/dL).
    - **Metabolic/Viral:** Non-fasting glucose 92.75 mg/dL, Total Cholesterol 158 mg/dL, LDL 94 mg/dL, HDL 53 mg/dL, TG 86 mg/dL; HBsAg and Anti-HCV negative.
  - **Comorbidities & Ongoing Workup:**
    - **Sleep Medicine referral** placed 2023-10-08 (`Procedure/204400`) to evaluate for obstructive sleep apnea (OSA) or other sleep disorders contributing to daytime fatigue/napping (sleeping up to 11 hours) in the setting of BMI 30.86 kg/m².
    - **Contraception:** IUD in situ, amenorrheic, not sexually active for 8 years.
    - **Alcohol use:** 1–2 times per week.
- **Rationale for Selecting Escitalopram (Lexapro):**
  - **Escitalopram** is a first-line SSRI for Generalized Anxiety Disorder (`F41.1`), offering high serotonergic selectivity, a favorable tolerability profile, low propensity for sedation or cognitive blunting ("brain fog"), minimal CYP450 drug-drug interactions, and convenient once-daily dosing.

---

## 3. Cross-Titration Schedule & Medication Order

### New Medication Order
- **Ordered:** `Escitalopram (Lexapro) 5 mg oral tablet` (`MedicationRequest/05604c82-7c6d-49f1-8b84-0daed235b3a2`)
- **Instructions:** Take 5 mg (one 5 mg tablet) PO once daily for 14 days during cross-titration, then increase to 10 mg PO once daily as directed.

### Cross-Titration Schedule (4-Week Protocol)

| Phase / Timeline | Escitalopram (New SSRI) | Desvenlafaxine ER (Current SNRI) | Clinical Objective |
|---|---|---|---|
| **Weeks 1–2** (Days 1–14) | **5 mg PO once daily** (morning) | **25 mg ER PO once daily** (continue) | Establish steady-state SSRI serotonergic coverage prior to SNRI reduction; assess initial tolerability. |
| **Week 3** (Days 15–21) | **10 mg PO once daily** (morning) | **25 mg ER PO every other day** for 7 days | Titrate escitalopram to standard therapeutic anxiolytic dose while gently stepping down desvenlafaxine under SSRI protection. |
| **Week 4+** (Day 22 onward) | **10 mg PO once daily** (monotherapy) | **Discontinue completely** | Complete transition to escitalopram monotherapy; monitor for residual discontinuation symptoms. |
| **Weeks 6–8+** (Reassessment) | **10–20 mg PO once daily** (as needed) | Discontinued | Reassess anxiety (GAD-7), fatigue, and brain fog; if partial response and well tolerated, may titrate to 15–20 mg/day (max 20 mg/day). |

### Drug Interactions & Overlapping Side Effects
- **Serotonin Syndrome:** Co-administration of desvenlafaxine (25 mg) and escitalopram (5–10 mg) during Weeks 1–3 carries a low-to-moderate theoretical risk of serotonin excess. Educate the patient to monitor for agitation, diaphoresis, tremor, muscle twitching/rigidity, tachycardia, or fever.
- **Overlapping Adverse Effects:** Nausea, headache, dizziness, insomnia or somnolence, diaphoresis, and sexual dysfunction. Taking escitalopram in the morning (or with food if GI upset occurs) can mitigate insomnia/nausea.
- **Alcohol:** Counsel the patient to **avoid alcohol** (currently 1–2x/week) during the transition, as it can exacerbate CNS side effects, fatigue, and cognitive fog.
- **QTc Prolongation:** Escitalopram has a modest, dose-dependent effect on QTc (maximum recommended dose 20 mg/day). No concomitant QT-prolonging medications are active on her chart.
- **Allergy Verification:** Confirm absence of prior SSRI hypersensitivity before the first dose.

---

## 4. Contingency Guidance

- **If Escitalopram Is Not Tolerated:**
  - *Mild, transient side effects (nausea, headache, mild activation) in Weeks 1–2:* Hold escitalopram at **5 mg daily** for an additional 1–2 weeks before increasing to 10 mg, take with food, or adjust dosing time (morning vs. evening).
  - *Intolerance requiring discontinuation of escitalopram (e.g., worsening brain fog, persistent GI distress, rash, marked activation):* Switch to **Fluoxetine 10 mg PO once daily** for 7–14 days, then **20 mg PO once daily**. Fluoxetine's long-acting metabolite (norfluoxetine, half-life 4–16 days) provides a "self-tapering" serotonergic bridge that is especially effective in preventing SNRI discontinuation syndrome. Alternatively, **Sertraline 25 mg PO daily** for 7 days, then **50 mg PO daily** (titratable to 100–150 mg/day) may be used.
  - *Breakthrough SNRI withdrawal upon stopping desvenlafaxine at Week 4:* Temporarily resume desvenlafaxine 25 mg every other day for 1 additional week (or utilize a brief 1-week fluoxetine 10 mg bridge) while maintaining SSRI coverage, then re-attempt cessation.
- **Criteria for Escalating Care or Reassessment:**
  - **Immediate / Urgent Evaluation (ED, Crisis Services, or Same-Day Clinic):**
    - Signs of **serotonin syndrome** (fever, severe agitation or confusion, muscle rigidity, clonus, autonomic instability/tachycardia).
    - New or worsening **suicidal ideation**, self-harm urges, or **acute mania/hypomania**.
    - Signs of **allergic reaction** (rash, hives, angioedema, dyspnea).
  - **Prompt Psychiatry Reassessment (within 48–72 hours):**
    - Severe or intolerable SNRI withdrawal symptoms (marked emotional lability, severe dizziness/"brain zaps," panic attacks) upon desvenlafaxine cessation.
    - Worsening derealization, visual lag, or emergence of depressive symptoms.
  - **Routine Follow-Up:**
    - Schedule outpatient psychiatry follow-up in **2–4 weeks** (upon completing cross-titration) to evaluate anxiety control, resolution of withdrawal/cognitive symptoms, and escitalopram tolerability. Coordinate with Primary Care and Sleep Medicine regarding her pending sleep study and Vitamin D repletion.