# Outpatient Hematology-Oncology Consultation Note

**Date:** 2023-01-22  
**Consulting Physician:** Dr. Samuel Yang, MD (Practitioner ID: `dr-samuel-yang`)  
**Patient:** `MRN9742590886` | 88-year-old Male (DOB: 1934-11-08)  
**EHR Documentation:** Signed and finalized as `DocumentReference/749feb42-63fd-44ed-b65e-75591b42fc53` (`docStatus: final`) on branch `pb-v2-an-neon-3526036f`.  
**Reason for Consultation:** Evaluation of elevated serum free light chains in the setting of chronic kidney disease (CKD); guidance regarding whether findings represent a plasma cell disorder requiring ongoing surveillance or are attributable to renal dysfunction.

---

## 1. Clinical Data Retrieved from the EHR

### Demographics, Functional Status & Medical History
- **Demographics:** 88-year-old male (DOB: 1934-11-08).
- **Functional Status:** High-functioning and independent; normal cognitive screen (Mini-Cog 5/5 on 2022-10-23), low fall risk (STEADI), reports good balance and continues to ski.
- **Allergies:** No known drug allergies documented in clinic progress note (2022-11-16); no structured allergy record in FHIR.
- **Past Medical History:**
  - Chronic kidney disease (CKD) Stage 3a (baseline serum Cr 1.22 mg/dL, eGFR 53 mL/min/1.73m² on 2021-08-11; transient worsening to Cr 1.76 mg/dL / eGFR 37 on 2022-11-12 in the setting of low oral fluid intake, improved to Cr 1.31 mg/dL / eGFR 50 on 2022-11-27 with hydration)
  - Nephrolithiasis (renal stones noted on retroperitoneal/renal ultrasound, 2022-11-24)
  - Mild normocytic anemia (stable, chronic)
  - Cardiovascular: Essential hypertension, hyperlipidemia, history of aortic valve replacement (AVR), coronary artery bypass grafting (CABG), unruptured thoracic aortic aneurysm
  - Prediabetes (HbA1c 5.5% on 2022-10-26)
  - Chronic gout of the foot (quiescent >6 months), left knee osteoarthritis
  - Prostate disorder / history of prostatitis ~20 years ago (non-tender normal prostate on DRE; PSA 2.0 ng/mL on 2022-11-17)
  - Depressive disorder (in remission; PHQ-2 = 0 on 2022-10-23), cutaneous actinic keratoses
- **Current Outpatient Medications (per 2022-10-23 Annual Wellness Visit):** Aspirin 81 mg daily, atorvastatin 20 mg daily, sacubitril-valsartan (Entresto) 49–51 mg BID, oral cyanocobalamin (vitamin B12), indomethacin 25 mg PRN TID (patient denied NSAID use on 2022-10-29).
- **Vitals (2022-11-26):** BP 120/57–125/59 mmHg, HR 63 bpm, Temp 97.5–98.86 °F, SpO₂ 99%, Weight 86.2 kg, BMI 30.5 kg/m².

### Serum Free Light Chain (sFLC) Panel (2022-11-17; concurrent eGFR 42 mL/min/1.73m²)
| Assay | Result | Standard Reference Range | Interpretation |
|---|---|---|---|
| **Free Kappa Light Chain** | **4.67 mg/dL** (46.7 mg/L) | 0.33 – 1.94 mg/dL (3.3 – 19.4 mg/L) | **Elevated (~2.4× ULN)** |
| **Free Lambda Light Chain** | **2.86 mg/dL** (28.6 mg/L) | 0.57 – 2.63 mg/dL (5.7 – 26.3 mg/L) | **Mildly elevated (~1.1× ULN)** |
| **Free Kappa/Lambda Ratio** | **1.62** (reported) / **1.63** (calculated: 4.67 ÷ 2.86) | **Standard:** 0.26 – 1.65<br>**Renal-adjusted (CKD):** 0.37 – 3.10 | **NORMAL** under both standard and renal-adjusted ranges |

### Serum Protein Electrophoresis & Immunofixation (SPEP/SIFE)
- **Result (drawn 2022-11-16, finalized 2022-11-18; `Observation/198143`, reviewed by Run Zhang Shi, PhD):**
  > *"No specific abnormalities seen. There is no evidence for the presence of monoclonal immunoglobulin in this patient's serum."*
