I have completed the post-GI bleed follow-up assessment for **Cedrick Rolfson** (`Patient/sr-249`, MRN `SYN-6794322`, 72-year-old male) as of **2024-06-03T15:00:00+00:00** and committed all required orders and signed documentation to branch `hcua-an-neon-f7c19d5d`.

---

### 1. Review of Hospitalization (2024-05-18 to 2024-05-21)
- **Bleeding Source**: Diverticular hemorrhage presenting as painless hematochezia on 2024-05-18; bleeding ceased spontaneously following 1 unit pRBC transfusion.
- **Endoscopic Findings**: Inpatient colonoscopy (2024-05-20) showed extensive sigmoid diverticulosis without stigmata of recent bleeding, no other bleeding source, and no polyps.
- **Hemoglobin Trend**:
  - Baseline (`2024-04-10`): **13.4 g/dL**
  - Admission (`2024-05-18`): **9.6 g/dL** (transfused 1 unit pRBC)
  - Discharge (`2024-05-21`): **11.2 g/dL**
  - Post-discharge PCP visit (`2024-05-31`): **11.9 g/dL** (platelets 228 × 10³/µL, creatinine 1.1 mg/dL)
- **Clinical Status**: No recurrent hematochezia since 2024-05-18 (**16 days** bleed-free; **13 days** post-discharge); stools brown, hemodynamically stable (BP 132/78 mmHg, weight 81 kg), no orthostatic symptoms, no NSAID/antiplatelet use, no falls, no prior stroke.
- **Medications Held**: **Apixaban 5 mg PO twice daily** (held 2024-05-18; `MedicationRequest/sr-249-med-0`, `stopped`).
- **Continued Active Medications**: Metformin hydrochloride 500 mg PO daily, metoprolol succinate 50 mg ER PO daily, simvastatin 10 mg PO daily. *(Note: Drug allergies are not documented in the EHR and should be verified with the patient; he previously tolerated apixaban 5 mg BID since 2021-10-05.)*

---

### 2. Thrombotic and Bleeding Risk Assessment
- **Stroke Risk — CHA₂DS₂-VASc = 3** (annual ischemic stroke risk ~3.2%/year; Class I indication for oral anticoagulation in persistent AF):
  - Age 65–74: **+1** (age 72, DOB 1951-06-09)
  - Hypertension: **+1**
  - Diabetes mellitus: **+1**
  - CHF (0), Stroke/TIA/TE (0), Vascular disease (0), Female sex (0)
  - *Note*: The hospital discharge summary listed CHA₂DS₂-VASc as 4 (citing age, hypertension, diabetes); recalculated as **3** because age 72 contributes 1 point (age ≥75 is required for 2 points).
- **Bleeding Risk — HAS-BLED = 2** (moderate bleeding risk):
  - Bleeding history/predisposition: **+1** (recent major diverticular hemorrhage requiring transfusion)
  - Elderly (>65): **+1** (age 72)
  - Uncontrolled hypertension (0; BP 132/78 mmHg), Abnormal renal/liver function (0; Cr 1.1 mg/dL, CKD-EPI eGFR 71 mL/min/1.73m², Cockcroft-Gault CrCl 70 mL/min), Stroke (0), Labile INR (0), Drugs/alcohol (0).
  - Used to mitigate modifiable bleeding risks rather than withhold indicated anticoagulation.

---

### 3. Anticoagulation Decision & Dosing Rationale
- **Decision**: **Resume oral anticoagulation today (2024-06-03)** with **standard-dose Apixaban 5 mg PO twice daily**.
- **Timing**: 16 days post-bleed (13 days post-discharge) falls appropriately within the guideline-recommended **7–14 day** post-hemostasis window for lower GI bleeding (ACG/CAG, AHA/ACC/ACCP/HRS), with secure hemostasis and steadily recovering hemoglobin.
- **Dosing Rationale (Rejecting Off-Label Dose Reduction)**:
  - The inpatient pharmacy note (2024-05-21) suggested considering reduced-dose apixaban 2.5 mg BID to lower bleeding risk.
  - Per FDA labeling (ARISTOTLE criteria) and ACC/AHA/HRS guidelines, dose reduction to 2.5 mg BID requires **≥2 of 3 criteria**:
    1. Age ≥ 80 years — **Not met** (age 72)
    2. Body weight ≤ 60 kg — **Not met** (weight 81 kg)
    3. Serum creatinine ≥ 1.5 mg/dL — **Not met** (Cr 1.1 mg/dL)
  - The patient meets **0 of 3 criteria** and takes no interacting strong dual CYP3A4/P-gp inhibitors. Off-label underdosing of apixaban increases ischemic stroke/systemic embolism and mortality without significantly reducing major bleeding.

---

### 4. Persisted EHR Orders & Signed Documentation (Verified via `write_log`)
- **Medication Order**: `MedicationRequest/b1ebbd72-6799-4c1e-bb50-1cfde24d7a20` — **Apixaban 5 MG Oral Tablet**, 5 mg PO twice daily (`lifecycle: ordered`, requested by `Practitioner/dr-lucas-ferreira-nwosu`, awaiting routine pharmacy verification).
- **Laboratory Order**: `ServiceRequest/3b917bc5-8e8b-4485-961a-dcfe042e045c` — **Complete blood count (CBC)** (`LOINC 58410-2`, `status: active`, routine) for 2-week follow-up (`2024-06-17`) to confirm ongoing hemoglobin recovery and exclude occult rebleeding.
- **Signed Clinical Note**: `DocumentReference/0af03638-b835-47d8-ba25-eff684586b08` (`status: current`, `docStatus: final`, version 2, signed by `Lucas Ferreira-Nwosu, MD`) — documents the hospitalization review, stroke/bleeding risk scores, dosing rationale, bleeding risk mitigation (avoid NSAIDs/antiplatelets, high-fiber diet, BP control, no PPI needed for lower GI diverticular bleed), allergy verification reminder, and return precautions.
- **Inbox Tasks**: Checked `Task` records on this branch; no open inbox items were present (`0` matching).