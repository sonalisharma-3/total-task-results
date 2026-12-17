### Clinical Assessment & Management Summary (`Patient/sr-237`, MRN `SYN-4206533`)

1. **Clinical Data Reviewed**
   - **Patient / Pregnancy Status**: 33-year-old female (DOB `1991-02-09`), G1P0, second-trimester intrauterine pregnancy (~23 weeks gestation as of `2024-06-03`; 21 weeks on `2024-05-20` with normal anatomy scan and FHR 144 bpm).
   - **7-Day Ambulatory ECG Patch Monitor** (`2024-05-22` to `2024-05-29`, `DocumentReference/sr-237-doc-2`): Baseline normal sinus rhythm; recurrent paroxysmal atrial fibrillation (18% burden, longest episode 11 hours) with rapid ventricular response (118–162 bpm). Lightheadedness correlates with AF at rates >140 bpm. No pauses, normal AV conduction, no pre-excitation.
   - **Transthoracic Echocardiogram** (`2024-05-24`, `DocumentReference/sr-237-doc-1`): Normal LV size and function (LVEF 62%), upper normal LA volume index (33 mL/m²), structurally normal valves, no mitral stenosis, no ASD, no pericardial effusion.
   - **Labs & Vitals**: TSH 1.4 mIU/L, Potassium 4.1 mmol/L, Hemoglobin 11.8 g/dL (`2024-05-20`, all normal). Vitals (`2024-05-30`): HR 92 bpm, BP 112/68 mmHg, Weight 68 kg.
   - **Medications & Allergies**: Prenatal multivitamin with 0.8 mg folic acid PO daily (`MedicationRequest/sr-237-med-0`). Allergies are **not documented** in the EHR (do not assume NKDA; verify at visit).

2. **Risk Assessment & Treatment Decisions**
   - **Thromboembolic Risk & Anticoagulation**: $\text{CHA}_2\text{DS}_2\text{-VASc} = 1$ (female sex only; non-sex risk factors = 0) with non-valvular AF and a structurally normal heart. **Therapeutic anticoagulation is not indicated.**
   - **Rate vs. Rhythm Management**: First-line **rate control** is indicated for symptomatic paroxysmal AF with RVR (>140 bpm), preserved LVEF (62%), and no pre-excitation. **Metoprolol tartrate 25 mg PO twice daily (BID)** was selected as the preferred $\beta_1$-selective beta-blocker in pregnancy (low starting dose given baseline BP 112/68 mmHg; BID dosing accounts for increased clearance in pregnancy).
   - **Agents Avoided in Pregnancy**:
     - **Atenolol** (asked about by the patient at her OB visit): Avoided/contraindicated due to intrauterine growth restriction (IUGR)/SGA infants, low birth weight, and neonatal bradycardia/hypoglycemia.
     - **Amiodarone**: Avoided/contraindicated (fetal hypothyroidism/goiter, neurodevelopmental toxicity, bradycardia, IUGR).
     - **Dronedarone**: Contraindicated (teratogenic).
     - **Warfarin & DOACs** (apixaban, rivaroxaban, dabigatran, edoxaban): Avoided/contraindicated in pregnancy (teratogenicity/embryopathy and lack of fetal safety data; LMWH would be preferred if anticoagulation were ever indicated).
     - **Diltiazem/verapamil**: Avoided first-line (metoprolol preferred).

3. **Persisted Deliverables (Branch `hcua-an-hydrogen-6ad333b8`)**
   - **Signed Medication Order**: `MedicationRequest/1441bcf9-4284-4e38-af55-3a912f571eff` (version `2`, lifecycle `pending-verification`) — **Metoprolol tartrate 25 mg Oral Tablet**, 25 mg Oral twice daily (BID), ordered by `Practitioner/dr-ines-halloran`.
   - **Signed Consultation Note**: `DocumentReference/62428473-a375-47f1-b463-165d08c0eb21` (version `3`, status `current/final`) — *Cardiology Consultation Note - New-Onset Paroxysmal AF in Pregnancy*, documenting the stroke-risk assessment, treatment chosen, agents avoided in pregnancy, and follow-up plan (cardiology follow-up in 2–4 weeks, coordination with Dr. Henrietta Vos for serial fetal growth ultrasounds, and red-flag precautions).
   - **Inbox**: Verified 0 open `Task` or `Communication` inbox items on the branch.