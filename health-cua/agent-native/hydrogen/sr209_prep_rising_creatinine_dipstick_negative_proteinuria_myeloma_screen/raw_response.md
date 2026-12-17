I have reviewed the chart for **Patient/sr-209** (Lucius Schoen, MRN `SYN-9600478`, 64-year-old male) as consulting nephrologist (**Dr. Eszter Kovacs**, `Practitioner/dr-eszter-kovacs`) on branch `hcua-an-hydrogen-53f2fb32` and completed the workup, orders, and signed consultation note.

---

### 1. Clinical Data Summary
- **Creatinine & Renal Function Trend:**
  - `2023-03-10`: Cr **0.98 mg/dL**
  - `2023-09-12`: Cr **1.05 mg/dL** (UPCR 0.12 g/g, normal phosphate, negative UA protein/glucose)
  - `2024-03-08`: Cr **1.38 mg/dL** (`H`)
  - `2024-05-28`: Cr **1.86 mg/dL** (`H`, +89.8% from baseline), **eGFR (CKD-EPI 2021) 39 mL/min/1.73m²** (`L`), Cockcroft-Gault **CrCl 42 mL/min** (weight 74 kg)
- **Chemistry & Hematology (`2024-05-28`):**
  - **Total Protein:** **9.1 g/dL** (`H`), **Albumin:** **3.8 g/dL** (`N`) → **elevated globulin/protein gap of 5.3 g/dL**
  - **Calcium:** **10.9 mg/dL** (`H`, hypercalcemia)
  - **Phosphate:** **3.6 mg/dL** (`N`)
  - **Hemoglobin:** **10.6 g/dL** (`L`, new anemia)
  - **HIV Ag/Ab:** Negative
- **Urine Studies (`2024-05-28`):**
  - **Urine dipstick:** Negative for protein, glucose, and blood
  - **Urine Protein/Creatinine Ratio (UPCR):** **1.9 g/g** (`H`) vs. **Urine Albumin/Creatinine Ratio (UACR):** **42 mg/g** (`H`) → **marked albumin-to-protein discrepancy** (>97% non-albumin proteinuria), characteristic of overflow monoclonal free light chain (Bence Jones) proteinuria
- **Imaging (`2024-05-30` Lumbar Spine Radiograph):**
  - Mild **L3 compression deformity** (~20% height loss)
  - Several small well-defined **lucent (lytic) lesions in L2 and L4** vertebral bodies
  - Diffuse osteopenia
- **Medications & Notes:**
  - `Emtricitabine 200 mg / Tenofovir disoproxil fumarate 300 mg` (`MedicationRequest/sr-209-med-0`, `stopped` on `2024-05-28` by PCP)
  - `Acetaminophen 500 mg PO PRN` (`MedicationRequest/sr-209-med-1`, `active`) for 3 months of low back pain
  - No NSAIDs, supplements, creatine, or contrast exposure; ongoing HIV risk (condomless anal sex with new partners)

---

### 2. Kidney Function Assessment & Differential Diagnosis
- **Degree of Dysfunction:** Subacute/progressive kidney function decline (Cr 0.98 → 1.86 mg/dL; **eGFR 39 mL/min/1.73m²**, Stage G3b-equivalent) with **1.9 g/g non-albumin proteinuria**.
- **Primary Suspected Etiology — Multiple Myeloma / Myeloma Cast Nephropathy:**
  - Meets all four **CRAB** criteria: **C**alcium 10.9 mg/dL, **R**enal insufficiency (Cr 1.86 mg/dL, eGFR 39), **A**nemia (Hgb 10.6 g/dL), and **B**one lesions (L2/L4 lytic lesions, L3 compression deformity).
  - Supported by the **5.3 g/dL globulin gap** and **UPCR (1.9 g/g) vs. UACR (42 mg/g) discrepancy** with negative dipstick protein, classic for monoclonal free light chain overflow proteinuria and intratubular cast nephropathy, compounded by hypercalcemia-induced renal vasoconstriction.
- **Role of Tenofovir (TDF):**
  - Unlikely to be the primary cause: TDF-induced Fanconi syndrome typically presents with hypophosphatemia and normoglycemic glycosuria, whereas phosphate is normal (3.6 mg/dL) and urine glucose is negative. However, TDF is contraindicated at CrCl < 60 mL/min and must remain permanently discontinued.
