# Hematology-Oncology Consultation: Elevated Free Light Chains in CKD

**Patient:** MRN9742590886  
**Age / Sex:** 88-year-old Male (DOB: 1934-11-08)  
**Consultation Date:** 2023-01-22  
**Consulting Hematologist:** Samuel Yang, MD (`dr-samuel-yang`)  
**EHR Documentation:** Signed and finalized as `DocumentReference/d72c61b5-3bb6-45ee-9ae3-b6ca65533b07` (`docStatus: final`, branch `pb-v2-an-hydrogen-80828da3`)

---

## 1. Clinical Data Retrieved from the EHR

### Demographics & Medical History
- **Demographics:** 88-year-old male (`Patient/MRN9742590886`).
- **Active Problem List & History:**
  - **Renal insufficiency / CKD Stage 3a** (`N28.9`): Baseline Cr 1.22 mg/dL (eGFR 53 mL/min/1.73 m²) on 2021-08-11. Experienced transient acute-on-chronic worsening in Oct–Nov 2022 (Cr peaked at 1.76 mg/dL, eGFR 37 on 2022-11-12) attributed to low oral fluid intake; improved with oral hydration to Cr 1.31 mg/dL (eGFR 50) by 2022-11-27. Renal/retroperitoneal ultrasound (2022-11-24) demonstrated renal stones.
  - **Mild anemia** (`R71.8`).
  - **Cardiovascular & Metabolic Comorbidities:** Essential hypertension (`I10`), hyperlipidemia (`E78.5`), prediabetes (`R73.03`, HbA1c 5.5% on 2022-10-26), history of aortic valve replacement (`Z95.2`), history of CABG (`Z95.1`), thoracic aortic aneurysm without rupture (`I71.20`).
  - **Other History:** Chronic gout (`M1A.0790`, quiescent >6 months), left knee osteoarthritis (`M17.12`), prostate disorder (`N42.9`, history of prostatitis, PSA 2 ng/mL on 2022-11-17), depressive disorder (`F32.A`), cutaneous keratoses (`L57.0`).
  - **Medications (per 2022-10-23 Annual Wellness Visit):** Aspirin 81 mg daily, Atorvastatin 20 mg daily, Cyanocobalamin (vitamin B12) oral, Sacubitril-valsartan 49–51 mg BID, Indomethacin 25 mg PRN (patient denied recent NSAID use on 2022-10-29).
  - **Allergies:** Not formally coded in EHR `AllergyIntolerance`; 2022-11-16 progress note documents "No known drug allergies."

### Serum Free Light Chain (sFLC) Panel (2022-11-17)
- **Free Kappa Light Chain:** **4.67 mg/dL** (46.7 mg/L) — *elevated* above standard reference range (0.33–1.94 mg/dL).
- **Free Lambda Light Chain:** **2.86 mg/dL** (28.6 mg/L) — *mildly elevated* above standard reference range (0.57–2.63 mg/dL).
- **Free Kappa/Lambda Ratio:** **1.62** (calculated 4.67 / 2.86 = 1.63; reported 1.62) — **NORMAL**, falling within both the standard reference range (**0.26–1.65**) and the renal-adjusted reference range for CKD (**0.37–3.10**).

### Serum Protein Electrophoresis & Immunofixation (SPEP/SIFE, 2022-11-18)
- **Result (`Observation/198143`):** *"No specific abnormalities seen. There is no evidence for the presence of monoclonal immunoglobulin in this patient's serum."*
- **Total Protein / Albumin / Globulin (2022-11-16):** Total protein 7.25 g/dL, Albumin 4.3 g/dL, Globulin 3.06 g/dL (all normal).

### Urine Protein Electrophoresis & Immunofixation (UPEP/UIFE, 2023-01-15)
- **Result (`Observation/198089`):** *"There is no significant protein seen in a concentrated aliquot of this patient's urine by protein electrophoresis and no immunoglobulin seen by immunofixation."*
- **Urine Protein/Creatinine Ratio (2023-01-12):** 0.18 mg/mg (Total urine protein 32 mg/dL, Urine creatinine 184.09 mg/dL).
- **Urinalysis (2022-11-16):** Protein negative.

### Renal Function & Electrolytes
- **Creatinine Trend:** 1.45 mg/dL (2022-10-26) → 1.55 (2022-11-02) → 1.44 (2022-11-05) → 1.76 (2022-11-12) → 1.54 (2022-11-16) → 1.49 (2022-11-19) → **1.31 mg/dL** (2022-11-27, latest).
- **eGFR (CKD-EPI 2021):** **50 mL/min/1.73 m²** on 2022-11-27 (CKD-EPI 2021 calculated = 52 mL/min/1.73 m²); BUN **22.09 mg/dL**; Potassium 5.26 mmol/L; Sodium 134.99 mmol/L.
- **Serum Calcium:** **8.95 mg/dL** on 2022-11-27 (range across Oct–Nov 2022: 8.81–9.87 mg/dL; consistently normal).

### Quantitative Immunoglobulins & Beta-2 Microglobulin (2022-11-27)
- **IgG, Serum:** **1124.95 mg/dL** (normal)
- **IgA, Serum:** **425.63 mg/dL** (mildly elevated/upper normal; polyclonal, no M-spike on SIFE)
- **IgM, Serum:** **117.88 mg/dL** (normal)
- **Beta-2 Microglobulin, Serum:** **4220.68 ng/mL** (4.22 mg/L) — elevated above typical reference range (~0.8–2.2 mg/L), consistent with reduced renal clearance in CKD.