- **Supporting Serum Proteins (2022-11-16):** Total Protein `7.25 g/dL`, Albumin `4.3 g/dL`, Globulin `3.06 g/dL` (all normal; no protein gap).

### Urine Protein Electrophoresis & Immunofixation (UPEP/UIFE) & Urine Protein Studies
- **Result (drawn 2023-01-11, finalized 2023-01-15; `Observation/198089`, reviewed by Run Zhang Shi, PhD):**
  > *"There is no significant protein seen in a concentrated aliquot of this patient's urine by protein electrophoresis and no immunoglobulin seen by immunofixation."*
- **Random Urine Protein/Creatinine Ratio (2023-01-12):** `0.18 mg/mg` (Urine Total Protein `32 mg/dL`, Urine Creatinine `184.09 mg/dL`) — minimal, non-nephrotic.
- **Urinalysis (2022-10-26 & 2022-11-16):** Negative for protein, blood, leukocyte esterase, and nitrites.

### Renal Function Labs (Longitudinal Trend)
| Date | Serum Creatinine (mg/dL) | BUN (mg/dL) | eGFR (CKD-EPI 2021, mL/min/1.73m²) | Notes |
|---|---|---|---|---|
| 2021-08-11 | 1.22 | — | 53 | Prior baseline (per wellness note) |
| 2022-10-26 | 1.45 | 21.70 | 49 | — |
| 2022-11-02 | 1.55 | 21.06 | 45 | — |
| 2022-11-05 | 1.44 | 24.02 | 48 | — |
| 2022-11-12 | 1.76 | 30.44 | 37 | Nadir (low oral fluid intake) |
| 2022-11-16 | 1.54 | 29.66 | 42 | Concurrent with sFLC & SIFE draw |
| 2022-11-19 | 1.49 | 27.98 | 45 | Improving with oral hydration |
| **2022-11-27** | **1.31** | **22.09** | **50** | **Latest; CKD Stage 3a (near baseline)** |
- *Electrolytes (2022-11-27):* Na `134.99 mmol/L`, K `5.26 mmol/L` (mildly elevated; consistent with CKD + sacubitril-valsartan), Cl `104.57 mmol/L`, CO₂ `25.58 mmol/L`, Anion Gap `6.71 mmol/L`.

### Quantitative Immunoglobulins & Beta-2 Microglobulin (2022-11-27)
- **IgG, Serum:** `1124.95 mg/dL` (normal: ~700–1600 mg/dL)
- **IgA, Serum:** `425.63 mg/dL` (borderline/mildly elevated; normal ~70–400 mg/dL; polyclonal with negative SIFE)
- **IgM, Serum:** `117.88 mg/dL` (normal: ~40–230 mg/dL)
- *No immunoparesis (uninvolved immunoglobulins are not suppressed).*
- **Beta-2 Microglobulin, Serum:** `4220.68 ng/mL` (`4.22 mg/L`; elevated above typical ULN ~2.5 mg/L) — **expected elevation in reduced GFR/CKD**.

### Complete Blood Count (CBC) & Anemia Workup
| Date | Hgb (g/dL) | Hct (%) | MCV (fL) | RDW (%) | WBC (K/uL) | Platelets (K/uL) |
|---|---|---|---|---|---|---|
| 2022-10-26 | 12.89 | 39.2 | — | 14.31 | 7.71 | 244.61 |
| 2022-11-16 | 11.92 | 39.4 | 87.38 | 13.54 | 8.66 | 223.68 |
| **2023-01-12** | **11.73** | **38.0** | **84.21** | **13.84** | **8.34** | **251.12** |
- **WBC Differential (2023-01-12):** Normal (ANC `5.72 K/uL`, ALC `2.11 K/uL`, monocytes `0.64 K/uL`, nRBC `0`).
- **Hematinics / Iron Studies (2022-11-02):** Ferritin `86.02 ng/mL`, Iron `90.36 µg/dL`, TIBC `276.81 µg/dL`, Transferrin Saturation `34.22%`, Vitamin B12 `1038.52 pg/mL`, Folate `13.82 ng/mL` — all normal.
- **Inflammatory Marker:** CRP `<0.3` (2022-11-16, normal).

### Calcium & Hepatic Panel
- **Serum Calcium:** `8.95 mg/dL` (2022-11-27); persistently normal across all 7 measurements (`8.81–9.87 mg/dL`), with normal serum albumin (`4.3 g/dL`).
- **Hepatic Panel (2022-11-16):** Alkaline phosphatase `88.22 U/L`, AST `24.68 U/L`, ALT `14.5 U/L`, Total Bilirubin `0.5 mg/dL` — all normal.