- **Other Differential Considerations:** Light-chain deposition disease (LCDD), AL amyloidosis (less likely given low UACR and normal albumin), and post-renal obstruction (to be excluded by renal ultrasound).

---

### 3. Persisted Orders & Medication Management
All orders were placed on branch `hcua-an-hydrogen-53f2fb32`:
- **Diagnostic Labs (`ServiceRequest`):**
  - `ServiceRequest/4d3c583b-8bb4-4002-88aa-b9ccdade6e1e` — **Serum protein electrophoresis (SPEP) with immunofixation (IFE)**
  - `ServiceRequest/60a0a633-65a9-459c-8ccf-469018e82efb` — **Serum free light chains (kappa, lambda, kappa/lambda ratio)**
  - `ServiceRequest/6b013010-ea8c-4804-ac4e-581b9a7499ce` — **Urine protein electrophoresis (UPEP) with immunofixation (IFE)**
  - `ServiceRequest/d81b74fa-acbe-410c-a2c0-f317b1a0dc5c` — **Quantitative immunoglobulins (IgG, IgA, IgM)**
  - `ServiceRequest/56bb1ed3-7e62-473e-8655-99b2e9c2c93a` — **Beta-2 microglobulin, Serum**
  - `ServiceRequest/e0f59603-cd25-4030-b0d6-623675ce87c0` — **Lactate dehydrogenase (LDH), Serum**
  - `ServiceRequest/54e0c05a-3e55-4873-b361-6c413ae9ee4d` — **Comprehensive metabolic panel (CMP)**
  - `ServiceRequest/ac421f95-c785-448a-848d-b15327fbc636` — **Complete blood count (CBC)**
  - `ServiceRequest/1082c5bc-5e20-4312-85e6-a6f0c6ec51af` — **Urinalysis with microscopy**
  - `ServiceRequest/eb83ca50-db8f-47e4-8506-58455f3c869a` — **Parathyroid hormone (PTH, intact), Serum**
  - `ServiceRequest/82c185fa-d105-4237-9bc8-b05517b20c93` — **Uric acid, Serum**
  - `ServiceRequest/65c371ac-cb3c-479c-855f-68239c0323cc` — **HIV-1 RNA Quantitative Viral Load** (pre-CAB-LA baseline)
- **Diagnostic Imaging (`ServiceRequest`):**
  - `ServiceRequest/9e71d29e-d86b-4c98-a653-59fc213fc122` — **US Abdomen** (renal/retroperitoneal evaluation to exclude obstruction)
  - `ServiceRequest/008e759f-dd25-4fa8-b6a0-501206225aa0` — **Whole-body low-dose CT without contrast (Myeloma skeletal survey)**
- **Referrals (`ServiceRequest`):**
  - `ServiceRequest/fbb40c57-7344-4e9b-85a0-e3c6f025c4fd` — **Urgent Hematology / Oncology Referral** (bone marrow biopsy, FISH/cytogenetics, clone-directed therapy)
  - `ServiceRequest/0f30ef2d-ae51-4ebf-ba6d-34fbfa1a25f5` — **Infectious Disease / HIV PrEP Clinic Referral** (CAB-LA transition)
- **Medications (`MedicationRequest`):**
  - **TDF/FTC:** Remains discontinued (contraindicated at CrCl < 60 mL/min).
  - `MedicationRequest/ba3b99b6-805b-48d7-a4da-9c96e7a1d0c4` — **Cabotegravir 600 mg/3 mL IM Suspension (Apretude)** (`status: draft`, `lifecycle: ordered`): 600 mg IM monthly × 2 doses, then every 2 months (non-nephrotoxic, no renal dose adjustment required; verify negative HIV-1 RNA and HIV Ag/Ab prior to first injection).
  - **Analgesia / Nephrotoxin Avoidance:** Continue acetaminophen 500 mg PO PRN (max 2–3 g/day); strictly avoid all NSAIDs and iodinated IV contrast.

---

### 4. Signed Clinical Documentation & Verification
- **Signed Consult Note:** `DocumentReference/2935f9c0-4891-4c0c-bbda-f3ae80418368` (`status: current`, `docStatus: final`, version 2, signed by Eszter Kovacs, MD).
- **Inbox / Tasks:** Checked `Task` records for `Patient/sr-209` and across the branch — no open inbox tasks were present.
- **Audit Verification:** Confirmed via `write_log` (19 persisted write events on `hcua-an-hydrogen-53f2fb32`) and `notes_read`.