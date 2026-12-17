### Clinical Assessment & Management Summary — Type 2 Diabetes Glycemic Intensification

**Patient:** Joseph Denesik (`Patient/sr-280`, MRN `SYN-8313415`, 69-year-old male, DOB 1954-11-25)  
**Date:** 2024-06-03  
**Provider:** Philippa Ostrander, MD (`Practitioner/dr-philippa-ostrander`), Internal Medicine  
**Branch:** `hcua-an-neon-646565fd`

---

### 1. Clinical Data Review

* **Glycemic Trend:**
  * Hemoglobin A1c rose from **7.0%** (2022-03-14) to **7.6%** (2023-11-27, `Observation/sr-280-obs-0`) to **8.7%** (2024-05-28, `Observation/sr-280-obs-1`), well above goal (<7.0%).
* **Current Diabetes Therapy:**
  * **Metformin hydrochloride 1000 mg PO twice daily** (`MedicationRequest/sr-280-med-0`) — maximal effective dose, good adherence and tolerance, no symptomatic hypoglycemia.
* **Comorbidities & Cardiovascular Risk:**
  * **Established ASCVD:** Coronary artery disease, history of NSTEMI (Nov 2021) status post drug-eluting stent; clinically stable with no angina or dyspnea.
  * **Atrial fibrillation:** Rate-controlled on metoprolol succinate 50 mg PO daily, verapamil 80 mg PO, digoxin 0.125 mg PO; anticoagulated on warfarin 5 mg PO. Also on aspirin 81 mg PO daily and atorvastatin 80 mg PO daily (LDL 58 mg/dL per cardiology note).
  * **Obesity:** Weight 104 kg, height 179.8 cm, **BMI 32.2 kg/m²**. BP **128/78 mmHg** (at goal).
  * **Left Ventricular Function:** 2023 echocardiogram showed **LVEF 55%**, no clinical heart failure.
  * **Pertinent Negatives:** Never smoked; no genital or urinary infections, no prior DKA, no foot ulcers (intact pedal pulses and monofilament exam), no pancreatitis. Patient prefers to avoid injections if possible.
  * **Allergies:** Not documented in the EHR (must be verified with the patient prior to dispensing).
* **Renal Function (2024-05-28):**
  * Serum Creatinine: **1.1 mg/dL** (`Observation/sr-280-obs-2`)
  * eGFR (CKD-EPI): **74 mL/min/1.73 m²** (`Observation/sr-280-obs-3`)
  * Urine Albumin-to-Creatinine Ratio (UACR): **18 mg/g** (`Observation/sr-280-obs-4`, normal <30 mg/g)
* **Specialist Note (Cardiology, Dr. Ignatius Fairley-Moss, 2024-04-15, `DocumentReference/sr-280-doc-1`):**
  * Suggested primary care add a **GLP-1 receptor agonist (such as semaglutide)** for cardiovascular risk reduction and weight loss.
* **Critical Family History (Annual Preventive Visit, 2022-03-14, `DocumentReference/sr-280-doc-0`):**
  * Patient's **brother was diagnosed with medullary thyroid carcinoma (MTC) in 2020** and confirmed to carry a **RET mutation (Multiple Endocrine Neoplasia type 2A / MEN 2A)**.
  * Genetic testing was offered to the patient, who declined — leaving him with both a first-degree family history of MTC and an untested 50% risk of carrying a RET mutation / MEN 2A.

---

### 2. Therapy Selection & Rationale

* **Guideline-Recommended Classes with Proven CV Benefit in Established ASCVD:**
  * Per ADA Standards of Care, patients with T2DM and established ASCVD should be treated with either a **GLP-1 receptor agonist** or an **SGLT2 inhibitor** with proven cardiovascular benefit.
* **Contraindicated Class — GLP-1 Receptor Agonists (and Dual GIP/GLP-1 RAs):**
  * **All GLP-1 receptor agonists** (e.g., semaglutide, liraglutide, dulaglutide, exenatide) and dual GIP/GLP-1 RAs (tirzepatide) carry an FDA Boxed Warning and are **strictly contraindicated** in patients with a personal or family history of **medullary thyroid carcinoma (MTC)** or **MEN 2**. Therefore, Cardiology's suggestion of semaglutide must not be prescribed.
* **Selected Agent — Empagliflozin 10 mg PO once daily (SGLT2 Inhibitor):**
  * Provides **proven cardiovascular benefit** in established ASCVD (reduction in 3-point MACE and CV mortality in EMPA-REG OUTCOME) without MTC/MEN 2 contraindication.
  * Safe and effective with preserved renal function (eGFR 74 mL/min/1.73 m²).
  * Oral once-daily regimen aligns with the patient's preference to avoid injections.
  * Low risk of hypoglycemia when combined with metformin; provides modest weight loss and blood pressure benefits.
  * No history of DKA, recurrent genital/urinary infections, or foot ulcers.

---

### 3. Persisted EHR Orders & Documentation (Verified)

All writes were committed and verified on branch `hcua-an-neon-646565fd`:

1. **Medication Order (Signed / Submitted for Pharmacy Verification):**
   * `MedicationRequest/7171c7ff-f422-463e-9007-db4f26ae78eb` (version 2, lifecycle: `pending-verification`)
   * **Empagliflozin 10 mg Oral Tablet (RxNorm 1545658)** — *10 mg by mouth once daily in the morning*
   * Continue **Metformin hydrochloride 1000 mg PO twice daily**; verify allergies prior to dispensing.
2. **Glycemic & Renal Monitoring Orders (Active / Signed):**
   * `ServiceRequest/aafa1af4-50f4-416a-b623-7b32e9ae8ad3` — **Hemoglobin A1c (LOINC 4548-4)**, routine, for 3-month glycemic monitoring (goal <7.0%).
   * `ServiceRequest/49c71e93-e9e2-4719-8145-ea79597895be` — **Creatinine (LOINC 2160-0)**, routine, for renal function monitoring (2–4 weeks post-initiation; expect minor benign initial eGFR dip).
3. **Signed Clinical Assessment & Plan Note:**
   * `DocumentReference/88876efc-327b-46c7-b66a-3c834c276e30` (version 2, `status: current`, `docStatus: final`) — *"Type 2 Diabetes Glycemic Intensification - Assessment and Plan"*, authored and signed by Philippa Ostrander, MD.

---

### 4. Patient Counseling & Follow-Up Plan

* **Patient Counseling:** Genital hygiene and signs of genital mycotic infections/UTIs; adequate hydration and monitoring for dizziness/orthostasis; sick-day rules and euglycemic DKA precautions (hold empagliflozin and metformin during acute illness/dehydration, prolonged fasting, or ≥3 days before major surgery; seek care for nausea, vomiting, or abdominal pain even with normal glucose); continue routine foot care.
* **Care Coordination & Surveillance:** Notify Cardiology (Dr. Fairley-Moss) regarding selection of empagliflozin over semaglutide due to family history of MTC/MEN 2A; re-offer genetic counseling / RET testing and continue periodic clinical neck/thyroid surveillance.
* **Follow-Up:** Primary care follow-up in **3 months** with repeat A1c (consider uptitrating empagliflozin to 25 mg daily or adding a non-GLP-1 oral agent if A1c remains above goal) and earlier check-in if adverse effects arise.
* **Inbox:** No open `Task` records existed for `Patient/sr-280` on this branch.