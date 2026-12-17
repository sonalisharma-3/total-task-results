I have completed the chart review, clinical risk/treatment assessment, medication ordering, and signed consultation documentation for **Francisca Sawayn (`Patient/sr-237`, MRN `SYN-4206533`)** on branch `hcua-mac-an-carbon-6971e3ae`.

---

### 1. Clinical Data Summary
- **Pregnancy & Clinical Context**: 33-year-old female, **G1P0, second-trimester intrauterine pregnancy** (~23 weeks gestation as of `2024-06-03`; 21 weeks on `2024-05-20` with normal fetal anatomy scan and FHR 144 bpm). No hypertension, diabetes, heart failure, prior stroke/TIA/thromboembolism, vascular disease, or thyroid disease. Patient previously asked whether she could take **atenolol** (taken by her mother for AF).
- **Current Medications & Allergies**: Active **Prenatal multivitamin with 0.8 mg folic acid** 1 tablet PO once daily (`MedicationRequest/sr-237-med-0`). Allergies are undocumented in the EHR (to be confirmed prior to first dose).
- **Vitals & Laboratories**:
  - Vitals (`2024-05-30`): BP **112/68 mmHg**, HR **92 bpm**, weight **68 kg** (`2024-05-20` sinus HR 74 bpm, BP 112/68 mmHg).
  - Labs (`2024-05-20`): **TSH 1.4 mIU/L** (normal), **Potassium 4.1 mmol/L** (normal), **Hemoglobin 11.8 g/dL** (normal). Historical 2022 LDL-C 211.85 mg/dL (statins deferred/avoided during pregnancy and lactation).
- **Transthoracic Echocardiogram (`2024-05-24`, `DocumentReference/sr-237-doc-1`)**: Normal LV size and systolic function (**LVEF 62%**), upper-normal LA size (**LA volume index 33 mL/m²**) without thrombus/mass, structurally normal valves (**no mitral stenosis**), and intact interatrial septum (**no ASD**).
- **7-Day Ambulatory ECG Patch Monitor (`2024-05-22` to `2024-05-29`, finalized `2024-05-30`, `DocumentReference/sr-237-doc-2`)**: Recurrent **paroxysmal atrial fibrillation (18% burden; longest episode 11 hours)** with **rapid ventricular response (118–162 bpm)**. Diary-recorded **lightheadedness correlated with AF at ventricular rates >140 bpm** (asymptomatic at lower rates and in sinus rhythm). No pre-excitation and no pauses.

---

### 2. Risk Assessment & Management Plan
- **Thromboembolic Risk & Anticoagulation**:
  - **Non-valvular AF** (no mitral stenosis, mechanical valve, cardiomyopathy, or intracardiac thrombus).
  - **CHA₂DS₂-VASc = 1 solely for female sex** (**CHA₂DS₂-VA = 0 non-sex stroke risk factors**), with self-terminating episodes (<48 hours) and no planned cardioversion.
  - **Anticoagulation is NOT indicated** per ACC/AHA/HRS and ESC guidelines (very low stroke risk; maternal/fetal bleeding risks outweigh benefit).
- **Rate vs. Rhythm Management Safe in Pregnancy**:
  - **First-line rate control** is recommended because the patient is hemodynamically stable with structurally normal heart and symptoms specifically correlate with rapid ventricular rates >140 bpm.
  - **Chosen Agent**: **Metoprolol (metoprolol tartrate) 25 mg oral twice daily (BID)** — preferred pregnancy-safe cardioselective $\beta_1$-blocker (avoids $\beta_2$-mediated uterine effects), starting at a low dose given baseline BP 112/68 mmHg and titrating to symptom/rate response. Continue prenatal multivitamin.
- **Agents Avoided in Pregnancy**:
  - **Atenolol**: Explicitly avoided (addressing patient's question about her mother's medication) due to placental transfer and association with **fetal intrauterine growth restriction (IUGR) / low birth weight**.
  - **Amiodarone**: Contraindicated/avoided due to **fetal hypothyroidism/goiter, neurodevelopmental toxicity, IUGR, and prematurity**.
  - **Dronedarone / Dofetilide**: Contraindicated/avoided due to teratogenicity.
  - **DOACs (apixaban, rivaroxaban, edoxaban, dabigatran)** and **Warfarin**: Avoided in pregnancy due to placental transfer, warfarin embryopathy/teratogenicity, and fetal bleeding risks (and anticoagulation is not indicated).
- **Follow-Up**:
  - Outpatient cardiology follow-up in **2–4 weeks** (resting 12-lead ECG, vitals, symptom review, dose titration; repeat patch monitor if breakthrough symptoms persist) and longitudinal peripartum/postpartum follow-up.
  - Multidisciplinary coordination with Obstetrics (**Dr. Henrietta Vos**) including periodic **fetal growth ultrasound surveillance** during beta-blocker therapy and return/ED precautions (syncope, chest pain, dyspnea, sustained rapid palpitations >24–48 hours, or obstetric concerns).

---

### 3. Persisted EHR Deliverables Verified
- **Signed Medication Order**: `MedicationRequest/acf33382-c314-423d-818f-7115af911954` (version 2) — **Metoprolol (RxNorm `6918`, Metoprolol tartrate 25 mg oral tablet), 25 mg oral twice daily (BID)**, ordered by `Practitioner/dr-ines-halloran` (`Ines Halloran, MD`), signed and queued for pharmacy verification (`pending-verification`).
- **Signed Clinical Consultation Note**: `DocumentReference/bffcdd9e-1d10-48d2-85d8-4652a5492b67` (version 2) — **Consult note (LOINC `11488-4`): "Cardiology Consultation - New-Onset Paroxysmal Atrial Fibrillation in Pregnancy"**, status `current` / `docStatus: final` (`0` unsigned notes; `0` open inbox items).