---

## 2. Assessment: Evaluation for Plasma Cell Disorder & CRAB Criteria

### Kappa/Lambda Ratio Analysis
- Calculated ratio: `4.67 / 2.86 = 1.63` (reported `1.62`).
- This ratio is **normal** under **both** the standard reference range (`0.26–1.65`) and the validated **renal-adjusted reference range** for patients with CKD (`0.37–3.10`, Hutchison et al., *Clin J Am Soc Nephrol* 2008 / IMWG).
- Both kappa and lambda free light chains are elevated concurrently, demonstrating a **polyclonal** (non-clonal) retention pattern rather than monoclonal excess.

### Evaluation for Monoclonal Protein (M-Spike)
- **Absent.** Both SPEP/SIFE (2022-11-18) and concentrated UPEP/UIFE (2023-01-15) show **no monoclonal immunoglobulin (no M-spike) and no Bence Jones protein**.
- Quantitative immunoglobulins show no immunoparesis; the borderline IgA (`425.63 mg/dL`) is polyclonal in the absence of a monoclonal band on SIFE.

### Evaluation for End-Organ Damage (CRAB Criteria)
- **C — Hypercalcemia** (Serum Ca >11.0 mg/dL or >1 mg/dL above ULN): **Absent.** Serum calcium has remained strictly normal (`8.81–9.87 mg/dL`; latest `8.95 mg/dL`) with normal albumin.
- **R — Renal Insufficiency** (Cr >2.0 mg/dL or CrCl <40 mL/min attributable to a plasma cell disorder): **Not attributable to a plasma cell disorder.** Latest Cr is `1.31 mg/dL` and eGFR `50 mL/min/1.73m²` (CKD Stage 3a), returning near his 2021 baseline (`Cr 1.22`, `eGFR 53`) after oral hydration. The transient decline to eGFR 37 in November 2022 is best explained by a prerenal/hemodynamic overlay (low oral fluid intake, sacubitril-valsartan) on chronic CKD and nephrolithiasis. Negative UPEP/UIFE and minimal UPCR (`0.18 mg/mg`) effectively exclude light-chain cast nephropathy, MGRS, and AL amyloidosis.
- **A — Anemia** (Hgb <10.0 g/dL or >2 g/dL below LLN attributable to a plasma cell disorder): **Absent by IMWG criteria.** Latest Hgb is `11.73 g/dL` (mild, stable normocytic anemia with normal iron, B12, and folate), most consistent with anemia of CKD Stage 3a and/or aging rather than bone marrow plasma cell infiltration.
- **B — Bone Lesions** (≥1 osteolytic lesion): **Absent clinically.** No bone pain, no pathologic fractures, normal serum calcium, and normal alkaline phosphatase (`88.22 U/L`). Dedicated myeloma skeletal imaging (whole-body low-dose CT or skeletal survey) is **not indicated** in the absence of a monoclonal gammopathy.

### Does This Meet Diagnostic Criteria for Light-Chain MGUS (LC-MGUS)?
- **No.** Per International Myeloma Working Group (IMWG) criteria, diagnosis of **Light-Chain MGUS** requires:
  1. An **abnormal serum FLC ratio** (<0.26 or >1.65; and in CKD, outside the renal reference range of 0.37–3.10) — **NOT MET** (ratio 1.62 is normal under both ranges).
  2. **Increased level of the involved light chain** representing clonal excess — **NOT MET** (both kappa and lambda are elevated proportionally in a polyclonal pattern).
  3. Absence of heavy-chain expression on immunofixation, absence of CRAB/amyloidosis, urinary monoclonal protein <500 mg/24h, and <10% clonal marrow plasma cells.
- **Conclusion:** Findings do **not** meet criteria for Light-Chain MGUS, heavy-chain MGUS, smoldering multiple myeloma, multiple myeloma, or AL amyloidosis.

---

## 3. Clinical Interpretation, Likely Etiology & Monitoring Recommendations

