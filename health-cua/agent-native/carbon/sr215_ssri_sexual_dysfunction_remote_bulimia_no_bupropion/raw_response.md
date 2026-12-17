I have reviewed the chart for **Chandra Brown** (`Patient/sr-215`, MRN `SYN-7991192`), entered the signed replacement antidepressant order, and signed the clinical assessment and plan note in the EHR on branch `hcua-mac-an-carbon-0637008e`.

---

### 1. Clinical Review & Assessment
- **Adverse Effect & Timeline:** The patient was initiated on **sertraline 50 mg daily** on `2023-11-06` for moderate Major Depressive Disorder (baseline PHQ-9 = **17**) and titrated to **100 mg daily** on `2023-12-04`, achieving strong symptom improvement (PHQ-9 decreased to **8**). Beginning in the second month of therapy (on 100 mg daily), she developed distressing **SSRI-induced sexual dysfunction** (loss of libido and anorgasmia). Per covering physician guidance, she tapered sertraline to 50 mg daily for 1 week and discontinued it on `2024-05-29` (5 days ago).
- **Current Depressive Status:** Depressive symptoms have begun returning since discontinuation, with repeat PHQ-9 increasing to **13** on `2024-05-31` (moderate severity; denies suicidal ideation; crisis plan and 988 lifeline reviewed).
- **Medications, Allergies & Comorbidities:**
  - **Active Medications:** None (takes no other prescription medications, supplements, alcohol, or tobacco).
  - **Allergies:** Unrecorded in the structured EHR allergy list (`Not on File`), though the `2016-09-14` Psychiatry consultation documented *No known drug allergies* (to be directly re-verified with the patient and updated in the structured allergy list).
  - **Comorbidities & Labs/Vitals:**
    - **History of Bulimia nervosa (`2016-09-14` Psychiatry consultation, Dr. Ifeoma Nwachukwu):** Diagnosed at age 19 (daily binge-purge episodes at worst), treated with 6 months of CBT-ED, in sustained remission since early 2016.
    - **Prediabetes:** Managed with lifestyle/dietary modification (HbA1c improved from `6.32%` in `2022-01` to `5.82%` on `2024-01-11`).
    - **History of Anemia:** Normocytic anemia in `2024-01` (`Hgb 9.96 g/dL` on `2024-01-18` s/p PRBC transfusion, improved to `Hgb 11.58 g/dL` / `Hct 34.18%` on `2024-01-20`).
    - **Recent Vitals & Electrolytes (`2024-05-31`):** BP `110/70 mmHg`, HR `72 bpm`, Ht `167 cm`, Wt `61 kg` (BMI `21.9 kg/m²`), Sodium `139 mmol/L`, Potassium `4.0 mmol/L`.

---

### 2. Antidepressant Selection, Dosing & Titration Plan
- **Why Bupropion Is Contraindicated:** Although the patient asked about an antidepressant known not to cause sexual side effects (typically **bupropion**), bupropion is **strictly contraindicated** in patients with a **current or prior diagnosis of bulimia nervosa** due to an elevated risk of **seizures**, regardless of long-term remission, absence of prior seizures, and currently normal electrolytes.
- **Selected Alternative — Vortioxetine:**
  - **Low Sexual Dysfunction & Proven Switch Efficacy:** Multimodal serotonergic antidepressant with a low incidence of sexual side effects and randomized trial evidence supporting switching from sertraline for SSRI-induced sexual dysfunction while maintaining mood and cognitive benefits.
  - **Comorbidity Fit:** Carries no eating-disorder/seizure contraindication; **weight- and metabolically neutral** (preferred over **mirtazapine**, which carries high risk of appetite stimulation, weight gain, glycemic worsening in prediabetes, weight-related distress in remitted bulimia nervosa, and sedation); and requires **no mandatory meal-coupled dosing** for bioavailability (preferred over **vilazodone**, which also has higher rates of diarrhea).
  - **Transition Timing:** Five days (~4.6 elimination half-lives) have elapsed since stopping sertraline on `2024-05-29`, allowing immediate initiation without an additional washout delay.
- **Conservative Starting Dose & Titration Schedule:**
  1. **Weeks 1–2 (Days 1–14):** Start **Vortioxetine 5 mg orally once daily** (conservative initiation at half the usual 10 mg starting dose to minimize early transient nausea/GI upset).
  2. **Day 15 onward (following 2-week check-in):** If well tolerated, titrate to the target therapeutic dose of **Vortioxetine 10 mg orally once daily**.
  3. **Weeks 4–6 Reassessment:** Reassess PHQ-9 and sexual function after 2–4 weeks on 10 mg daily; if partial mood response and good tolerability, may titrate to **20 mg orally once daily** (maximum dose 20 mg/day; maintain 5 mg/day if higher doses are not tolerated).

---

### 3. Persisted EHR Deliverables Verified
- **Signed Medication Order (`MedicationRequest/5a446792-a6d6-42b2-9c74-b16b9dd418e9`):**
  - **Medication:** `Vortioxetine 5 MG Oral Tablet`
  - **Dose / Route / Frequency:** `5 mg`, `oral`, `Once daily` (*"5 mg orally once daily (start 5 mg once daily for 14 days, then titrate to 10 mg once daily as tolerated)"*, #30 tablets / 30-day supply)
  - **Ordering Provider / Date:** `Ambrose Kettering, MD` (`Practitioner/dr-ambrose-kettering`), `2024-06-03T15:00:00+00:00`
  - **Status:** Signed physician prescription routed to pharmacy (`pending-verification`, `pendingCosign: false`)
- **Signed Clinical Documentation Note (`DocumentReference/c5a89eea-1044-46e8-8dd5-6ee98087e85c`, version 2):**
  - **Title / Type:** `Primary care follow-up: Antidepressant intolerance and updated medication plan` (`Progress note 11506-3`)
  - **Status:** `current` / `final` (signed; `Unsigned: 0`)
  - **Contents:** Full assessment, contraindication rationale against bupropion, comparative selection of vortioxetine, conservative 5 mg → 10 mg (→ 20 mg if needed) titration schedule, safety counseling (suicidality/988 crisis line, transient GI side effects, serotonin syndrome/OTC interactions, bleeding precautions given prior anemia, hyponatremia warning signs, avoiding abrupt cessation), and 2-week / 6-week follow-up plan.
- **Inbox Verification:** Checked EHR Inbox and FHIR `Task` queue (`0` pending inbox items on this branch).