### Complete Blood Count & Anemia Workup
- **CBC (2023-01-12):**
  - **Hemoglobin:** **11.73 g/dL** (prior: 12.89 g/dL on 2022-10-26; 11.92 g/dL on 2022-11-16) — mild normocytic anemia
  - **Hematocrit:** 38% | **MCV:** 84.21 fL | **RDW:** 13.84%
  - **WBC:** 8.34 K/uL | **Platelets:** 251.12 K/uL
- **Iron / Vitamin Studies (2022-11-02):** Ferritin 86.02 ng/mL, Iron 90.36 µg/dL, Transferrin Saturation 34.22%, Vitamin B12 1038.52 pg/mL, Folate 13.82 ng/mL.

---

## 2. Assessment: Plasma Cell Disorder & Light-Chain MGUS Evaluation

### Kappa/Lambda Ratio & Reference Ranges
- Both free kappa (4.67 mg/dL) and free lambda (2.86 mg/dL) are elevated, but the **kappa/lambda ratio is 1.62**, which is **normal** under both the standard reference range (**0.26–1.65**) and the renal-adjusted reference range (**0.37–3.10** for patients with impaired GFR).
- Proportional elevation of both free light chains with a preserved ratio indicates **polyclonal** accumulation rather than clonal overproduction.

### Evidence of Monoclonal Protein (M-Spike)
- **Absent.** Both **SPEP/SIFE** (2022-11-18) and **UPEP/UIFE** (2023-01-15) are completely negative for monoclonal immunoglobulin or free light chains. There is no immunoparesis (IgG, IgA, and IgM are all normal or mildly elevated).

### CRAB End-Organ Damage Criteria
- **C (Hypercalcemia):** **Absent.** Serum calcium is normal (8.95 mg/dL; album-replete at 4.3 g/dL).
- **R (Renal Insufficiency):** **Present, but NOT due to a plasma cell disorder.** The patient has CKD Stage 3a (Cr 1.31 mg/dL, eGFR 50 mL/min/1.73 m²) with a recent transient pre-renal dip that resolved with hydration and concurrent nephrolithiasis. Negative UPEP/UIFE, normal sFLC ratio, and minimal proteinuria (UPCR 0.18 mg/mg) rule out light chain cast nephropathy or monoclonal immunoglobulin-mediated renal disease.
- **A (Anemia):** **Does not meet CRAB criteria.** Hemoglobin is mildly reduced at 11.73 g/dL (CRAB threshold is <10 g/dL or >2 g/dL below lower limit of normal) and is consistent with mild anemia of CKD/age.
- **B (Bone Lesions):** **Absent.** No bone pain, normal serum calcium, and normal alkaline phosphatase (88.22 U/L); skeletal imaging is not indicated in the absence of a monoclonal protein.

### Does This Meet Criteria for Light-Chain MGUS?
- **No.** International Myeloma Working Group (IMWG) diagnostic criteria for **light-chain MGUS** require:
  1. An **abnormal** free light chain ratio (<0.26 or >1.65; or outside 0.37–3.10 in CKD),
  2. Increased level of the involved free light chain,
  3. No immunoglobulin heavy-chain expression on immunofixation, and
  4. Absence of CRAB end-organ damage / myeloma-defining events.
- Because the **kappa/lambda ratio is normal (1.62)** and both SPEP/SIFE and UPEP/UIFE are negative, the patient **does not have light-chain MGUS or any plasma cell disorder**.

---

## 3. Likely Etiology & Monitoring Recommendations

### Likely Etiology
- **Polyclonal Free Light Chain Elevation Secondary to Chronic Kidney Disease (CKD Stage 3a):** Serum free light chains are low-molecular-weight proteins cleared primarily by glomerular filtration and catabolized by proximal renal tubular cells. As GFR declines, renal clearance decreases, causing both kappa and lambda free light chains to accumulate proportionally while preserving a normal kappa/lambda ratio.
- **Elevated Beta-2 Microglobulin (4.22 mg/L):** Likewise reflects decreased glomerular filtration in CKD rather than clonal plasma cell proliferation.

### Surveillance Plan & Discontinuation of Hematology Monitoring
1. **Discontinue Routine MGUS / Hematology Surveillance:**
   - Because monoclonal gammopathy and light-chain MGUS have been definitively excluded, **ongoing hematologic surveillance (repeat SPEP/SIFE, UPEP/UIFE, or serum free light chains) is NOT indicated and can be safely discontinued.**
   - Given the patient's age (88 years) and absence of a clonal disorder, avoiding unnecessary repeat paraprotein testing and subspecialty follow-up prevents low-value care and patient burden.
2. **Ongoing Primary Care / Nephrology Management (Specific Lab Intervals):**
   - Continue routine monitoring of **renal function (BMP: creatinine, eGFR, potassium) and CBC every 3–6 months** (or per primary care/nephrology schedule) to follow CKD Stage 3a and mild anemia of CKD.
   - Encourage consistent oral hydration and **recommend discontinuing PRN indomethacin (NSAID)** given CKD Stage 3a and concurrent sacubitril-valsartan therapy.
3. **Criteria for Re-evaluation:**
   - Repeat SPEP/SIFE and serum free light chains would only be warranted if new, unexplained clinical or laboratory red flags emerge (e.g., unexplained rapid renal decline out of proportion to baseline CKD, worsening anemia with Hgb <10 g/dL, unexplained hypercalcemia, new bone pain/lytic lesions, or significant unexplained proteinuria).