### Summary of Clinical Review, Medication Plan, and Persisted EHR Actions

**Patient:** Chandra Brown (`Patient/sr-215`, MRN `SYN-7991192`, DOB 1979-12-27, 44-year-old female)  
**Authoring Clinician:** Ambrose Kettering, MD (`Practitioner/dr-ambrose-kettering`)  
**Date:** 2024-06-03  
**Branch:** `hcua-an-neon-2dfdaed5`

---

### 1. Review of History & Current Clinical Status
- **Adverse Effect & Timeline:** Started sertraline 50 mg PO daily on 2023-11-06 for Major Depressive Disorder, single episode, moderate (baseline PHQ-9: 17) and increased to 100 mg PO daily on 2023-12-04. Depressive symptoms responded well (PHQ-9 improved to 8), but she developed distressing sexual dysfunction (loss of libido and anorgasmia) beginning in the second month of therapy (~January 2024). Per covering physician advice, she tapered to 50 mg daily for 1 week and stopped sertraline on **2024-05-29** (5 days ago).
- **Current Depressive Symptoms:** Returning low mood since discontinuation; repeat telephone PHQ-9 on 2024-05-31 was **13** (moderate depression). Denies suicidal ideation, mania, psychosis, or seizures.
- **Current Medications:** None (sertraline status: `stopped`). No OTC medications, supplements, alcohol, or tobacco.
- **Allergies:** No structured `AllergyIntolerance` record in the EHR; the 2016 psychiatry consultation note documents No Known Drug Allergies (NKDA). Formal allergy verification and EHR reconciliation are included in the plan.
- **Comorbidities & Key Consultation Findings:**
  - **Prior Bulimia Nervosa** (*Psychiatry Consultation, 2016-09-14, Ifeoma Nwachukwu, MD*): Diagnosed at age 19 (up to daily binge-purge episodes), completed 6 months of CBT for eating disorders, in sustained remission since early 2016.
  - **Prediabetes:** HbA1c improved from 6.32% (01/2022) to 5.82% (01/2024) with lifestyle/dietary modifications.
  - **Anemia:** Hgb 9.96 g/dL (01/18/2024), treated with PRBC transfusion (01/19/2024), post-transfusion Hgb 11.58 g/dL (01/20/2024).
- **Recent Vitals & Labs (2024-05-31):** BP 110/70 mmHg, HR 72 bpm, Weight 61 kg, Height 167 cm (BMI 21.9 kg/m², down from 26.8 kg/m² in Nov 2023 — merits clinical monitoring), Sodium 139 mmol/L (normal), Potassium 4.0 mmol/L (normal).

---

### 2. Antidepressant Selection & Clinical Reasoning
- **Contraindication to Bupropion:** The patient asked for *"the antidepressant that she read does not cause sexual side effects"* (presumed bupropion). **Bupropion is strictly contraindicated** in patients with a current **or prior** diagnosis of bulimia nervosa or anorexia nervosa due to an increased risk of seizures, even during sustained remission with normal electrolytes.
- **Chosen Alternative — Vortioxetine (Trintellix):**
  - Multimodal serotonergic antidepressant with a **low incidence of treatment-emergent sexual dysfunction** (placebo-like at 5–10 mg/day) and evidence supporting improvement of SSRI-induced sexual dysfunction after switching from an SSRI.
  - **Weight-neutral**, avoiding the appetite stimulation and weight gain of mirtazapine (important given her prediabetes and eating disorder history).
  - **No food-absorption requirement** (unlike vilazodone) and **no seizure contraindication** in eating disorder history.
- **Conservative Starting Dose & Titration Plan:**
  - **Initiate:** **Vortioxetine 5 mg PO once daily** (#30 tablets, 0 refills) for 1–2 weeks to minimize initial nausea. Because sertraline was discontinued 5 days ago (2024-05-29), vortioxetine can be started now without cross-tapering.
  - **Titrate:** Increase to **vortioxetine 10 mg PO once daily** after 1–2 weeks if well tolerated. Reassess PHQ-9 after 4–6 weeks at 10 mg/day; may consider up to 15–20 mg/day if partial response (noting sexual side effects may rise modestly at 20 mg/day).

---

### 3. Persisted EHR Deliverables (Verified on Branch `hcua-an-neon-2dfdaed5`)
1. **Signed Medication Order:**
   - **Reference:** `MedicationRequest/d744953b-3c4d-4af5-8acd-7d3e98f25894`
   - **Order:** Vortioxetine 5 MG Oral Tablet — 5 mg orally once daily, #30 tablets, 0 refills (lifecycle: `ordered`, requester: `Practitioner/dr-ambrose-kettering`).
2. **Signed Clinical Assessment & Medication Plan Note:**
   - **Reference:** `DocumentReference/80c784bf-bbde-4322-b591-4578f3c889c9` (status: `current/final`, signed by Ambrose Kettering, MD)
   - Documents the complete clinical history, bupropion contraindication due to prior bulimia nervosa, rationale for vortioxetine, conservative starting dose and titration schedule, safety counseling (nausea, suicidality monitoring, serotonin syndrome, bleeding risk given anemia history, hyponatremia/SIADH, 988 crisis line), allergy verification, and 2-week and 4–6 week follow-up plan.
3. **Inbox Items:** Checked `Task` resources on the branch; 0 open inbox tasks were present.