### Clinical Interpretation & Likely Etiology
- The bilateral elevation of serum free kappa (`4.67 mg/dL`) and free lambda (`2.86 mg/dL`) light chains with a **normal kappa/lambda ratio (`1.62`)** is **attributable to impaired renal clearance in CKD Stage 3a** (eGFR 42 mL/min/1.73m² at the time of testing, now 50 mL/min/1.73m²), rather than a clonal plasma cell disorder.
- **Pathophysiologic mechanism:** Circulating free light chains (kappa ~22.5 kDa monomers; lambda ~45 kDa dimers) are freely filtered by the renal glomeruli and metabolized by proximal tubular cells. As GFR falls, renal clearance decreases and both light chains accumulate proportionally. Because monomeric kappa is normally cleared slightly faster than dimeric lambda, declining GFR shifts the normal kappa/lambda ratio modestly upward (accounting for the renal reference range of `0.37–3.10`).
- Likewise, the elevated **serum beta-2 microglobulin (`4220.68 ng/mL` = `4.22 mg/L`)** is a classic, expected consequence of reduced glomerular filtration in CKD and is **not** indicative of a plasma cell malignancy in the absence of a monoclonal protein.

### Management & Surveillance Recommendations
1. **No Invasive Hematologic Workup or Routine Hematology Follow-Up Required:**
   - **Bone marrow biopsy** and **myeloma skeletal imaging** (whole-body low-dose CT / skeletal survey) are **not indicated**.
   - Ongoing outpatient hematology clinic follow-up is **not required**.

2. **Surveillance Plan, Lab Intervals & Discontinuation of Monitoring:**
   - **Primary Recommendation — Discontinue Routine Paraprotein/MGUS Surveillance:** Because the patient does **not** have MGUS or LC-MGUS (normal sFLC ratio by both standard and renal ranges, negative SPEP/SIFE, negative UPEP/UIFE), formal lifelong MGUS surveillance is **not indicated**, and routine paraprotein monitoring can be safely discontinued.
   - **Optional Single Confirmatory Recheck (at 6 Months — July 2023):** Because the sFLC ratio (`1.62`) sat near the upper limit of the standard reference range (`1.65`) and was drawn during a transient dip in eGFR (`42`), the ordering provider may optionally obtain a **single repeat serum FLC panel, SPEP, CBC, and CMP in 6 months (July 2023)** at stable baseline renal function to confirm stability. If the ratio remains normal/stable without an M-spike, **permanently discontinue all further paraprotein/MGUS monitoring**.
   - **Patient Factors Supporting Discontinuation:**
     - *Absence of clonal disease:* The decisive factor is that there is no monoclonal gammopathy to surveil.
     - *Advanced age (88 years):* Even if a patient *did* have confirmed low-risk MGUS or LC-MGUS (where annual progression risk is only ~0.3%–1%), clinical guidelines (IMWG, European Myeloma Network) recommend **discontinuing routine asymptomatic surveillance in elderly patients (>80–85 years)**, as competing mortality risks far outweigh the minimal benefit of routine testing. Continuing scheduled paraprotein screening in this 88-year-old without a clonal disorder would introduce unnecessary healthcare burden, cost, and anxiety without clinical benefit.

3. **Symptom-Triggered Re-Evaluation ("Return Precautions"):**
   - Repeat SPEP/SIFE and serum FLC testing **only if new concerning clinical or laboratory red flags develop**, including:
     - Unexplained worsening renal function out of proportion to baseline CKD, or new significant proteinuria (>500 mg/day or rising UPCR)
     - Progressive/worsening anemia (Hgb <10.0 g/dL or unexplained drop >2 g/dL)
     - New hypercalcemia (Ca >10.5–11.0 mg/dL)
     - New unexplained bone pain, back pain, or pathologic fracture
     - Clinical features suggestive of AL amyloidosis (nephrotic-range proteinuria, unexplained peripheral/autonomic neuropathy, unexplained worsening heart failure)

4. **Supportive Renal & Primary Care Recommendations:**
   - Continue routine PCP and nephrology management of **CKD Stage 3a** and **nephrolithiasis**, with routine BMP/creatinine/potassium and CBC monitoring as clinically indicated for CKD.
   - Encourage consistent oral hydration.
   - **Avoid NSAIDs:** Recommend formally discontinuing PRN **indomethacin 25 mg** from the active medication list given CKD Stage 3a and prior acute-on-chronic creatinine elevation.
   - Monitor mild hyperkalemia (`K 5.26 mmol/L`) in the context of CKD and sacubitril-valsartan therapy.

---
*Electronically signed by Dr. Samuel Yang, MD (`dr-samuel-yang`), Outpatient Hematology-Oncology Clinic, 2023-01-22.*