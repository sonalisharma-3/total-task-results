# Endocrinology Osteoporosis Monitoring and Metabolic Complication Assessment

**Date/Time:** 2024-03-12 16:45  
**Author:** Dr. Pamela Stewart, MD (Outpatient Endocrine Clinic; Practitioner ID: `dr-pamela-stewart`)  
**Patient:** Lianna Ostrom (`Patient/MRN2445662585`)  
**DOB / Demographics:** 1963-04-18 (60-year-old postmenopausal female; LMP 04/07/2010; height 1.6 m [5'3"], weight 53.9 kg [118.8 lb], BMI 21.05 kg/m² per 12/06/2023 H&P)  
**EHR Documentation:** Signed & finalized as `DocumentReference/22a1ea8b-d5ef-47db-8cae-7394de6b89df` on branch `pb-an-neon-3d98102c`

---

## 1. Clinical Data & History Summary

### Osteoporosis & Fracture History
- **Diagnosis:** Postmenopausal / age-related osteoporosis (`M81.0`, active problem list since 03/22/2023, updated 03/12/2024).
- **High-Risk Fragility & Fall-Related Fracture History:**
  - **Bilateral distal radius and ulna fractures with malunion** (`S52.91XP`, `S52.92XP`, `S52.521P`, `S52.201P`, `S52.202P`, `S52.501P`, `S52.502P`) following falls (~4–5 years ago on the right; subsequently on the left), status post **left distal ulna resection (Darrach procedure)** on 12/06/2023.
  - **Cervical vertebral fractures:** Closed fracture of multiple cervical vertebrae, subsequent encounter (`S12.9XXD`, documented 05/05/2023).
  - **Other fractures/orthopedic history:** Closed nasal bone fracture and open dentoalveolar fracture (10/04/2013); prior right hip surgery and right shoulder surgery (dates unspecified); chronic low back pain (`M54.50`).
  - **Fall risk:** History of falls (`W19.XXXD`) compounded by **peripheral neuropathy** (`G62.9`) causing balance impairment, baseline low blood pressure (103–111/64–73 mmHg), and loop diuretic therapy.

### Relevant Comorbidities Affecting Bone Metabolism & Therapy Selection
- **Alcoholic cirrhosis of the liver** (`K70.31`, `K74.60`): Previously decompensated with ascites (serial paracenteses in 2020–2021), hepatic encephalopathy (`K76.82`), and hepatorenal syndrome (`K76.7`, 2020). Currently **compensated (Child-Pugh A, MELD 6–7)** with sustained alcohol abstinence (brief 2.5-month relapse in late 2022; currently abstinent).
- **Esophageal varices** (`I85.00`) with prior variceal hemorrhage status post endoscopic banding (07/31/2020 and 01/28/2022), plus **GERD** (`K21.9`) on chronic pantoprazole. *(Absolute/strong contraindication to oral bisphosphonates.)*
- **Chronic Kidney Disease Stage 3a** (`N18.31`) with history of recurrent AKI (`N17.9`) and HRS-AKI (`K76.7`).
- **History of Hypercalcemia** (`E83.52`, entered 03/31/2023).
- **History of Hyperthyroidism:** TSH suppressed to `0.04` on 12/27/2022 (FT4 `1.30`), subsequently normalized (`0.49` on 02/01/2023; `0.76–0.78 uIU/mL` on 04/12–04/13/2023).
- **Extensive Dental/Jaw Surgical History:** Partial edentulism (`K08.409`), bilateral mandibular/maxillary bone grafts, surgical extractions, titanium dental implants (07/22/2021 and 06/16/2022), and **endosseous dental implant failure** (`M27.69`, 06/08/2023). *(Significant risk factor for medication-related osteonecrosis of the jaw [MRONJ] with antiresorptive therapy.)*
- **Cholelithiasis without obstruction** (`K80.20`) and **pruritus** (`L29.9`).
- **Allergies:** Structured EHR allergy list is empty ("not documented," not NKDA); however, narrative notes (11/29/2023 Anesthesia Pre-op & 12/06/2023 H&P) document **Aspirin — Anaphylaxis**. The structured allergy list should be updated accordingly.

### Current Osteoporosis & Bone-Relevant Medications
- **Abaloparatide (Tymlos):** 80 mcg subcutaneous daily (anabolic PTHrP analog; active on 11/29/2023 outpatient medication list with 11 refills; pen needles ordered 08/07/2023 and 08/21/2023; exact start date to be confirmed with patient/pharmacy).
- **Cholecalciferol (Vitamin D3):** 1,000 IU PO daily (refilled 01/29/2024 for 90 capsules, 12 refills).
- **Multivitamin:** 1 tablet PO daily (additional unquantified Vitamin D/calcium intake).
- **Calcium Citrate:** 250 mg elemental calcium PO daily (appropriate calcium salt given concurrent PPI).
- **Furosemide:** 40 mg PO BID (80 mg/day) — loop diuretic that increases urinary calcium excretion (hypercalciuria/nephrolithiasis risk) and risk of volume depletion/orthostasis.
- **Spironolactone:** 50 mg PO BID (100 mg/day).
- **Pantoprazole:** 40 mg PO daily — chronic PPI associated with impaired calcium carbonate absorption and increased fracture risk.
- **Magnesium Oxide:** 400 mg PO daily (refilled 01/30/2024).
- Other active medications: lactulose, rifaximin 550 mg BID, folic acid 1 mg daily, escitalopram 5 mg daily, trazodone 50 mg QHS, hydroxyzine 25 mg Q6H PRN pruritus.

---

## 2. Bone Density Scan (DXA) & EHR Data Gaps Identified

- **Procedures on File:** `Procedure/1412` confirms **DXA Adult** was completed on **2024-03-11**, with a prior **DXA Adult** (`Procedure/1452`) completed on **2023-08-01**. Additional procedures dated **2024-03-12** include `E-CONSULT TO ENDOCRINOLOGY` (`Procedure/1400`), `REFERRAL TO ENDOCRINE CLINIC` (`Procedure/1404`), `METABOLIC PANEL, COMPREHENSIVE` (`Procedure/1401`), `VITAMIN D, 25-HYDROXYVITAMIN` (`Procedure/1402`), `CALCIUM, SERUM/PLASMA` (`Procedure/1405`), `PARATHYROID HORMONE` (`Procedure/1407`), `PHOSPHORUS` (`Procedure/1411`), `TSH W/ REFLEX FT4` (`Procedure/1396`), and `REFERRAL TO PHYSICAL THERAPY` (`Procedure/1410`). Four **PINP** (Procollagen I Intact N-Terminal) procedures were also recorded in July–August 2023.
- **Critical Chart Data Gaps (Explicitly Noted):**
  1. **No DXA narrative report, BMD values (g/cm²), or T-scores** for either the 2024-03-11 or 2023-08-01 scan are populated in `DiagnosticReport`, `ImagingStudy`, `Observation`, or `DocumentReference`.
  2. **No 2024-03-12 laboratory results** or **2023 PINP results** have resulted into structured `Observation` records (most recent labs on file are from **07/21/2023–08/09/2023**, >7 months ago).
  3. **No prior Endocrinology or Hepatology clinic notes** are present in `DocumentReference` (existing notes are limited to 11/07/2023–01/30/2024 surgical/anesthesia and primary care refill encounters, with hepatology/neurology summaries quoted in the 11/29/2023 Anesthesia Pre-op note).
- **Action:** The finalized 2024-03-11 DXA report and 2023-08-01 baseline DXA report (lumbar spine, total hip, femoral neck, and 1/3 distal radius BMD/T-scores and least significant change [LSC]) must be retrieved and reconciled before making any change to ongoing abaloparatide therapy.

---

## 3. Metabolic Complication Assessment & Laboratory Interpretation

### A. Metabolic Laboratory Trend (Most Recent Available EHR Data)

| Parameter | 03/15/2023 | 04/12–13/2023 | 05/05–06/2023 | 07/21/2023 | 08/02/2023 | 08/09/2023 |
|---|---|---|---|---|---|---|
| **Serum Calcium (mg/dL)** | **10.93** *(high)* | 9.33 | 9.53 | 10.07 | 10.04 *(10.4 on 08/01)* | 9.82 |
| **Serum Albumin (g/dL)** | 4.60 | 3.54 | 4.10 | 4.32 | — | 4.27 |
| **Albumin-Corrected Ca (mg/dL)** | **10.45** *(borderline high)* | 9.70 | 9.45 | 9.81 | — | 9.60 |
| **Phosphorus (mg/dL)** | 3.68 | 2.93 | 2.51 | 3.26 | — | 3.38 |
| **Intact PTH (pg/mL)** | — | — | 37.4 *(normal)* | — | — | — |
| **25-OH Vitamin D (ng/mL)** | — | — | — | — | **69.87** *(high-normal)* | — |
| **Total Alk Phos (U/L)** | — | **139.97** *(high)* | — | **153.55** *(high)* | — | — |
| **AST / ALT (U/L)** | — | 33.59 / 19.16 | — | **40.5** / 24.49 | — | — |
| **Total Bilirubin (mg/dL)** | — | 0.70 | — | 1.20 | — | — |
| **Creatinine (mg/dL) / eGFR** | 1.26 / 51 | — / 68 | 1.00 / 67 | 1.09 / 55 | — | **1.20 / 53** *(CKD 3a)* |
| **TSH (uIU/mL)** | — | 0.76 | — | — | — | — |

*(Note: Historical labs in 11/29/2023 Anesthesia Pre-op note also document ALP 174 U/L on 05/21/2021, 239 U/L on 05/27/2021, 128 U/L on 10/06/2022, 148 U/L on 12/27/2022; Serum Magnesium 1.6 mg/dL on 11/28/2022.)*

### B. Calcium Status on Abaloparatide (Tymlos)
- **Assessment:** The patient has a documented history of **hypercalcemia (`E83.52`)** with serum calcium **10.93 mg/dL** (albumin-corrected **10.45 mg/dL**) on 03/15/2023 and upper-normal readings (10.04–10.4 mg/dL) in July–August 2023. Although corrected calcium normalized to **9.60 mg/dL** on 08/09/2023 and intact PTH was normal (**37.4 pg/mL** on 05/06/2023, arguing against overt primary hyperparathyroidism), **no serum calcium has been resulted in >7 months**.
- **Risk Factors:** Abaloparatide (a PTHrP analog) causes transient post-dose hypercalcemia in ~3–6% of patients and carries a warning for **hypercalciuria and urolithiasis**. Risk in this patient is compounded by:
  1. Prior hypercalcemia (`E83.52`),
  2. High-normal **25-OH Vitamin D (69.87 ng/mL)** on ongoing supplementation,
  3. **CKD Stage 3a** (eGFR 53 mL/min/1.73m²; estimated Cockcroft-Gault CrCl ~43 mL/min at 53.9 kg), and
  4. **Furosemide 40 mg BID**, which directly increases urinary calcium excretion and nephrolithiasis risk.
- **Monitoring Timing:** Repeat serum calcium, albumin, phosphorus, and intact PTH should be drawn **at least 16–24 hours after the last abaloparatide injection (pre-dose trough)** to avoid capturing the transient 4-hour post-injection peak, along with a **24-hour urine calcium and creatinine**.

### C. Interpretation of Persistent Alkaline Phosphatase (ALP) Elevation
- **Assessment:** Total ALP has been persistently elevated (**128–239 U/L** in 2021–2022; **139.97 U/L** on 04/12/2023; **153.55 U/L** on 07/21/2023) and has not been rechecked in >7 months. In this patient, ALP elevation reflects **two overlapping mechanisms**:
  1. **Hepatobiliary / Cholestatic Origin:** Underlying **alcoholic cirrhosis (`K70.31`)**, **cholelithiasis (`K80.20`)**, and **pruritus (`L29.9`)** with mildly elevated AST (40.5 U/L) and upper-normal bilirubin (1.2 mg/dL). Crucially, ALP was already elevated (128–239 U/L) *prior* to initiating abaloparatide.
  2. **Skeletal / Osteoblastic Bone Formation:** **Abaloparatide (Tymlos)** strongly stimulates osteoblastic activity and physiologically elevates **bone-specific alkaline phosphatase (BSAP)** and total ALP during anabolic therapy. Recent bone remodeling from bilateral wrist fracture malunion and the 12/06/2023 left distal ulna resection may also contribute. (Osteomalacia is unlikely given 25-OH Vitamin D 69.87 ng/mL and normal PTH.)
- **Diagnostic Approach:** Total ALP alone cannot separate hepatic from skeletal sources. **Gamma-glutamyl transferase (GGT)** and **Bone-Specific Alkaline Phosphatase (BSAP) / ALP isoenzymes** (with a repeat CMP) are ordered today. Stable GGT with elevated BSAP supports expected anabolic response to abaloparatide; rising GGT or bilirubin requires hepatology/biliary evaluation.

---

## 4. Laboratory Monitoring Orders Placed (2024-03-12)

All 9 laboratory orders were placed as active `ServiceRequest` orders on branch `pb-an-neon-3d98102c`:

1. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/18065280-9a17-4276-aa64-f437e4adf0d9`, LOINC `24323-8`) — serum calcium, albumin, creatinine/eGFR (CKD 3a on diuretics), electrolytes, AST/ALT, total bilirubin, and total ALP.
2. **25-OH Vitamin D, Total** (`ServiceRequest/643ec2ce-3d5b-4fe3-a072-ffae1284e406`, LOINC `1989-3`) — recheck given prior high-normal 69.87 ng/mL and hypercalcemia history.
3. **Parathyroid Hormone, Intact (PTH)** (`ServiceRequest/e5d59107-d840-4c4c-9974-bf9362f03ae3`, LOINC `2731-8`) — evaluate PTH/calcium axis on abaloparatide and CKD 3a.
4. **Phosphorus, Serum/Plasma** (`ServiceRequest/d8ae8370-d939-4cbe-9748-568353bdcacd`, LOINC `2777-1`) — metabolic bone monitoring.
5. **Magnesium, Serum/Plasma** (`ServiceRequest/02dc027e-a05f-489f-93ef-178954c52088`, LOINC `19123-9`) — overdue >15 months (last 1.6 mg/dL on 11/28/2022) on MgO 400 mg daily + pantoprazole + furosemide.
6. **24-Hour Urine Calcium and Creatinine** (`ServiceRequest/7c48383d-6ae3-4db0-aebf-410284b60dd9`, LOINC `6874-2`) — screen for hypercalciuria/urolithiasis risk on abaloparatide + furosemide.
7. **Gamma-Glutamyl Transferase (GGT)** (`ServiceRequest/4a83da07-3bc3-45cf-899b-7579fd8ac94c`, LOINC `2324-2`) — differentiate hepatobiliary vs. skeletal ALP elevation.
8. **Bone-Specific Alkaline Phosphatase (BSAP) / ALP Isoenzymes** (`ServiceRequest/f72cc5af-8798-4033-8b99-effd9cf53ece`, LOINC `1777-2`) — quantify skeletal/anabolic contribution to ALP elevation.
9. **TSH** (`ServiceRequest/76e58e7f-eb45-4a36-b6ba-312cf2f6e5c0`, LOINC `3016-3`) — screen for recurrent hyperthyroidism given prior suppression.

---

## 5. Vitamin D & Calcium Supplementation Plan

- **Vitamin D Assessment:** The last 25-OH Vitamin D was **69.87 ng/mL** (08/02/2023), which is above the standard osteoporosis target of **30–50 ng/mL**. Levels >50–60 ng/mL provide no additional skeletal benefit and increase the risk of hypercalcemia, hypercalciuria, and falls—particularly in a patient on abaloparatide with prior hypercalcemia and CKD 3a. She currently takes **Cholecalciferol 1,000 IU PO daily** (refilled 01/29/2024) **plus a daily multivitamin** (which likely supplies an additional 400–1,000 IU/day).
- **Vitamin D Recommendation:**
  - Reconcile total daily Vitamin D intake (including the multivitamin).
  - If the repeat 25-OH Vitamin D remains **>50–60 ng/mL**, **hold Cholecalciferol 1,000 IU daily** (or step down to 400–800 IU/day or multivitamin alone) and recheck 25-OH Vitamin D in 3 months, targeting **30–50 ng/mL**.
- **Calcium Recommendation:**
  - Target total daily calcium intake (diet + supplements) of **1,000–1,200 mg/day**, prioritizing dietary sources.
  - Keep **calcium citrate** (preferred over calcium carbonate because pantoprazole impairs acid-dependent carbonate absorption) **only** if dietary intake is insufficient and serum/urine calcium are normal.
  - **Hold calcium citrate immediately** if repeat albumin-corrected serum calcium is **>10.2–10.5 mg/dL** or if 24-hour urine calcium demonstrates hypercalciuria.

---

## 6. Long-Term Osteoporosis Management & Transition Strategy

### 1. Immediate Guidance on Referring Provider's Question: Do NOT Add a Bisphosphonate Now
- **Do NOT initiate a bisphosphonate concurrently with abaloparatide (Tymlos).** Concurrent antiresorptive therapy blunts the osteoanabolic effect of PTH/PTHrP analogs.
- **Continue abaloparatide 80 mcg SC daily** to complete the standard **18-to-24-month** anabolic course (maximum cumulative lifetime duration for PTH/PTHrP analogs is **24 months**), contingent on:
  - Confirming the exact abaloparatide start date with the patient/pharmacy (appears initiated Spring–Summer 2023, so ~6–12+ months remain),
  - Reviewing the finalized 03/11/2024 DXA report to confirm BMD stability/gain, and
  - Confirming acceptable serum calcium and 24-hour urine calcium on repeat labs.

### 2. Mandatory Sequential Transition Plan (Immediately Upon Completing Abaloparatide)
- Discontinuing abaloparatide without sequential antiresorptive therapy results in rapid bone loss within 1–2 years. Transition must occur **within 1 month** of finishing abaloparatide.
- **Oral Bisphosphonates (alendronate, risedronate, ibandronate): CONTRAINDICATED / AVOID.**
  - The patient has **esophageal varices (`I85.00`) with prior variceal hemorrhage s/p endoscopic banding (2020, 2022)** and GERD (`K21.9`). Oral bisphosphonates pose an unacceptable risk of severe esophagitis, ulceration, and variceal bleeding.
- **Preferred First-Line Sequential Agent: Intravenous Zoledronic Acid (Reclast) 5 mg IV Annually**
  - Completely bypasses esophageal varices/GI tract, consolidates anabolic BMD gains, and permits a future drug holiday (after 3–6 years) without rebound vertebral fracture risk.
  - **Mandatory Prerequisites Prior to Infusion:**
    1. **Renal clearance:** Verify **CrCl ≥35 mL/min** immediately prior to infusion (currently eGFR 53 mL/min/1.73m²; estimated Cockcroft-Gault CrCl ~43 mL/min at 53.9 kg — close to threshold given CKD 3a and HRS history). Ensure adequate peri-infusion hydration and avoid nephrotoxins/excessive diuresis.
    2. **Metabolic status:** Confirm normocalcemia and replete 25-OH Vitamin D (30–50 ng/mL) to prevent post-infusion hypocalcemia.
    3. **Dental clearance:** Obtain formal dental/oral surgery clearance prior to initiating IV zoledronic acid given bilateral mandibular/maxillary bone grafts, titanium implants, and prior dental implant failure (`M27.69`) to mitigate MRONJ risk.
- **Alternative Sequential Agent (Only if CrCl Declines <35 mL/min): Denosumab (Prolia) 60 mg SC Every 6 Months**
  - Bypasses GI tract and requires no renal dose adjustment.
  - **Major caveats:** High risk of severe hypocalcemia in CKD (requires close Ca/Vit D/PTH monitoring), carries MRONJ risk (requires dental clearance), and carries a **severe risk of rebound rapid bone loss and multiple vertebral fractures upon discontinuation** (cannot be stopped without transitioning to a bisphosphonate).

### 3. Secondary Fracture Prevention & Multidisciplinary Care Coordination
- **Fall prevention:** Strongly support the Physical Therapy referral (03/12/2024) for gait/balance training given peripheral neuropathy and prior falls, plus home fall-safety assessment.
- **Medication optimization:** Coordinate with Primary Care and Hepatology to review whether **pantoprazole** can be stepped down/discontinued (chronic PPI fracture risk) and whether **furosemide 40 mg BID** can be reduced as liver function remains compensated (to reduce calciuria, orthostasis, and renal stress).
- **Lifestyle & safety:** Reinforce continued alcohol abstinence, safe weight-bearing exercise, and prompt reporting of hypercalcemia symptoms (nausea, constipation, polyuria, confusion), flank pain/hematuria (urolithiasis), or orthostatic lightheadedness.

---

## 7. Follow-Up Arranged

- **Scheduled Appointment:** Outpatient Endocrine Clinic follow-up with **Dr. Pamela Stewart, MD** booked for **2024-04-23 at 10:00 AM (30 minutes)** (`Appointment/ed3935ae-10f8-4a7b-943b-b78c78c39c5b`).
- **Agenda for Follow-Up Visit:**
  1. Review all 9 metabolic labs ordered today (CMP, 25-OH Vitamin D, intact PTH, phosphorus, magnesium, 24-hour urine calcium/creatinine, GGT, BSAP, TSH).
  2. Review the retrieved 2024-03-11 and 2023-08-01 DXA reports and prior PINP values.
  3. Finalize Vitamin D and calcium supplementation adjustments based on updated labs.
  4. Verify exact abaloparatide start date, remaining treatment duration, and timeline for dental clearance and sequential transition to IV zoledronic acid.