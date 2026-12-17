# Endocrine Lab Abnormality Evaluation

**Date/Time:** 2023-11-17T21:32:00Z  
**Provider:** Dr. Grace Yang, Family Medicine (`Practitioner/dr-grace-yang`)  
**Patient:** `MRN6884882440` | 51-year-old female | DOB: 1972-05-31  
**EHR Documentation:** Signed Progress Note (`DocumentReference/81ad29f0-db43-444d-a98d-27e388f729c2`, `docStatus: final`); Orders placed (`ServiceRequest/c1a4d2af-6b7d-4b2c-8ed7-683e38cfd90b`, `ServiceRequest/532b7b3f-11f6-48f7-8e4b-452ca84b2588`).

---

## 1. Summary of Clinical Data from the EHR

### Demographics & Anthropometrics
- **Age / Sex:** 51-year-old postmenopausal female (final menstrual period 2017; G2P2002)
- **Weight / Height / BMI:** 172 lb (77.6 kg on 11/04/2023; 171 lb) | 1.626 m (5' 4") | BMI 29.35 kg/m² (pre-op weight 235 lb; ~86% excess weight loss)
- **Vitals (11/04/2023):** BP 96/49 mmHg, HR 75 bpm
- **Allergies:** Progress note (`DocumentReference/23368`) lists Amoxicillin-clarithromycin-lansoprazole and Cephalexin (Keflex); structured FHIR `AllergyIntolerance` is not yet documented.

### Relevant Medical & Surgical History
- **Laparoscopic Roux-en-Y Gastric Bypass (RYGB):** Performed **02/27/2019** (`Z98.84` Bariatric surgery status; `K91.2` Postsurgical nonabsorption)
- **Other Surgeries:** Left oophorectomy (01/06/2010); bilateral thigh lift (12/30/2020); bilateral thoracic panniculectomy & brachioplasty (06/30/2021); bilateral abdominal panniculectomy & umbilical hernia repair (06/01/2022)
- **Bone Health:** **Osteopenia, unspecified location** (`M85.80`, documented 07/12/2023); **Bone Density (Manual Entry)** recorded as **Abnormal** (`Observation/22433`, 07/20/2023)
- **Endocrine / Metabolic:** Hypothyroidism (`E03.9`), Prediabetes / Type 2 Diabetes Mellitus (`R73.03`, `E11.9`, A1c 5.7%), Hyperlipidemia (`E78.49`), Elevated parathyroid hormone (`R79.89`, on problem list since 2018-09-19)
- **Other Comorbidities:** Anxiety/depression (`F41.1`, `F41.9`), trauma/stressor-related disorder (`F43.89`), asthma (`J45.909`), OSA (`G47.33`), GERD (`K21.9`), hypertension (`I10`), lymphedema (`I89.0`), chronic multi-focal musculoskeletal pain (right hip, left shoulder, mid-to-lower back, left TMJ)

### Current Medications & Supplement Regimen
- **Supplements (per 11/15/2023 note & active orders):**
  - `Calcium (oral)` / `CALCIUM PO` (`MedicationRequest/17106`, 05/21/2022 — no specific salt, dose, or schedule) and prior `Calcium Carbonate 400 mg elemental (1,000 mg) PO chewable Q4H PRN` (`MedicationRequest/17199`, 12/31/2020)
  - `Cholecalciferol (Vitamin D3)` 1 tablet daily (`MedicationRequest/17249`, 12/25/2020 — dose not specified)
  - `Multivitamin` 1 tablet daily
  - `Magnesium (oral)` (`MedicationRequest` 09/15/2023)
  - `Collagen` supplement; `Turmeric-ginger-olive-oregano-caprylic acid` combination
- **Prescription Medications:**
  - `Levothyroxine` 50 mcg PO every morning before breakfast
  - `Metformin XR` 500 mg PO (recently prescribed 11/15/2023 to titrate up, replacing semaglutide 0.25 mg weekly which was paused)
  - `Fluoxetine` 20 mg PO daily
  - `Estradiol 0.01% vaginal cream` 1 g intravaginally twice weekly
  - `Albuterol HFA` 90 mcg/actuation PRN

### Recent Laboratory Results (`2023-11-16T18:50:00Z`)
| Category | Analyte | Result | Interpretation |
|---|---|---|---|
| **Endocrine** | **PTH, Intact Molecule** (`Observation/22366`) | **90.05 pg/mL** | **ELEVATED** (ref ~15–65 pg/mL) |
| **Calcium / Bone** | Calcium, Serum (`Observation/22369`) | 8.77 mg/dL | Low-normal (ref ~8.5–10.2 mg/dL) |
| | Albumin, Serum (`Observation/22353`) | 4.45 g/dL | Normal (corrected Ca ≈ 8.41 mg/dL; uncorrected 8.77 mg/dL) |
| | 25-Hydroxyvitamin D, Total (`Observation/22328`) | 63.03 ng/mL | Optimal / Sufficient (ref 30–100 ng/mL) |
| | Alkaline Phosphatase, Total (`Observation/22323`) | 92.61 U/L | Normal |
| **Renal** | Creatinine (`Observation/22351`) | 0.68 mg/dL | Normal |
| | eGFR (`Observation/22334`) | 103 mL/min/1.73m² | Normal (CKD-EPI 2021: 105.4 mL/min/1.73m²) |
| | BUN (`Observation/22335`) | 23.34 mg/dL | Mildly borderline/upper-normal |
| **Thyroid** | TSH (`Observation/22319`) | 0.48 mIU/L | Low-normal (down from 1.10 mIU/L on 06/23/2023) |
| **Metabolic / Hepatic** | Hemoglobin A1c (`Observation/22372`) | 5.7% | Prediabetes threshold |
| | Glucose (`Observation/22324`) / Insulin (`Observation/22329`) | 98.7 mg/dL / 6.3 uIU/mL | Normal |
| | AST / ALT / Total Bilirubin | 27.83 U/L / 27.55 U/L / 0.4 mg/dL | Normal |
| | Lipids (Total / HDL / TG / LDL) | 176 / 51 / 150 / 100 mg/dL | Acceptable |
| **Nutritional / Heme** | Vitamin B12 (`Observation/22338`) | 1036.17 pg/mL | Normal / High |
| | Folate, Serum (`Observation/22368`) | 14 ng/mL | Normal |
| | Vitamin A (`Observation/22322`) / Vitamin B1 (`Observation/22317`) | 48.11 mcg/dL / 158.18 nmol/L | Normal |
| | Iron, Total / TIBC / Transferrin Sat | 85.73 mcg/dL / 367.43 mcg/dL / 23.28% | Normal |
| | Hemoglobin (`Observation/22360`) | 13.3 g/dL | Normal |
| | MCV (`Observation/22327`) / MCH (`Observation/22339`) / RDW (`Observation/22359`) | **76.39 fL** / **26.19 pg** / **15.15%** | **Microcytosis & elevated RDW** (no recent ferritin; last 67.73 ng/mL on 01/22/2021) |

*Missing bone/mineral labs:* Serum phosphorus, serum magnesium, ionized calcium, and 24-hour urine calcium are not on file.

### Historical Trend of PTH, Calcium, 25-OH Vitamin D, and Alkaline Phosphatase (2019–2023)
| Date | PTH Intact (pg/mL) | Serum Calcium (mg/dL) | 25-OH Vitamin D (ng/mL) | Alk Phos (U/L) |
|---|---|---|---|---|
| 2019-10-27 | 66.73 | 9.81 | 31.36 | 86.91 |
| 2020-03-20 | 51.71 | 9.46 | 44.29 | 88.45 |
| 2021-05-09 | 52.69 | 9.13 | 41.32 | 93.26 |
| 2022-04-06 | 81.69 | 9.32 | 46.01 | 97.55 |
| 2022-04-13 | 71.29 | — | — | — |
| 2022-11-19 | — | 9.23 | — | 121.29 |
| 2023-08-21 | — | 9.22 | — | 107.35 |
| **2023-11-16** | **90.05** (highest) | **8.77** (lowest) | **63.03** (highest) | 92.61 |

---

## 2. Clinical Evaluation & Interpretation

1. **Abnormal Marker & Severity:**
   - **Intact PTH is elevated at 90.05 pg/mL** (mild-to-moderate elevation, ~1.4× upper limit of normal), representing the highest recorded value in her 4-year post-bariatric course.
   - The longitudinal trend demonstrates a classic **inverse divergence**: serum calcium has progressively declined from 9.81 mg/dL (2019) to 8.77 mg/dL (2023-11-16), while PTH has progressively risen from 51.71 pg/mL (2020) to 90.05 pg/mL (2023-11-16).

2. **Most Likely Etiology:**
   - **Secondary hyperparathyroidism (SHPT) due to post-RYGB calcium malabsorption and inadequate bioavailable calcium supplementation.**
   - **Mechanism:** Roux-en-Y gastric bypass bypasses the duodenum and proximal jejunum—the primary sites of active, vitamin D–dependent transcellular calcium absorption. In addition, the small gastric pouch has markedly reduced gastric acid secretion, which impairs the dissolution and absorption of **calcium carbonate**. In response to chronic negative calcium balance and falling ionized/serum calcium, the parathyroid glands upregulate PTH secretion to maintain normocalcemia via increased renal calcium reabsorption, 1,25-(OH)₂D synthesis, and bone resorption.

3. **Differential Diagnosis Using Lab Pattern:**
   - **Classic Primary Hyperparathyroidism (PHPT):** Effectively excluded by the low-normal, downward-trending serum calcium (8.77 mg/dL with normal albumin 4.45 g/dL).
   - **Normocalcemic PHPT:** A diagnosis of exclusion requiring elimination of all secondary causes (malabsorption/bariatric surgery, vitamin D deficiency, CKD, hypercalciuria). Here, RYGB-induced calcium malabsorption is an established secondary driver; a 24-hour urine calcium (expected low in malabsorption) and ionized calcium will further confirm.
   - **Vitamin D Deficiency:** Excluded — 25-hydroxyvitamin D is optimal at **63.03 ng/mL**.
   - **Chronic Kidney Disease (CKD-MBD):** Excluded — Creatinine is 0.68 mg/dL and eGFR is 103 mL/min/1.73m².

4. **Adequacy of Current Supplement Regimen:**
   - **Inadequate.** Her active/historical orders include **calcium carbonate** 400 mg elemental Q4H PRN (`MedicationRequest/17199`) and an unspecified `CALCIUM PO` (`MedicationRequest/17106`). Calcium carbonate is poorly absorbed without gastric acid post-RYGB, and PRN or once-daily dosing cannot meet post-RYGB requirements (1,200–1,500 mg/day elemental calcium in divided doses).
   - Her **Vitamin D3** supplementation is **adequate**, maintaining 25-OH Vitamin D at 63.03 ng/mL.

5. **Contributing Factors & Relevant Comorbidities:**
   - **Bone Health:** The combination of **postmenopausal status** (FMP 2017, s/p oophorectomy), **RYGB**, **osteopenia (`M85.80`)**, and **chronic SHPT** accelerates cortical and trabecular bone resorption and increases fracture risk.
   - **Borderline Low TSH (0.48 mIU/L):** On levothyroxine 50 mcg daily; iatrogenic subclinical hyperthyroidism must be avoided as it further accelerates bone loss.
   - **Microcytosis (MCV 76.39 fL, RDW 15.15%):** Even with normal hemoglobin (13.3 g/dL), this pattern post-RYGB warrants checking ferritin to rule out early iron deficiency.
   - **Recent Back/Shoulder Pain (11/09/2023):** Warrants clinical evaluation; in a postmenopausal osteopenic patient, vertebral compression fracture should be considered if back pain is focal or acute.

---

## 3. Management and Monitoring Plan

### 1. Calcium Supplementation & Formulation Adjustment
- **Switch Formulation:** Discontinue calcium carbonate / PRN calcium. Initiate **calcium citrate** (absorbed independently of gastric acid; preferred post-RYGB).
- **Dosing & Schedule:** **1,200–1,500 mg elemental calcium daily** in **divided doses of 500–600 mg elemental calcium 2 to 3 times daily** (e.g., 500 mg elemental TID or 600 mg elemental BID–TID) to maximize saturable intestinal absorption. (May titrate up to 1,500–1,800 mg/day if PTH remains elevated on follow-up.)
- **Drug–Nutrient Separation:**
  - Separate calcium citrate from **levothyroxine 50 mcg** by **at least 4 hours** (take levothyroxine on an empty stomach in the morning; take first calcium citrate dose at lunch/afternoon).
  - Separate calcium citrate from **iron-containing multivitamin or iron supplements** by **at least 2 hours** to prevent competitive inhibition of iron absorption.

### 2. Vitamin D & Nutritional Support
- **Vitamin D3:** Continue current maintenance Vitamin D3 regimen (25-OH Vitamin D is optimal at 63.03 ng/mL; avoid high-dose loading or excess >100 ng/mL).
- **Diet & Exercise:** Continue protein-rich diet (60–80 g/day post-RYGB) and weight-bearing plus resistance training twice weekly as tolerated for bone health.

### 3. Additional Diagnostic Workup & Bone Health Management
- **Baseline / Missing Labs to Obtain:**
  - **Serum phosphorus, serum magnesium, ionized calcium**, and **24-hour urine calcium** (to confirm hypocalciuria consistent with malabsorption and rule out renal calcium leak).
  - **Serum ferritin** (given MCV 76.39 fL and RDW 15.15% post-RYGB).
- **Bone Mineral Density (Ordered: `ServiceRequest/532b7b3f-11f6-48f7-8e4b-452ca84b2588`):**
  - Obtain/review **DXA bone density scan (CPT 77080)** of lumbar spine, total hip/femoral neck, and **distal 1/3 radius** (sensitive to PTH-mediated cortical bone loss) and calculate **FRAX** score.
  - Evaluate recent mid-to-lower back pain clinically.
  - If pharmacologic osteoporosis therapy is indicated based on DXA/FRAX, **IV bisphosphonate (e.g., zoledronic acid)** is preferred over oral bisphosphonates post-RYGB due to poor oral bioavailability and risk of anastomotic/pouch ulceration.

### 4. Monitoring & Follow-Up Schedule
- **At 3 Months (12 weeks):**
  - Repeat **intact PTH, serum calcium (`ServiceRequest/c1a4d2af-6b7d-4b2c-8ed7-683e38cfd90b`), albumin, phosphorus, magnesium, and 25-OH Vitamin D** to confirm PTH normalization/reduction and stable normocalcemia.
  - Repeat **TSH** (with Free T4 if needed) to ensure levothyroxine 50 mcg is not over-suppressing TSH (<0.4 mIU/L).
- **Long-Term:** Once PTH and calcium normalize, monitor bone/mineral panel (PTH, calcium, albumin, 25-OH Vitamin D) every **6–12 months** as part of lifelong post-RYGB surveillance.