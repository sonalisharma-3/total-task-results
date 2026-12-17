### Erectile Dysfunction Evaluation and Management — Patient Grant Mayert (`Patient/sr-262`, MRN `SYN-1389771`)

#### 1. Clinical Data Reviewed
- **Demographics & History**: 40-year-old male (DOB 1983-11-08) with HIV on antiretroviral therapy (ART), essential hypertension, obesity (BMI 30.06 kg/m² on 2024-02-13), and dyslipidemia, presenting for follow-up of an 8-month history of gradually progressive erectile dysfunction (decreased frequency of morning erections, preserved libido, stable relationship, no ejaculatory complaints). Previously requested "the 100 mg pill a friend uses" (sildenafil 100 mg).
- **Hormone & Metabolic Labs (2024-05-21, 08:00 AM)**:
  - **Testosterone, total (morning)**: `486 ng/dL` (Ref: 264–916 ng/dL) — **Normal**
  - **LH**: `4.2 mIU/mL` (Ref: 1.7–8.6 mIU/mL) — **Normal**
  - **Prolactin**: `9.0 ng/mL` (Ref: 4.0–15.2 ng/mL) — **Normal**
  - **TSH**: `1.7 mIU/L` (Ref: 0.4–4.5 mIU/L) — **Normal**
  - **Hemoglobin A1c**: `5.4%` (Ref: ≤5.6%) — **Normal**
- **Additional Labs**:
  - 2024-03-12: Creatinine `1.0 mg/dL` (normal renal function), CD4+ T cells `712 cells/uL`, HIV-1 RNA undetectable.
  - 2024-02-13: Total cholesterol `217.57 mg/dL`, LDL-C `165.59 mg/dL` (elevated), HDL-C `27.87 mg/dL` (low), Triglycerides `120.56 mg/dL`.
- **Cardiovascular Status & Physical Exam (2024-05-28)**:
  - BP `126/80 mmHg`, HR `68 bpm` (well controlled on lisinopril 10 mg daily).
  - Never smoked tobacco. Robust functional capacity (cycles 3x/week, climbs 2 flights of stairs without chest pain, dyspnea, or syncope) — **low cardiovascular risk** per Princeton Consensus criteria; safe for sexual activity and PDE5 inhibitor therapy without cardiac stress testing.
  - Normal genital exam (no Peyronie's plaques, lesions, or testicular masses/atrophy).
- **Full Active Medication List**:
  1. **Darunavir 800 mg PO once daily with food** (HIV; resistance-guided regimen since March 2019 — per ID clinic, no alternative suitable due to prior resistance; must remain unchanged)
  2. **Ritonavir 100 mg PO once daily with food** (pharmacokinetic booster; **strong CYP3A4 inhibitor**)
  3. **Emtricitabine 200 mg / Tenofovir alafenamide 25 mg PO once daily** (HIV)
  4. **Lisinopril 10 mg PO once daily** (essential hypertension)
  - Explicitly denies organic nitrates, recreational nitrites ("poppers"), alpha-blockers, and supplements.
- **Allergies**: Not documented in the EHR (not equivalent to NKDA; confirm allergy history with the patient prior to dispensing).

---

#### 2. Assessment
- **Hormone Evaluation — No Further Endocrine Workup Indicated**: Morning total testosterone (486 ng/dL), LH (4.2 mIU/mL), prolactin (9.0 ng/mL), TSH (1.7 mIU/L), and HbA1c (5.4%) are all normal. Hypogonadism, hyperprolactinemia, thyroid dysfunction, and diabetes mellitus are excluded. No repeat testosterone, free testosterone/SHBG, pituitary imaging, or endocrinology referral is needed.
- **Etiology**: Predominantly vasculogenic/organic ED in the setting of hypertension, obesity, dyslipidemia, and HIV/protease inhibitor therapy.
- **Contraindications & Critical Drug-Drug Interactions**:
  - **No absolute contraindications** to PDE5 inhibitors (no nitrates/poppers, no guanylate cyclase stimulators, no alpha-blockers, low CV risk, normal renal function).
  - **CRITICAL INTERACTION — Ritonavir (Strong CYP3A4 Inhibitor)**: PDE5 inhibitors are primarily metabolized by CYP3A4. Co-administration with ritonavir increases sildenafil systemic exposure (AUC) ~11-fold and Cmax ~3.9-fold with prolonged elimination.
  - **Patient's requested 100 mg sildenafil dose is UNSAFE**: Taking 100 mg with ritonavir carries high risk of severe hypotension, syncope, visual disturbances, severe headache/flushing, and priapism. Because darunavir/ritonavir cannot be changed due to prior HIV resistance, ED pharmacotherapy must be dose-reduced and interval-extended.
  - **Lisinopril 10 mg daily**: Not a contraindication, but monitor for additive mild blood pressure lowering / orthostatic lightheadedness.

---

#### 3. Treatment Plan & Persisted EHR Deliverables (Branch `hcua-an-neon-1b52b688`)
1. **Medication Order Placed**: `MedicationRequest/efd3a5e5-43d6-4ba3-abb7-4ff573d49bb5` (lifecycle: `ordered`, signed by `Practitioner/dr-quentin-arbuthnot`)
   - **Medication**: **Sildenafil 25 MG Oral Tablet**
   - **Dose & Frequency**: **Take 25 mg (1 tablet) by mouth as needed 30–60 minutes prior to sexual activity; maximum 1 dose (25 mg) in any 48-hour period** (Dispense #10 tablets, 2 refills).
   - **Dosing Rationale**: Per FDA labeling, DHHS HIV Guidelines, and AUA guidelines, sildenafil with ritonavir (strong CYP3A4 inhibitor) must be started and capped at **25 mg not to exceed once every 48 hours**. Sildenafil is preferred initially due to its shorter half-life relative to tadalafil (safer if hypotension or adverse effects occur) and alignment with the patient's preference for PRN oral therapy. *(For future reference: tadalafil PRN max 10 mg q72h; vardenafil max 2.5 mg q72h; avanafil is contraindicated with strong CYP3A4 inhibitors.)*
2. **Signed Clinical Assessment & Plan Note**: `DocumentReference/5398d146-ab63-4a2d-9b33-bdb1d8ecfec1` (`status: current`, `docStatus: final`, version 2, signed by Quentin Arbuthnot, MD)
   - Summarizes the full clinical evaluation, hormone assessment, ritonavir–PDE5 inhibitor interaction and dosing rationale, cardiovascular risk factor optimization (weight management, diet, lipid/ASCVD reassessment with ritonavir-compatible statin selection if needed), allergy verification, and comprehensive patient counseling:
     - Strict adherence to **25 mg max once every 48 hours** (never take 100 mg or double doses; never skip ritonavir).
     - **Absolute avoidance of organic nitrates and recreational nitrites ("poppers")**; inform emergency clinicians of both sildenafil and ritonavir use if presenting with chest pain.
     - Seek immediate emergency care for erection >4 hours (priapism), sudden vision or hearing loss, chest pain, or severe dizziness/syncope.
     - Follow-up in 4–6 weeks to assess efficacy, tolerability, and blood pressure.
3. **Inbox / Tasks**: Verified via `record_query` (`Task`) that no open inbox tasks exist on this branch. All writes were verified via `write_log` and `meds_reconcile`.