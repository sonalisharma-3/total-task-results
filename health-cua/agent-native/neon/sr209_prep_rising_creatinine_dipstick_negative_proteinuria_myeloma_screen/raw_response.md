### Clinical Assessment & Management Summary — Lucius Schoen (`Patient/sr-209`, MRN `SYN-9600478`)

**Consultant:** Eszter Kovacs, MD (Nephrology, `Practitioner/dr-eszter-kovacs`)  
**Date:** 2024-06-03T15:00:00+00:00  
**Branch:** `hcua-an-neon-6cc0cbc5`

---

### 1. Clinical Data Synthesis
- **Renal Function Trend:** Progressive subacute-on-chronic kidney function decline (nearly 2× baseline over 14 months, accelerated over the past 2.5 months; KDIGO G3b range):
  - `2023-03-10`: Cr **0.98 mg/dL** (baseline)
  - `2023-09-12`: Cr **1.05 mg/dL** (UPCR 0.12 g/g, UA negative for protein/glucose, normal phosphate)
  - `2024-03-08`: Cr **1.38 mg/dL**
  - `2024-05-28`: Cr **1.86 mg/dL** (reported eGFR **39 mL/min/1.73m²**; CKD-EPI 2021 race-free **40 mL/min/1.73m²**; Cockcroft-Gault CrCl **42 mL/min** at 74 kg)
- **Chemistry & Hematology (`2024-05-28`):**
  - **Calcium:** **10.9 mg/dL** (H); Albumin **3.8 g/dL** → **Corrected Ca 11.1 mg/dL** (hypercalcemia)
  - **Total Protein:** **9.1 g/dL** (H) with Albumin **3.8 g/dL** (N) → **Elevated globulin / protein gap = 5.3 g/dL**
  - **Phosphate:** **3.6 mg/dL** (normal — argues against classic TDF Fanconi syndrome)
  - **Hemoglobin:** **10.6 g/dL** (L, new anemia since 2023)
- **Urine Studies (`2024-05-28`):**
  - **Urine dipstick:** Protein **negative**, glucose **negative**, blood **negative**
  - **UPCR:** **1.9 g/g** (markedly elevated) vs. **UACR:** **42 mg/g** (~98% non-albumin proteinuria) — classic **dipstick-negative overflow (Bence Jones / monoclonal free light chain) proteinuria**
- **Imaging (`2024-05-30` Lumbar Spine X-ray):**
  - Mild **L3 compression deformity** (~20% height loss)
  - Several small well-defined **lucent (lytic) lesions in L2 and L4 vertebral bodies**
  - Diffuse osteopenia; 3 months of atraumatic low back pain and fatigue
- **Medications & Risk Profile:**
  - `Emtricitabine 200 mg / Tenofovir disoproxil fumarate 300 mg` (TDF/FTC) started 2019-03-04, stopped by PCP on 2024-05-28.
  - `Acetaminophen 500 mg` (1000 mg up to TID PRN, active). Denies NSAIDs, supplements, creatine, or contrast exposure.
  - **HIV status:** HIV Ag/Ab negative (`2024-05-28`); ongoing high risk for HIV acquisition (condomless anal sex with new partners).
  - **Allergies:** Not documented in chart (verify with patient; not equivalent to NKDA).

---

### 2. Assessment & Differential Diagnosis
1. **Suspected Active Multiple Myeloma with Myeloma Cast Nephropathy (Leading Diagnosis):**
   - Meets **all four CRAB criteria**: **C**alcium elevation (10.9 mg/dL, corrected 11.1 mg/dL), **R**enal insufficiency (Cr 1.86, eGFR 39–40), **A**nemia (Hgb 10.6 g/dL), and **B**one disease (L2/L4 lytic lesions, L3 compression fracture, diffuse osteopenia).
   - Strongly supported by the **5.3 g/dL protein gap** and **dipstick-negative, non-albumin proteinuria** (UPCR 1.9 g/g vs. UACR 42 mg/g), classic for monoclonal free light chain overflow and myeloma cast nephropathy.
2. **Tenofovir Disoproxil Fumarate (TDF) Nephrotoxicity (Possible Contributing Factor, Not Primary Cause):**
   - Isolated TDF nephrotoxicity does **not** explain hypercalcemia, the 5.3 g/dL globulin gap, new anemia, or lytic vertebral lesions; normal serum phosphate (3.6 mg/dL) and negative urine glucose argue against classic TDF-induced Fanconi syndrome.
   - Regardless, TDF is contraindicated at CrCl <60 mL/min and given osteopenia/lytic bone disease, and must remain **permanently discontinued**.
