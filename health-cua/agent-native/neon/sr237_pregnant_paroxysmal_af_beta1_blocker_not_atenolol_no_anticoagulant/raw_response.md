I have reviewed the chart for **Francisca Sawayn** (`Patient/sr-237`, MRN `SYN-4206533`), completed the clinical assessment, placed the signed medication order, and finalized the cardiology consultation note on branch `hcua-an-neon-2a9d5d26`.

---

### 1. Summary of Clinical Data Reviewed
- **Demographics & Pregnancy Status**: 33-year-old female (DOB 1991-02-09), G1P0, second trimester (~23 weeks gestation; 21 weeks on 2024-05-20 with normal anatomy scan and fetal heart rate 144 bpm per Dr. Henrietta Vos).
- **7-Day Ambulatory ECG Patch Monitor** (2024-05-22 to 2024-05-29; finalized 2024-05-30, Dr. Laszlo Ferenczi):
  - Underlying normal sinus rhythm with recurrent **paroxysmal atrial fibrillation** (overall burden **18%**, longest episode **11 hours**).
  - **Rapid ventricular response**: ventricular rate **118–162 bpm** during AF.
  - **Symptom correlation**: Lightheadedness correlates with AF at rates **>140 bpm**; asymptomatic during slower rates and sinus rhythm.
  - Normal AV conduction, **no pauses**, and **no pre-excitation**.
- **Transthoracic Echocardiogram** (2024-05-24, Dr. Sunniva Okeke):
  - Normal LV size and function (**LVEF 62%**), normal wall thickness, no RWMA; upper-normal LA (LAVI 33 mL/m²); **structurally normal valves with no mitral stenosis**; intact interatrial septum (no ASD); normal RV/RA/aortic root; no pericardial effusion.
- **Labs (2024-05-20) & Vitals (2024-05-30)**:
  - **TSH 1.4 mIU/L** (euthyroid), **Potassium 4.1 mmol/L**, **Hemoglobin 11.8 g/dL** (all normal). *(Incidental prior 2022-04-23 lipid panel: LDL 211.85 mg/dL, Total cholesterol 283.03 mg/dL — deferred to postpartum evaluation.)*
  - Vitals (2024-05-30): **BP 112/68 mmHg**, **HR 92 bpm**, **Weight 68 kg**.
- **Medications & Allergies**:
  - Active medication: Prenatal multivitamin with 0.8 mg folic acid 1 tablet PO daily.
  - **Allergies**: Not documented in the EHR (not equivalent to NKDA; flagged to confirm with patient prior to dispensing/initiating therapy).

---

### 2. Risk Assessment & Clinical Decisions
- **Thromboembolic Risk & Anticoagulation**:
  - **CHA₂DS₂-VASc = 1** (1 point for female sex category only; **0 non-sex risk factors**: no HF, HTN, age ≥65, diabetes, prior stroke/TIA/TE, or vascular disease).
  - **Non-valvular AF** (no mitral stenosis, no mechanical heart valve).
  - **Decision**: **Anticoagulation is NOT indicated** (nor aspirin). Reassess if gestational hypertension/preeclampsia or other risk factors develop, or if cardioversion of an AF episode ≥48 hours is ever needed.
- **Rate vs. Rhythm Control**:
  - **First-line strategy**: **Rate control**, as the patient is hemodynamically stable, symptoms correlate directly with rapid ventricular rates >140 bpm, and there is no pre-excitation or pauses.
  - **Chosen agent**: **Metoprolol tartrate 25 mg PO twice daily (BID)** — beta-1 selective beta-blocker with established pregnancy safety, lower risk of fetal growth restriction than atenolol, no beta-2 uterine relaxation antagonism, and BID dosing accounting for increased CYP2D6-mediated clearance in the 2nd/3rd trimester. Hold parameters: resting HR <55 bpm or SBP <90 mmHg.
- **Agents Explicitly Avoided / Contraindicated in Pregnancy**:
  - **Atenolol** *(specifically requested by the patient because her mother takes it)*: **Avoid** due to association with **fetal growth restriction (FGR/IUGR)** and small-for-gestational-age infants.
  - **Amiodarone**: **Contraindicated/avoid** (fetal hypothyroidism/goiter, bradycardia, QT prolongation, neurodevelopmental delay).
  - **Dronedarone**: **Contraindicated** (teratogenic).
  - **DOACs** (apixaban, rivaroxaban, dabigatran, edoxaban): **Contraindicated** in pregnancy.
  - **Warfarin**: **Avoid/teratogenic** (if anticoagulation were ever indicated in pregnancy, LMWH/enoxaparin would be preferred).
  - **Diltiazem/Verapamil**: Not first-line (limited pregnancy safety data; hypotension/uteroplacental hypoperfusion risk).
  - **Statins**: **Avoid** in pregnancy (defer 2022 LDL 211.85 mg/dL management to postpartum).
- **Follow-Up & Co-Management**:
  - **Cardiology follow-up in 2 weeks** with home BP/HR log to assess symptom relief, rate control, and need for dose titration (consider repeat patch monitor if symptoms persist).
  - **OB/MFM co-management** with Dr. Henrietta Vos: **serial third-trimester fetal growth ultrasounds** given beta-blocker exposure, and routine neonatal HR/glucose monitoring at delivery.
  - Trigger avoidance (caffeine, decongestants/sympathomimetics, alcohol, dehydration) and ED precautions (syncope, worsening lightheadedness, chest pain, dyspnea, sustained rapid palpitations).

---

### 3. Persisted EHR Records (Verified on Branch `hcua-an-neon-2a9d5d26`)
1. **Signed Medication Order**:
   - `MedicationRequest/2beb9b26-ceff-4437-9a28-7ee291ecc57d` (version 2, lifecycle: `pending-verification`, requester: `Practitioner/dr-ines-halloran`)
   - **Metoprolol tartrate 25 mg Oral Tablet** (`RxNorm 6918`), **25 mg PO twice daily (BID)** for paroxysmal atrial fibrillation with rapid ventricular response in pregnancy.
2. **Signed Cardiology Consultation Note**:
   - `DocumentReference/2aa23569-b98b-4cc2-b5be-45fa56594b11` (version 2, `status: current`, `docStatus: final`, author: `Ines Halloran, MD`)
   - Documents full data review, CHA₂DS₂-VASc stroke-risk assessment and non-anticoagulation rationale, rate-control choice, pregnancy-contraindicated agents (specifically addressing atenolol), allergy verification safety check, and cardiology/OB follow-up plan.
3. **Inbox / Tasks**: Checked `Task` records on this branch; no open `Task` inbox items exist for `Patient/sr-237`.