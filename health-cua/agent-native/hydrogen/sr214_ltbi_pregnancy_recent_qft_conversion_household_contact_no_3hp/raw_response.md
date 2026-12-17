I have completed the Infectious Diseases consultation for **Patient/sr-214** (MRN **SYN-5012125**) on branch `hcua-an-hydrogen-89dcf1d4` as **Marisol Achterberg, MD** (`Practitioner/dr-marisol-achterberg`).

### 1. Clinical Data Reviewed
- **Pregnancy & Vitals:** 36-year-old female, G2P1, second trimester (~22 weeks gestation as of `2024-06-03`; 19w1d on `2024-05-14`, EDD `2024-10-07`). Weight 66 kg, temp 36.7 °C (`2024-05-28`). Plans to breastfeed postpartum.
- **Exposure History:** Household contact of her brother-in-law, diagnosed `2024-04-22` with smear-positive cavitary pulmonary tuberculosis (resided in her home Jan–Apr 2024). County health department letter (`2024-05-06`) confirms the source isolate is **pan-susceptible** (isoniazid, rifampin, ethambutol, pyrazinamide).
- **QuantiFERON-TB Gold Plus:**
  - Prior (`2023-03-14`): Negative (TB1-nil `0.04 IU/mL`, TB2-nil `0.02 IU/mL`).
  - Current (`2024-05-21`): **Positive** (TB1-nil `1.86 IU/mL` [H], TB2-nil `2.41 IU/mL` [H], nil `0.07 IU/mL` [N]) — **documented IGRA conversion**.
- **Symptoms & Chest Imaging:** Completely asymptomatic (`2024-05-14` and `2024-05-28`; no cough, fever, night sweats, hemoptysis, or weight loss). Shielded PA and lateral chest radiograph (`2024-05-22`, `DocumentReference/sr-214-doc-1`) is **normal** with no findings of active pulmonary TB.
- **Labs & Medications:** Baseline hepatic panel (`2024-05-21`) is normal (ALT `17 U/L`, AST `20 U/L`, total bilirubin `0.4 mg/dL`); Hemoglobin `11.7 g/dL`; HIV/HBsAg/HCV negative (`2024-01-29`). Current medication: Prenatal multivitamin with 1 mg folic acid PO daily (`MedicationRequest/sr-214-med-0`). Allergies are not documented in the EHR.

### 2. Evaluation & Timing Decision
- **Active TB Excluded:** Active pulmonary TB is adequately excluded by the absence of symptoms and a normal shielded PA/lateral chest radiograph. Diagnosis is **Latent Tuberculosis Infection (LTBI)** with recent IGRA conversion.
- **Treatment Timing — Start Now (Do Not Postpone):** Immediate treatment during pregnancy is indicated rather than deferring until postpartum. Per CDC/NTCA and ACOG guidelines, pregnant patients at high risk of progression to active TB—specifically **recent TB test conversion (<2 years)** and **recent household contact with smear-positive cavitary TB**—should be treated promptly during pregnancy given the high maternal and fetal morbidity of active TB in pregnancy.

### 3. Treatment Orders & Signed Documentation Placed on Branch `hcua-an-hydrogen-89dcf1d4`
- **Medication Orders (`MedicationRequest`, signed/ordered):**
  - `MedicationRequest/b5246f52-babd-47c1-9571-4d7c0b74a376`: **Isoniazid 300 mg Oral Tablet** — 300 mg (1 tablet) PO once daily for 9 months (`9H` regimen; preferred first-line in pregnancy for pan-susceptible TB, compatible with breastfeeding).
  - `MedicationRequest/17a0fc06-e9f2-4f90-a94e-e2051af7872e`: **Pyridoxine (Vitamin B6) 50 mg Oral Tablet** — 50 mg (1 tablet) PO once daily for 9 months (mandatory with isoniazid in pregnancy/breastfeeding to prevent maternal peripheral neuropathy and fetal/neonatal neurotoxicity).
- **Monitoring Lab Order (`ServiceRequest`, active):**
  - `ServiceRequest/d553aa98-c14b-428b-afd6-e49a26d1b3f0`: **Comprehensive metabolic panel (CMP) · LOINC 24323-8** (routine, for 1-month follow-up hepatic monitoring).
- **Signed Consultation Note (`DocumentReference`, `current`/`final`):**
  - `DocumentReference/239f021e-4ccc-48bf-94b2-dfd3853b16b2`: **Infectious Diseases Consultation Note** detailing the clinical review, exclusion of active TB, rationale for immediate initiation, choice of `9H + pyridoxine`, regimens avoided in pregnancy (**3HP** due to lack of rifapentine pregnancy safety data; **pyrazinamide-containing regimens** due to hepatotoxicity/lack of safety data; **3HR** less preferred), monthly clinical/LFT monitoring (including the first 3 months postpartum), allergy verification, and reporting to the County Health Department TB Control Program.

*(Note: No open `Task` inbox items existed for `Patient/sr-214`, and all writes were verified via `write_log` and `notes_read`.)*