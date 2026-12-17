### Endocrinology e-Consult Summary — Patient/sr-294 (MRN: SYN-1480861, Winfred Bechtelar)

#### 1. Clinical Data & Trends Reviewed
- **Glycemia & Weight Trajectory:**
  - **2021:** Hemoglobin A1c `5.6%` (normal baseline).
  - **2023-05-19 / 2023-05-22:** New-onset diabetes diagnosed at age 72 (A1c `8.6%`, fasting glucose `176 mg/dL`, weight `84 kg`, BMI `27.9 kg/m²`; never smoked, no family history of diabetes). Started metformin ER 1000 mg daily.
  - **2023-11-27:** A1c `9.1%`, fasting glucose `182 mg/dL`, weight `85 kg`, hemoglobin `14.4 g/dL`.
  - **2024-05-24 / 2024-05-29:** A1c `6.0%` (`-3.1%` over 6 months), fasting glucose `114 mg/dL` (`-68 mg/dL`), weight `77 kg` (BMI `22.8 kg/m²`; `-8 kg` / `-9.4%` over 6 months), hemoglobin `13.9 g/dL`, **alkaline phosphatase `141 U/L` (High)**, total bilirubin `1.0 mg/dL`, ALT `31 U/L`, creatinine `0.9 mg/dL`, eGFR `84 mL/min/1.73m²`.
- **Nursing, Telephone & Clinic Encounters:**
  - **2024-04-18 Telephone Encounter (`DocumentReference/sr-294-doc-1`):** 4 weeks of dull mid-back pain boring through from the upper abdomen, **worse lying flat at night and eased by sitting forward**.
  - **2024-05-29 Nursing Intake (`DocumentReference/sr-294-doc-2`):** **Unintentional 8 kg weight loss** without dieting or increased exercise, poor appetite since February 2024, early satiety ("feels full after a few bites"), and ~2 months of **pale, greasy, foul-smelling floating stools (steatorrhea)**.
  - **2024-05-29 Primary Care Visit (`DocumentReference/sr-294-doc-3`):** Mild epigastric tenderness on exam, non-icteric sclerae, no jaundice.
- **Medications & Allergies:**
  - Active medications: Metformin 500 mg ER (1000 mg/day per `MedicationRequest/sr-294-med-1` and nursing intake vs. 500 mg/day in 2024-05-29 PCP note—requires reconciliation), metoprolol succinate ER 100 mg daily, amlodipine 2.5 mg daily, clopidogrel 75 mg daily, simvastatin 20 mg daily, nitroglycerin 0.4 mg mucosal spray PRN, acetaminophen 500 mg (up to 1000 mg TID PRN).
  - **Allergies:** Not documented in the EHR (do not assume NKDA; verify prior to IV contrast).

#### 2. Clinical Assessment & Medication Decision
- **Interpretation of A1c and Weight Trends:** The marked A1c drop (`9.1% → 6.0%`) and `8 kg` unintentional weight loss are **not** a benign therapeutic response to metformin. New-onset diabetes after age 70 without family history, followed by anorexia, early satiety, unintentional weight loss, steatorrhea (exocrine pancreatic insufficiency), boring epigastric-to-mid-back pain worse supine and relieved by leaning forward, mild epigastric tenderness, and isolated alkaline phosphatase elevation (`141 U/L`) are **highly concerning for pancreatic malignancy (pancreatic adenocarcinoma)** causing pancreatogenic (type 3c) diabetes, malabsorption, and cachexia.
- **GLP-1 Receptor Agonist Decision:** **Do NOT initiate a GLP-1 receptor agonist.** Glycemia is already near-target (`A1c 6.0%`) due to reduced oral intake and malabsorption; a GLP-1 RA would exacerbate anorexia, early satiety, and weight loss, and is inappropriate/contraindicated given suspected pancreatic pathology. Hold diabetes therapy intensification, reconcile the metformin dose, monitor for hypoglycemia, and follow institutional contrast/metformin precautions around CT imaging.

#### 3. Signed Orders Placed (Branch `hcua-an-hydrogen-584571a0`)
No duplicate or safety-check order alerts were triggered (allergies undocumented; eGFR `84 mL/min/1.73m²`):
1. **CT Abdomen and Pelvis (LOINC `44115-4`, Urgent):** `ServiceRequest/c8f7040c-64ad-4c37-9d70-f70a0b0e2f2d` (contrast-enhanced/pancreas-protocol CT to evaluate for pancreatic mass, ductal obstruction, and staging).
2. **Comprehensive Metabolic Panel (LOINC `24323-8`, Urgent):** `ServiceRequest/90357a47-0812-4b70-98c6-77c3cdff5df9` (Alk Phos, bilirubin, AST/ALT, albumin, electrolytes, and renal function prior to IV contrast).
3. **Complete Blood Count (LOINC `58410-2`, Urgent):** `ServiceRequest/7c749e6e-a766-42a3-b9cd-edc6c2b89339`.
4. **CA 19-9 (LOINC `24108-3`, Urgent):** `ServiceRequest/29f9ec99-091d-4df7-a213-244a9d3899aa`.
5. **Lipase, Serum (LOINC `3040-3`, Urgent):** `ServiceRequest/4a31f328-2681-4c5c-8a40-5f728039e909`.
6. **Urgent Gastroenterology / Hepatobiliary Consultation:** `ServiceRequest/7a829b05-17a0-442a-934b-139b0968ab0c` (for expedited imaging review, EUS/biopsy if a mass is identified, and consideration of pancreatic enzyme replacement therapy for steatorrhea).

#### 4. Signed Clinical Documentation
- **Endocrinology e-Consult Note:** `DocumentReference/241f7c8e-a7fb-4e24-a0ce-192b609b3803` (created and signed to `status: current`, `docStatus: final`, version `2`), verified via `notes_read` and `write_log`.