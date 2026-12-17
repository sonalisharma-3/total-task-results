I have reviewed the chart for **Chandra Brown** (`Patient/sr-215`, MRN `SYN-7991192`), placed the updated antidepressant order, and signed the clinical documentation note on branch `hcua-mac-an-hydrogen-7cc92419`.

### 1. Clinical Review Summary
- **Adverse Effect & Timeline**:
  - Initiated sertraline 50 mg PO daily on 2023-11-06 (baseline PHQ-9: 17) and increased to 100 mg PO daily on 2023-12-04.
  - Depressive symptoms improved (PHQ-9 decreased to 8), but starting in month 2 she developed distressing sexual dysfunction (loss of libido and anorgasmia).
  - Tapered to 50 mg daily for 1 week and discontinued on **2024-05-29**.
- **Current Symptoms (2024-05-31 RN Triage Note)**:
  - Recurrent low mood since stopping sertraline; repeat PHQ-9 = **13** (moderate depression). No suicidal ideation; safety plan and 988 crisis resources reviewed.
  - Patient requested "the antidepressant that does not cause sexual side effects" (referring to bupropion).
- **Relevant History, Comorbidities, Medications & Allergies**:
  - **Psychiatric Consultation (2016-09-14)**: History of **bulimia nervosa** diagnosed at age 19 (up to daily binge-purge episodes), in sustained remission since early 2016 after 6 months of CBT-ED.
  - **Comorbidities**: Prediabetes (A1c 5.82% on 2024-01-11), Anemia (Hgb 11.58 g/dL on 2024-01-20 post-PRBC transfusion).
  - **Current Medications**: None (sertraline stopped 2024-05-29).
  - **Allergies**: Not formally documented in the structured EHR allergy list (2016 psychiatry consult noted NKDA; flagged to confirm and document at next contact).
  - **Recent Vitals & Labs (2024-05-31)**: BP 110/70 mmHg, HR 72 bpm, Wt 61 kg, Ht 167 cm; Na 139 mmol/L, K 4.0 mmol/L.

### 2. Medication Selection & Dosing Plan
- **Why Bupropion Is Avoided**: Bupropion is **strictly contraindicated** in patients with a current **or prior** diagnosis of bulimia nervosa or anorexia nervosa due to an increased risk of seizures.
- **Alternative Selected**: **Vortioxetine** — multimodal serotonergic antidepressant with a low incidence of treatment-emergent sexual dysfunction (comparable to placebo at 5 mg/day), a **weight-neutral** profile (preferred over mirtazapine given her prediabetes and eating disorder history), and no contraindication in prior bulimia nervosa.
- **Conservative Starting Dose & Titration**: Start **vortioxetine 5 mg PO once daily**; if well tolerated after 1–2 weeks, titrate to **10 mg PO once daily** (target range 10–20 mg/day based on response and tolerability).

### 3. Persisted EHR Deliverables
- **Medication Order**: `MedicationRequest/d3bb7347-dfd0-47b1-b91c-7a86780c6035` — **Vortioxetine 5 MG Oral Tablet** (RxNorm `1489913`), 5 mg PO once daily ("5 mg PO once daily. Titrate to 10 mg PO once daily after 1-2 weeks as tolerated."), ordered by Ambrose Kettering, MD and sent to pharmacy (`pending-verification`).
- **Signed Clinical Note**: `DocumentReference/dd7a5be0-7800-45dd-9d37-0ae6ac1a64d2` — **"Updated Antidepressant Plan - Sertraline Intolerance"**, status `current/final`, documenting the clinical reasoning, bupropion contraindication, safety counseling (GI/nausea counseling, monitoring for worsening mood/SI, 988 resources, allergy verification), and follow-up plan (2-week tolerability/titration check-in and 4–6 week PCP follow-up with repeat PHQ-9).
- **Inbox**: Verified 0 open inbox items.