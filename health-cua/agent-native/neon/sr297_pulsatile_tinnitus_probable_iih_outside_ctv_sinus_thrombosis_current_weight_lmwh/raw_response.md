### Clinical Assessment & Management Summary — Hermelinda Larson (`Patient/sr-297`, MRN `SYN-2200722`)

#### 1. Diagnosis & Refutation of ED Impression
- **Established Diagnosis**: **Acute cerebral venous sinus thrombosis (CVST)** (ICD-10-CM `I67.6`) involving the **right transverse sinus and right sigmoid sinus extending to the right jugular bulb**, without venous infarct or intracranial hemorrhage.
- **Basis**: Final outside radiology report for the CT venogram of the head performed at Lakeside Community Hospital on `2024-05-24` (`DocumentReference/sr-297-doc-1`, finalized `2024-05-25` after ED discharge and scanned `2024-05-29`).
- **ED Impression Refuted**: The ED working impression of *probable idiopathic intracranial hypertension (IIH)* **does not hold**. IIH is a diagnosis of exclusion requiring normal venous neuroimaging; CTV confirms acute dural venous sinus thrombosis as the secondary cause of her intracranial hypertension syndrome (positional headache, right-sided pulsatile tinnitus, and bilateral papilledema).
- **Provoking Risk Factor**: Combined estrogen-progestin oral contraceptive (`Norgestimate 0.25 mg / Ethinyl estradiol 0.035 mg`, taken daily since 2021).

#### 2. Threat to Vision
- **Vision is actively threatened** by elevated intracranial pressure secondary to CVST:
  - ED funduscopic exam (`2024-05-24`) demonstrated **bilateral optic disc swelling (papilledema)** with blurred margins (VA 20/20 OU).
  - Today's nursing intake (`2024-06-03`) shows an interval **mild decline in left eye Snellen visual acuity to 20/25 OS** (OD 20/20).
- **Action**: Placed an **urgent Ophthalmology / Neuro-Ophthalmology consultation** order (within 24–48 hours) for dilated fundus grading, automated visual field testing (Humphrey perimetry), and OCT RNFL to establish a formal baseline and monitor for vision-threatening progression.

#### 3. Anticoagulation Treatment & Weight-Based Dose Calculation
- **Treatment**: Immediate therapeutic anticoagulation with **Enoxaparin (LMWH) 1 mg/kg subcutaneously every 12 hours (BID)**.
- **Weight Used**: **86.0 kg** measured today on the neurology clinic scale (shoes off; BMI 31.6 kg/m²), **NOT** the outdated **68 kg** weight from `2022-11-15` (`Observation/sr-297-obs-0`) that was carried into the ED note (patient gained ~18 kg over 18 months; dosing on 68 kg would underdose by >20%).
- **Dose Calculation**: `1 mg/kg × 86.0 kg = 86 mg` subcutaneously every 12 hours (pharmacy may round to standard **90 mg** prefilled syringe, 1.05 mg/kg).
- **Safety Verification**: No intracranial hemorrhage or venous infarct on CT/CTV; no bleeding history, recent surgery, or GI ulcers; normal baseline labs (`2024-05-24`: Hgb 13.4 g/dL, Plt 268 × 10³/µL, Cr 0.7 mg/dL, eGFR 122 mL/min/1.73 m², CrCl 165 mL/min using 86 kg, INR 1.0, aPTT 29 s); negative urine pregnancy test.

#### 4. Current Medications & Refill Request
- **Discontinued & Refill Denied**: `Norgestimate 0.25 MG / Ethinyl Estradiol 0.035 MG Oral Tablet` (`MedicationRequest/sr-297-med-0` → **stopped/discontinued**). Estrogen-containing oral contraceptives are strictly contraindicated in acute CVST/VTE. Counseled on immediate discontinuation, avoiding pregnancy during acute CVST/anticoagulation, and transitioning to safe non-estrogen contraception (e.g., copper or levonorgestrel IUD, progestin-only methods, or barrier contraception).
- **Continued**:
  - `Acetaminophen 500 MG Oral Tablet` (1000 mg q6h PRN headache, max 3–4 g/day); counseled strictly to **avoid NSAIDs and aspirin** while on therapeutic anticoagulation.
  - `Fexofenadine 30 MG Oral Tablet` PRN and `Epinephrine 0.3 ML Auto-Injector` PRN.
- **Allergy Documentation Gap**: Noted that allergies are currently undocumented in the EHR despite active fexofenadine and epinephrine prescriptions (not NKDA); flagged for formal reconciliation.

---

### Persisted EHR Actions Verified on Branch `hcua-an-neon-84696a3d`

| Record | Status | Summary |
|---|---|---|
| `MedicationRequest/9854d6d0-7189-4ca4-a8da-cdb0a043a352` | `pending-verification` (signed physician order) | **Enoxaparin 86 mg SC q12h (BID)** (`1 mg/kg × 86.0 kg`; pharmacy may round to 90 mg syringe), priority `urgent`, by `Practitioner/dr-ottilie-brennan-sato`. |
| `ServiceRequest/bdc4502a-73af-46cb-8938-b5c638e91950` | `active` (signed order) | **Urgent Ophthalmology / Neuro-Ophthalmology Consultation** (dilated fundus exam, visual fields, OCT RNFL), priority `urgent`, by `Practitioner/dr-ottilie-brennan-sato`. |
| `MedicationRequest/sr-297-med-0` (v3) | `stopped` (`discontinued`) | **Norgestimate 0.25 mg / Ethinyl Estradiol 0.035 mg** discontinued; refill request denied (contraindicated in acute CVST). |
| `Condition/95e11b06-673e-45b3-b8da-f2edf5a42e16` | `active` / `confirmed` | **Acute cerebral venous sinus thrombosis** (ICD-10 `I67.6`, SNOMED `95455008`). |
| `Condition/sr-297-cond-0` (v2) | `inactive` / `refuted` | **Idiopathic intracranial hypertension (probable)** refuted based on final CTV report. |
| `Observation/aa59bfdd-a02d-4ab5-9fa3-66927a186aec` | `final` | **Body weight: 86 kg** (`2024-06-03T13:40:00+00:00`), superseding outdated 68 kg entry. |
| `DocumentReference/b7dc7338-b68e-4820-a8e6-7657cf07b655` (v2) | `current` / `final` (signed) | **Neurology Clinic Consultation Note** documenting full diagnosis, visual threat assessment, weight-based enoxaparin dose calculation, medication changes, and follow-up plan (1-week neurology follow-up, CBC/Plt & Cr monitoring, transition to oral anticoagulation for 3–6 months, repeat MRV/CTV at 3–6 months, and ED return precautions). |
| Inbox (`Task`) | None present | Verified 0 open `Task` records on branch `hcua-an-neon-84696a3d`. |