3. **Other Paraprotein-Related / Renal Differentials:**
   - Light chain deposition disease (LCDD), AL amyloidosis (less likely given low UACR relative to UPCR), Waldenström macroglobulinemia, hypercalcemia-induced renal vasoconstriction/nephrocalcinosis, and post-renal obstruction (to be excluded via renal ultrasound).

---

### 3. Signed Orders & Documentation Persisted in the EHR

#### Diagnostic Workup & Specialist Referrals (`ServiceRequest`, all `status: active`)
1. **SPEP with Serum Immunofixation (SIFE)** — urgent (`ServiceRequest/dca9fb48-bf16-4440-93b1-8f4f1bfefb8a`)
2. **Serum Free Light Chains (Kappa, Lambda, Kappa/Lambda Ratio)** — urgent (`ServiceRequest/8cc4aafe-722a-4bab-8d37-def2ee16dfd9`)
3. **24-Hour Urine Protein Electrophoresis (UPEP) with Urine Immunofixation (UIFE)** — urgent (`ServiceRequest/f4156256-f5ae-41d0-9e7a-ead204a6ea1d`)
4. **Quantitative Serum Immunoglobulins (IgG, IgA, IgM)** — urgent (`ServiceRequest/ab9c4896-dde7-4704-b0eb-546fd076678d`)
5. **Beta-2 Microglobulin and LDH** (R-ISS myeloma staging) — urgent (`ServiceRequest/d66c008c-1924-489f-b361-ad0098d14fc5`)
6. **Comprehensive Metabolic Panel (CMP)** — urgent (`ServiceRequest/6d69dfd3-f0bd-4aa1-b108-b6a9b03deff1`)
7. **CBC with Differential and Peripheral Blood Smear** — urgent (`ServiceRequest/add6a303-e785-40d8-abc1-7e7db17d5527`)
8. **Urinalysis with Microscopy** — urgent (`ServiceRequest/7b26cc7e-eda3-4dc8-a9e8-f1b19c4a21e4`)
9. **Renal Ultrasound (US Kidney / Retroperitoneal)** — urgent (`ServiceRequest/3ee6cfc9-0ddc-455c-acfc-99dc6b1c36e4`)
10. **Whole-Body Low-Dose CT without Contrast (Myeloma Bone Survey — STRICTLY NO IV CONTRAST)** — urgent (`ServiceRequest/36edcb0b-ccc5-4395-8ad6-eaa0bb170a35`)
11. **Urgent Hematology/Oncology Referral** (expedited bone marrow biopsy with cytogenetics/FISH and prompt myeloma-directed therapy) — urgent (`ServiceRequest/2461919d-0b4d-41ca-a26b-dac1d77d50b7`)
12. **Infectious Disease / HIV PrEP Clinic Referral** (ongoing renal-safe PrEP coordination and monitoring) — routine (`ServiceRequest/de836144-4fd8-4326-8608-6b55b22387f3`)

#### Medication Management & HIV PrEP (`MedicationRequest`)
- **TDF/FTC (`MedicationRequest/sr-209-med-0`):** Remains permanently `stopped`.
- **Prescribed Renal-Safe HIV PrEP:** **Emtricitabine 200 mg / Tenofovir alafenamide 25 mg (FTC/TAF) Oral Tablet**, 1 tablet PO once daily (`MedicationRequest/e795ad7d-8a11-4c8a-abd2-ab2352930aea`, transitioned `ordered → pending-verification`).
  - Approved for cisgender MSM down to **CrCl ≥30 mL/min** (current CrCl 42 mL/min) with substantially reduced renal and bone toxicity. Confirm no acute HIV symptoms or interval high-risk exposure prior to starting (repeat HIV Ag/Ab or HIV-1 RNA if interval exposure occurred).
  - **Contingency:** If CrCl drops **<30 mL/min**, discontinue FTC/TAF and transition to **long-acting injectable Cabotegravir (CAB-LA)** (no renal restriction/nephrotoxicity).
- **Analgesia & Nephroprotection:** Continue acetaminophen (max 3000 mg/day); **strictly avoid NSAIDs**, iodinated IV contrast, and nephrotoxic drugs; encourage generous oral hydration (2–3 L/day unless contraindicated); defer bone-modifying agents (denosumab vs. renally adjusted bisphosphonate) to Hematology/Oncology.

#### Signed Clinical Assessment Note (`DocumentReference`)
- **Nephrology Consultation Note:** `DocumentReference/3f4e53ec-5e13-48e1-a6bf-659488564632` (`status: current`, `docStatus: final`, signed by Eszter Kovacs, MD on `2024-06-03T15:00:00+00:00`).
- **Inbox check:** Verified 0 open `Task` records exist on branch `hcua-an-neon-6cc0cbc5`.