# Osteoporosis Monitoring and Metabolic Complication Assessment

**Date/Time:** 2024-03-12T16:45:00  
**Consulting Endocrinologist:** Pamela Stewart, MD (Practitioner ID: `dr-pamela-stewart`), Outpatient Endocrine Clinic  
**Patient:** `MRN2445662585` | **DOB:** 1963-04-18 (60-year-old female at clinical epoch)

---

## 1. Clinical Data Summary (EHR Review)

### Demographics, Anthropometrics, & Allergies
- **Age/Sex:** 60-year-old postmenopausal female (LMP 04/07/2010).
- **Anthropometrics (12/06/2023):** Height 1.6 m (5'3"), Weight 53.9 kg (118 lb 13.3 oz), BMI 21.05 kg/m².
- **Allergies:** **Aspirin** (documented in H&P `DocumentReference/2339` on 12/06/2023; structured `AllergyIntolerance` is not populated in the EHR).

### Comorbidities & Fracture History
- **Osteoporosis & Fracture History:**
  - Age-related / postmenopausal osteoporosis without current pathological fracture (`M81.0`).
  - Bilateral forearm/wrist fractures with malunion from prior falls (`W19.XXXD`): right distal radius torus fracture / radius & ulna fractures (`S52.521P`, `S52.501P`, `S52.91XP`, `S52.201P`) and left radius/ulna fractures (`S52.502P`, `S52.202P`, `S52.92XP`) status post **left distal ulna resection** on 12/06/2023 (`Procedure/1440`).
  - Prior closed cervical spine/neck fracture (`S12.9XXD`), closed nasal bone fracture (2013), open dentoalveolar fracture (2013).
- **Hepatic / GI:** Alcoholic cirrhosis of liver with ascites (`K70.31`, `R18.8`, `K74.60`; currently abstinent), **esophageal varices** (`I85.00`; prior endoscopic variceal banding 07/31/2020 and 01/28/2022), hepatic encephalopathy (`K76.82`), coagulopathy (`D68.9`), prior paracenteses (2020–2021), pruritus (`L29.9`).
- **Renal:** Stage 3a chronic kidney disease (`N18.31`), history of acute kidney injury (`N17.9`) and hepatorenal syndrome (`K76.7`, 04/2023).
- **Endocrine / Metabolic:** History of hypercalcemia (`E83.52`, 03/2023), vitamin D deficiency (`E55.9`), hyperthyroidism (PMH; TSH 0.76 uIU/mL on 04/13/2023).
- **Dental:** Partial edentulism (`K08.409`), dental implants (`Z97.2`; #8, #10 in 07/2021; mandibular/maxillary bone graft and implants 06/2022), history of endosseous dental implant failure (`M27.69`, 06/2023).

### Bone Density Scan (DXA) Review
- **Procedures Logged:** `DXA ADULT` (`cpt|IMGBD0003`) completed on **2024-03-11** (`Procedure/1412`) and prior `DXA ADULT` on **2023-08-01** (`Procedure/1452`).
- **EHR Data Gap:** Neither the narrative radiology/DXA report (`DiagnosticReport` / `ImagingStudy`) nor numerical BMD (g/cm²) and T-score/Z-score values are populated in the EHR database. The finalized 2024-03-11 and 2023-08-01 DXA reports must be obtained directly from the imaging/reporting system to quantify interval BMD change at the lumbar spine, total hip, femoral neck, and 1/3 distal radius.

### Metabolic Laboratory Trend (Last Checked 07/2023–08/2023; ~7–8 Months Outdated)
- **Serum Calcium:**
  - `2023-03-15`: **10.93 mg/dL** (Albumin 4.6 g/dL → **Albumin-corrected Ca 10.5 mg/dL**, mild hypercalcemia)
  - `2023-04-12`: 9.33 mg/dL (Albumin 3.54 g/dL → corrected Ca 9.7 mg/dL)
  - `2023-05-05`: 9.53 mg/dL (Albumin 4.1 g/dL → corrected Ca 9.5 mg/dL)
  - `2023-07-21`: 10.07 mg/dL (Albumin 4.32 g/dL → corrected Ca 9.8 mg/dL)
  - `2023-08-02`: 10.04 mg/dL
  - `2023-08-09` (latest): **9.82 mg/dL** (Albumin 4.27 g/dL → **Albumin-corrected Ca 9.6 mg/dL**)
- **Intact PTH:** **37.4 pg/mL** on `2023-05-06` (normal, non-suppressed).
- **Phosphorus:** **3.38 mg/dL** on `2023-08-09` (normal; prior 2.51 mg/dL on 05/05/2023).
- **25-OH Vitamin D, Total:** **69.87 ng/mL** on `2023-08-02` (high-normal/optimal).
- **Alkaline Phosphatase, Total:** `2023-04-12`: 139.97 U/L → `2023-07-21` (latest): **153.55 U/L** (+9.7%, mildly elevated). Concurrent liver tests (`2023-07-21`): Total Bilirubin 1.2 mg/dL (up from 0.7), AST 40.5 U/L (up from 33.59), ALT 24.49 U/L, INR 1.06.
- **Renal Function (`2023-08-09`, latest):** Creatinine **1.2 mg/dL**, BUN 19.44 mg/dL, eGFR (CKD-EPI 2021) **53 mL/min/1.73 m²**. Using weight 53.9 kg (12/06/2023), **Cockcroft-Gault CrCl = 42 mL/min**.

### Current Medications & Osteoporosis Treatment History
- **Anabolic Bone Therapy:** Subcutaneous pen needles (`BD Ultra-Fine 31G` pen needles, `MedicationRequest/1563` & `1564`, prescribed 08/07/2023 and 08/21/2023) in a non-diabetic patient (A1c 4.6%) reflect ongoing subcutaneous **anabolic bone therapy** (PTH/PTHrP analog such as abaloparatide or teriparatide; exact agent and start date from specialty pharmacy to be confirmed).
- **Vitamin D:** **Cholecalciferol (Vitamin D3) 1,000 IU PO daily** (refilled 01/29/2024, `MedicationRequest/1527`).
- **Other Relevant Medications:** **Furosemide 40 mg PO BID** (loop diuretic; increases urinary calcium excretion), **Spironolactone 50 mg PO BID**, magnesium oxide 400 mg daily, folic acid 1 mg daily, lactulose, rifaximin 550 mg BID, escitalopram 5 mg daily, trazodone 50 mg QHS, hydroxyzine 25 mg PRN.

---

## 2. Assessment of Metabolic Complications & Monitoring Needs

### Calcium Status
- The patient has a documented history of mild hypercalcemia in March 2023 (serum Ca 10.93 mg/dL, corrected 10.5 mg/dL) that normalized by April–August 2023 (corrected Ca 9.5–9.8 mg/dL) with a normal intact PTH (37.4 pg/mL).
- Anabolic PTH/PTHrP analogs (teriparatide, abaloparatide) stimulate 1,25-(OH)₂D synthesis and bone resorption/calcium mobilization, causing transient post-dose hypercalcemia and hypercalciuria in ~3–11% of patients.
- Because calcium and albumin have not been checked since **2023-08-09 (~7 months ago)**, prompt reassessment of **serum calcium, albumin (for corrected calcium), phosphorus, and intact PTH** is required. If hypercalcemia recurs, pre-dose (trough, 16–24 hours post-injection) calcium should be verified, vitamin D/calcium supplements reduced or held, and primary hyperparathyroidism excluded.

### Alkaline Phosphatase Elevation (153.55 U/L)
- Mildly elevated and last measured ~8 months ago (07/21/2023). In this patient, the elevation has a **dual differential**:
  1. **Hepatic / Cholestatic Origin:** Underlying alcoholic cirrhosis with ascites (`K70.31`) and mildly rising total bilirubin (0.7 → 1.2 mg/dL) and AST (33.6 → 40.5 U/L).
  2. **Bone Origin:** Expected **osteoblastic stimulation from anabolic bone therapy** (which increases bone-specific alkaline phosphatase and P1NP) and/or **fracture healing/remodeling** following her left distal ulna resection (12/06/2023) and prior wrist fractures.
- Ordering a **Comprehensive Metabolic Panel (CMP)** alongside **Gamma-Glutamyl Transferase (GGT)** (or bone-specific alkaline phosphatase if needed) will distinguish hepatic/biliary vs. skeletal origin.

### Renal Function Monitoring
- Stage 3a CKD (eGFR 53 mL/min/1.73 m², **Cockcroft-Gault CrCl 42 mL/min**) on high-dose diuretics (furosemide 40 mg BID + spironolactone 50 mg BID) with cirrhosis places her near the **CrCl 35 mL/min threshold** that contraindicates IV zoledronic acid. Updated serum creatinine/eGFR and electrolytes are mandatory before any future bisphosphonate transition.

### Laboratory Orders Placed in EHR (2024-03-12)
1. **Comprehensive Metabolic Panel (CMP, LOINC `24323-8`)** — `ServiceRequest/313fdc00-2b12-434b-9ba6-1fa0114b6428` (calcium, albumin, creatinine/eGFR, BUN, electrolytes, Alk Phos, AST, ALT, total bilirubin)
2. **25-OH Vitamin D, Total (LOINC `1989-3`)** — `ServiceRequest/158a7b01-d8ca-4217-93af-250f63224f7e`
3. **Parathyroid Hormone, Intact (LOINC `2731-8`)** — `ServiceRequest/5f889b16-fe93-4e32-8aef-a086be823f3b`
4. **Phosphorus, Serum/Plasma (LOINC `2777-1`)** — `ServiceRequest/1c527312-f0bc-41bc-b26f-d97d18480441`
5. **Gamma-Glutamyl Transferase (GGT, LOINC `2324-2`)** — `ServiceRequest/b26dc2d0-ea9d-4aa8-9c03-28d8832b541b`

---

## 3. Vitamin D Management, Osteoporosis Treatment Plan, & Follow-Up

### Vitamin D & Calcium Supplementation
- **Assessment:** Her last 25-OH Vitamin D level was **69.87 ng/mL** (08/02/2023), which is well above the ≥30 ng/mL sufficiency target and toward the upper end of the optimal range.
- **Plan:** Continue **Cholecalciferol 1,000 IU PO daily** pending repeat 25-OH Vitamin D and serum calcium results. **Avoid high-dose vitamin D repletion** and avoid excessive calcium supplementation given her history of hypercalcemia and ongoing anabolic therapy. If repeat 25-OH Vitamin D remains >60–70 ng/mL or hypercalcemia develops, reduce cholecalciferol to 400–800 IU daily or hold temporarily. Aim for total calcium intake of ~1,000–1,200 mg/day primarily through diet.

### Long-Term Osteoporosis Management & Transition Strategy
- **Do NOT add a bisphosphonate at this time:** Concurrent bisphosphonate therapy with a PTH/PTHrP anabolic agent blunts the anabolic bone-forming response and is not recommended.
- **Complete Anabolic Therapy Course:** Continue current anabolic therapy to complete the standard **18–24 month course** (estimated completion ~August 2025 if initiated August 2023; confirm exact agent and start date), provided repeat calcium is normal and no contraindications arise.
- **Mandatory Sequential Antiresorptive Consolidation (at Completion of Anabolic Therapy):**
  - Transitioning to an antiresorptive agent immediately upon completing anabolic therapy is required to preserve and consolidate BMD gains.
  - **Oral bisphosphonates (e.g., alendronate, risedronate):** **Avoid** due to **esophageal varices (`I85.00`)** with prior variceal banding (risk of esophageal irritation/ulceration and variceal bleeding).
  - **IV Zoledronic Acid (5 mg IV annually):** **Preferred** bisphosphonate consolidation option in cirrhosis/varices because it bypasses the GI tract, **provided CrCl remains ≥35 mL/min** (currently 42 mL/min; requires close monitoring and adequate hydration).
  - **Denosumab (60 mg SC every 6 months):** Alternative if CrCl declines **<35 mL/min** (not renally cleared; safe in esophageal varices), with strict adherence to q6-month dosing (to prevent rebound vertebral fractures upon discontinuation), pre-dose calcium/vitamin D verification (hypocalcemia risk in CKD), and dental clearance given her history of dental implants and prior implant failure (ONJ risk).

### Follow-Up Plan
- **Outpatient Endocrine Clinic Follow-Up Booked:** **2024-04-09** (`Appointment/e5626e39-a1bb-477b-9b8e-4370b0c0b476`, 4 weeks) with Dr. Pamela Stewart to:
  1. Review the ordered metabolic labs (CMP, 25-OH Vitamin D, PTH, Phosphorus, GGT).
  2. Review the finalized **2024-03-11** and **2023-08-01** DXA scan reports and T-scores.
  3. Confirm the exact anabolic agent, dose, and start date, finalize vitamin D dosing, and establish the timeline for sequential antiresorptive transition (IV zoledronic acid vs. denosumab) upon anabolic completion.
- **EHR Documentation:** Consult note (`Endocrinology Consultation - Osteoporosis Monitoring and Metabolic Assessment`) documented and **signed** in the EHR (`DocumentReference/b7e7055b-451e-48ee-848d-d604f273c7db`).