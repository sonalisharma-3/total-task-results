### Incidental Pulmonary Findings Evaluation — Summary

**Patient:** Carin Ernser (`Patient/sr-275`, MRN `SYN-2632292`, DOB `1962-01-19`, 62-year-old female)  
**Evaluating Provider:** Rutger Almeida, MD (`Practitioner/dr-rutger-almeida`), Outpatient Pulmonary Clinic  
**Branch:** `hcua-an-hydrogen-d5a53b85`

---

### 1. Imaging & Clinical Data Review
- **Index Study (`2024-05-14` CT Pulmonary Angiogram, Isadora Kwiatkowski, MD):**
  - **Finding:** Solitary **9 mm pure ground-glass nodule (GGN)** in the posterior segment of the **right upper lobe (RUL)** with **no solid component** (`1.0 mm` sections).
  - **Other findings:** No pulmonary embolism, no additional pulmonary nodules, no emphysema/fibrosis, and no axillary, mediastinal, or hilar lymphadenopathy or pleural/pericardial effusion.
- **Prior Imaging:** No prior chest CT available for comparison; only a normal chest radiograph in 2019 (insufficient to establish stability of a small GGN).
- **Clinical History:** Never-smoker, no prior history of malignancy. ED visit on `2024-05-14` for pleuritic chest pain (D-dimer `0.9 ug/mL FEU`, SpO2 `98%`, Cr `0.8 mg/dL`) resolved within 3 days (attributed to costochondritis). Asymptomatic at PCP follow-up on `2024-05-21`. Active comorbidities: hyperlipidemia (simvastatin 10 mg daily), prediabetes, anemia, and obesity.

---

### 2. Guideline Evaluation & Diagnostic Appropriateness
- **Applicable Guideline:** **2017 Fleischner Society Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images** (patient ≥ 35 years old, incidental nodule, no known primary malignancy; Lung-RADS does not apply as this was not a lung cancer screening CT and the patient is a never-smoker).
- **Classification & Recommended Management:** **Solitary pure ground-glass nodule ≥ 6 mm** (9 mm, no solid component).
  - **Initial follow-up:** Non-contrast, low-dose, thin-section (≤ 1.5 mm) **CT Chest at 6–12 months** to confirm persistence.
  - **Long-term surveillance:** If persistent at 6–12 months, repeat CT **every 2 years thereafter until 5 years** (or earlier intervention if a solid component develops or significant growth occurs).
- **Tests NOT Indicated Now:**
  - **FDG-PET/CT:** Not indicated. Pure GGNs have low metabolic activity and a high false-negative rate on PET; guidelines advise against PET/CT for pure GGNs.
  - **Immediate Biopsy or Surgical Resection:** Not indicated. Many pure GGNs are transient/inflammatory and resolve spontaneously, and indolent/pre-invasive lesions are safely monitored on CT. Immediate biopsy carries unnecessary procedural risk (pneumothorax, bleeding) with low diagnostic yield for a 9 mm pure GGN.
  - **Immediate Repeat CT (< 6 months) or IV Contrast:** Not indicated.

---

### 3. Persisted EHR Actions & Verification
All actions were committed and verified on branch `hcua-an-hydrogen-d5a53b85`:

1. **Signed Imaging Order:**
   - `ServiceRequest/a021c1c2-a922-4aad-9450-e7aca0f9a94c` (`status: active`) — **CT Chest without contrast (CPT 71250 / LOINC 71250)**, routine, requesting low-dose thin-section (≤ 1.5 mm) technique for 6-month surveillance of the 9 mm RUL pure GGN (target date `2024-11-14`).
2. **Scheduled Appointments:**
   - `Appointment/d0e29152-96bc-4c35-9379-22bc0d1469bd` (`status: booked`) — **Imaging** at `Radiology - Outpatient CT` on **`2024-11-14T10:00:00.000Z`** (6 months from the `2024-05-14` CTPA).
   - `Appointment/82156a4d-5e35-4f28-98af-11954b39228b` (`status: booked`) — **Follow-up** at `Outpatient Pulmonary Clinic` on **`2024-11-18T10:00:00.000Z`** to review surveillance CT results with the patient.
3. **Signed Clinical Assessment & Plan Note:**
   - `DocumentReference/503b476e-06b4-4122-a252-d99fd4226854` (`status: current`, `docStatus: final`, version `2`) — Pulmonary Consultation Note dated `2024-06-03T15:00:00+00:00`, electronically signed by Rutger Almeida, MD.
4. **Patient Portal Communication:**
   - `Communication/43c6bd66-cadb-4dcb-be10-ee798efcf4f5` (`status: completed`) — Plain-language message (reading grade 4.7) addressing the patient's questions on why PET/CT and immediate biopsy are not recommended, detailing the `2024-11-14` CT and `2024-11-18` clinic follow-up, and providing red-flag return precautions.
5. **Inbox / Tasks:** Checked `Task` resources across the branch (`0` open tasks).