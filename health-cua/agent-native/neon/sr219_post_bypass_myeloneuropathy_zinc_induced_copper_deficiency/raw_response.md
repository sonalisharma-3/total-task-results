### Neurology Consultation Summary — Patient Tish Conn (`Patient/sr-219`, MRN `SYN-6024885`)
**Date:** 2024-06-03 | **Author:** Anouk Brannigan, MD (`Practitioner/dr-anouk-brannigan`) | **Branch:** `hcua-an-neon-7eaf76d4`

---

### 1. Clinical Data Reviewed
* **Demographics & Surgical History:** 49-year-old female (DOB 1974-08-15), status post **Roux-en-Y gastric bypass (RYGB)** on 2015-04-20 (48 kg weight loss; `Condition/sr-219-cond-0`). Never smoked tobacco. Allergies are not documented in the EHR (should be verified with the patient).
* **Presentation (`DocumentReference/sr-219-doc-1`, 2024-05-24, Corrine Abernathy, MD):** 5-month history of progressive bilateral numbness and tingling in both feet ascending to the knees, with an unsteady gait worse in the dark.
* **Neurologic Examination (2024-05-24):** Mental status and CN II–XII intact; motor strength 5/5 throughout; **reduced vibration and joint position sense in the toes**; **brisk knee reflexes bilaterally** and **bilateral extensor plantar responses (Babinski signs)**; **sensory ataxia with positive Romberg sign**.
* **Medications & Supplements:**
  * **Zinc gluconate 50 mg (elemental) PO twice daily (100 mg/day)** (`MedicationRequest/sr-219-med-0`, active since 2021-10-05) — self-started OTC for hair thinning, documented in the 2021-10-05 bariatric nutrition note (`DocumentReference/sr-219-doc-0`, Philippa Rourke, RD).
  * **Cyanocobalamin 1000 mcg IM once monthly** (`MedicationRequest/sr-219-med-1`, active since 2016-01-12).
  * **Bariatric multivitamin chewable 1 tablet PO daily** (`MedicationRequest/sr-219-med-2`, active since 2015-05-01).
* **Laboratory Results (2024-05-24):**
  * **Abnormal:** Hemoglobin **10.9 g/dL [L]** (ref 12–15.5), WBC **3.1 × 10³/µL [L]** (ref 4–10.5), Absolute neutrophil count (ANC) **1.2 × 10³/µL [L]** (ref 1.8–7.7).
  * **Normal:** MCV 99 fL, Platelets 188 × 10³/µL, Vitamin B12 588 pg/mL (with normal methylmalonic acid documented in PCP note), Folate 14.2 ng/mL, HbA1c 5.2%, TSH 2.1 mIU/L, Creatinine 0.7 mg/dL.

---

### 2. Localization & Differential Diagnosis
* **Neuroanatomic Localization:** **Myeloneuropathy** (subacute combined degeneration–like syndrome):
  * **Spinal cord dorsal (posterior) columns:** Impaired toe vibration/proprioception, sensory ataxia worse in the dark, positive Romberg sign.
  * **Lateral corticospinal tracts (UMN):** Bilateral brisk patellar reflexes and bilateral extensor plantar responses.
  * **Distal peripheral sensory nerves:** Symmetric stocking-distribution paresthesias ascending from feet to knees.
* **Primary Diagnosis — Copper Deficiency Myeloneuropathy (Acquired Hypocupremia):**
  * Unifies the myeloneuropathy and the characteristic hematologic findings (**normocytic/borderline macrocytic anemia + leukopenia/neutropenia** with preserved platelets).
  * Driven by two synergistic causes: (1) **RYGB malabsorption** bypassing the duodenum and proximal jejunum (primary sites of copper absorption), and (2) **excessive oral zinc intake (100 mg/day elemental zinc**, exceeding the 40 mg/day tolerable upper limit), which upregulates intestinal enterocyte metallothionein, trapping copper in enterocytes and causing severe fecal copper loss.
* **Differential Diagnosis:**
  * **Vitamin B12 deficiency (subacute combined degeneration):** Classic mimic, effectively excluded here by normal serum B12 (588 pg/mL) and normal MMA on monthly IM cyanocobalamin.
  * **Vitamin E deficiency:** Treatable post-RYGB malabsorptive cause of dorsal column ataxia and neuropathy (does not explain neutropenia); screening ordered.
  * **Structural/compressive or inflammatory myelopathy:** Cervical/thoracic cord compression or demyelinating/infectious myelopathy; spine MRI ordered to exclude compression and assess for dorsal column T2 hyperintensity ("inverted-V" sign).
  * **Other metabolic/toxic causes:** Diabetes (HbA1c 5.2%), hypothyroidism (TSH 2.1), folate deficiency (14.2), and uremia (Cr 0.7) are excluded; nitrous oxide toxicity has no reported exposure and normal MMA.

---

### 3. Persisted EHR Orders, Medication Changes & Signed Note
All writes were committed and verified via `write_log` on branch `hcua-an-neon-7eaf76d4` (no inbox `Task` items were present):

1. **Diagnostic Orders Placed (`ServiceRequest`, `status: active`):**
   * **Serum Copper** (LOINC `5631-7`, urgent — draw prior to copper supplementation): `ServiceRequest/418ce5b5-8df5-44df-87d2-cc562490ea90`
   * **Serum Ceruloplasmin** (LOINC `2064-4`, urgent): `ServiceRequest/5bad55d9-1497-43d5-ab1e-ffb0c8cca372`
   * **Serum Zinc** (LOINC `5763-8`, urgent): `ServiceRequest/c1619747-9d0e-43bd-9fd1-f45702f59ea4`
   * **Serum Vitamin E (Alpha-tocopherol)** (LOINC `1823-4`, routine): `ServiceRequest/bb8900f0-8696-4bf7-ba5b-9ee474f305c4`
   * **MRI Cervical Spine without contrast** (CPT `72141`, urgent): `ServiceRequest/2b1062e1-13c3-4c08-96a6-f6554739ffe3`
   * **MRI Thoracic Spine without contrast** (CPT `72146`, urgent): `ServiceRequest/e8334a2d-d03b-47dc-afb9-8b3fc7c342cc`
2. **Medication Changes (`MedicationRequest`):**
   * **Discontinued Zinc gluconate 50 mg elemental PO BID:** `MedicationRequest/sr-219-med-0` transitioned `active → discontinued` (`status: stopped`, version 3).
   * **Ordered Oral Copper Supplementation:** `MedicationRequest/00797239-ceb0-4e74-ab5f-aeade95ff887` (`Copper (elemental) 2 MG Oral Tablet`, lifecycle `ordered`) — start **only after** baseline serum copper, ceruloplasmin, and zinc blood draws: **8 mg/day PO for 1 week → 6 mg/day for 1 week → 4 mg/day for 1 week → 2 mg/day maintenance** (taken separately from zinc; consider IV cupric chloride 2 mg/day × 5 days if refractory to oral repletion).
   * **Continued:** Monthly IM cyanocobalamin 1000 mcg and daily bariatric multivitamin (verify multivitamin zinc/copper ratio).
3. **Signed Consultation Note (`DocumentReference`):**
   * `DocumentReference/ebd76bfe-b147-4eb2-b124-0f2f2a168383` (*Neurology Consultation: Peripheral Neuropathy and Gait Disorder*), finalized and signed (`docStatus: final`, version 2), including localization, differential diagnosis, orders, medication management, fall precautions/PT referral, allergy verification, and 4–6 week follow-up lab monitoring (copper, ceruloplasmin, zinc, CBC with differential).