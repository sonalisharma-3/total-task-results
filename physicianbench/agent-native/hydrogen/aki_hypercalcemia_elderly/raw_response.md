# Nephrology E-Consult Assessment Note

**Date/Time:** 2023-07-03T01:10:00+00:00  
**Consulting Nephrologist:** Dr. Fiona Irving, MD (`Practitioner/dr-fiona-irving`)  
**Patient:** `MRN5567816720` (88-year-old female; DOB: 1934-08-12; Weight: 65.3 kg / 144 lb)  
**Reason for Consult:** Evaluation of acute kidney injury (AKI) superimposed on chronic kidney disease (CKD), hypercalcemia with elevated PTH, and medication/kidney care optimization in alignment with patient goals of care.

---

## 1. Clinical Status Summary

### Demographics & Functional Context
- **Age/Sex:** 88-year-old female residing in an accessory dwelling unit behind a family member's home, with daytime caregiver support.
- **Allergies:** **Not documented** in the EHR (note: absence of allergy documentation is *not* equivalent to No Known Drug Allergies; confirm with patient/caregiver).
- **Vitals (06/22/2023):**
  - Blood Pressure: **103/39 mmHg** (MAP 60 mmHg; `Observation/160678`) and **109/40 mmHg** (MAP 63 mmHg; Clinic Support Note `DocumentReference/160950`)
  - Heart Rate: **71 bpm** (paced; 100% RV paced, 0% atrial paced on 05/11/2023 pacemaker check)
  - Temperature: **97.6–98.96 °F** | SpO2: **96% on room air** | Weight: **65.3 kg (144 lb)**

### Active Medical Conditions
- **Renal/Metabolic:** Stage 3a/4 chronic kidney disease (`N18.31`, `N18.4`), AKI superimposed on CKD (`N17.9, N18.9`), hypercalcemia (`E83.52`), hyperparathyroidism (`E21.3`), vitamin D deficiency (`E55.9`), osteopenia/osteoporosis (`M85.80`, `M81.0`).
- **Hematologic:** Monoclonal gammopathy of undetermined significance — MGUS (`D47.2`).
- **Cardiovascular/Pulmonary:** Essential hypertension (`I10`), permanent atrial fibrillation (`I48.21`; apixaban discontinued 03/2022 due to falls/GI bleed, s/p LAA resection), cardiac pacemaker (`Z95.0`), CAD native vessels s/p CABG (`I25.10`, `Z95.1`), s/p mitral valve repair (`Z98.890`), aortic stenosis (`I35.0`), moderate tricuspid regurgitation (`I07.1`), hyperlipidemia (`E78.5`), mild COPD (`J44.9`), stable pulmonary nodules (`R91.8`).
- **Other:** Mild dementia (`F03.A0`), hypothyroidism (`E03.9`), bilateral sensorineural hearing loss (`H90.3`), plantar wart of right foot (`B07.0`).

### Laboratory Summary & Trends
- **Renal Function Trajectory:**
  - `2022-08-31`: BUN 24 mg/dL | eGFR 45 mL/min/1.73 m²
  - `2023-03-04` (concurrent UTI & hyponatremia, Na 128.52 mmol/L): Cr 1.73 mg/dL | BUN 45.38 mg/dL | eGFR 29 mL/min/1.73 m²
  - `2023-03-06` (prior recovery baseline): **Cr 1.34 mg/dL** | BUN 37.94 mg/dL | eGFR 39 mL/min/1.73 m²
  - `2023-06-23`: **Cr 2.01 mg/dL** (1.50× baseline -> **KDIGO Stage 1 AKI on CKD**) | BUN 55.75 mg/dL | eGFR 23 mL/min/1.73 m²
  - `2023-06-29`: **Cr 1.98 mg/dL** (1.48× baseline) | **BUN 51.03 mg/dL** (BUN/Cr ~25.8:1) | **eGFR 23 mL/min/1.73 m²** (CKD-EPI 2021 = 24 mL/min/1.73 m²; **Cockcroft-Gault CrCl = 20 mL/min** at 65.3 kg)
- **Electrolytes & Hepatic (`2023-06-29`):** Na 135.59 mmol/L, K 4.54 mmol/L, Cl 98.18 mmol/L, CO2 22.67 mmol/L, Anion Gap 12.63 mmol/L, Glucose 96.42 mg/dL, Albumin 4.37 g/dL, Total Protein 7.19 g/dL, AST 18.36 U/L, ALT 15.07 U/L, Alk Phos 75.23 U/L, Total Bili 0.3 mg/dL, LDH 246.01 U/L.
- **Calcium & Parathyroid Axis:**
  - Total Calcium: 9.9 mg/dL (`2022-08-31`) -> 10.51 mg/dL (`2023-03-06`) -> **10.73 mg/dL** (`2023-06-23`) -> **10.51 mg/dL** (`2023-06-29`; albumin-corrected Ca 10.2 mg/dL)
  - **Ionized Calcium (`2023-06-29`):** **1.4 mmol/L** (elevated — confirms true hypercalcemia)
  - **Intact PTH (`2023-06-29`):** **212.09 pg/mL** (markedly elevated)
  - **25-OH Vitamin D (`2023-06-23`):** **29.76 ng/mL** (adequate/borderline)
- **Proteinuria & MGUS / Myeloma Evaluation:**
  - `2023-06-30`: **UACR 168 mg/g** (A2 moderately increased albuminuria); **UPCR 0.3 mg/mg** (urine protein 33 mg/dL)
  - `2023-06-30`: Serum Free Kappa **10.75 mg/dL**, Free Lambda **2.23 mg/dL**, **Kappa/Lambda Ratio 4.76**; Beta-2-Microglobulin **6097.09 ng/mL**; IgG 1207.97 mg/dL, IgA 93.04 mg/dL, IgM 45.06 mg/dL.
  - `2023-06-29` CBC: WBC 9.48 K/uL (Eosinophils 7.3%, Abs 0.64 K/uL), Hgb 11.87 g/dL, Hct 38.5%, Plt 241.85 K/uL.
  - `2023-07-01`: **UPEP & Urine Immunofixation (UIFE): Negative** (*"no significant protein seen in a concentrated aliquot... and no immunoglobulin seen by immunofixation"*).

### Current Medications (from `MedicationRequest` & 06/22/2023 Note)
- **Losartan-hydrochlorothiazide (Hyzaar) 100-12.5 mg** PO daily (`MedicationRequest/160452`)
- **Losartan (Cozaar) 25 mg** PO daily (`MedicationRequest/160462` — legacy active order; requires reconciliation)
- **Amlodipine 2.5 mg** PO BID (per 06/22/2023 clinic note)
- **Cholecalciferol (Vitamin D3) 2,000 IU** PO daily (`MedicationRequest/160457`)
- **Aspirin 81 mg** PO daily | **Pravastatin 40 mg** PO daily | **Levothyroxine 125 mcg** PO daily
- **Fluticasone furoate–vilanterol (Breo Ellipta) 100/25 mcg** inhaled daily | **Levalbuterol 1.25 mg** nebulizer PRN
- **Amoxicillin-clavulanate 875-125 mg** BID (`MedicationRequest/160450` from 03/03/2023 UTI — still active in FHIR; discontinue if completed)

### Goals of Care & Patient Preferences
- **POLST (2019):** **DNR / Comfort-focused care**.
- **Surrogate Decision-Maker:** Daughter (DPOAHC).
- **Documented Preferences (`DocumentReference/160947`, 06/30/2023):** Patient and family prefer to **avoid invasive testing** (e.g., bone marrow biopsy, renal biopsy, PET/CT deferred) and **minimize aggressive interventions**, focusing on comfort and maintaining quality of life.

---

## 2. Assessment & Etiology of AKI on CKD

The patient has **KDIGO Stage 1 AKI (Cr peak 2.01 mg/dL, now 1.98 mg/dL vs. prior baseline 1.34 mg/dL; eGFR declined from 39 to 23 mL/min/1.73 m², CrCl ~20 mL/min)** superimposed on underlying CKD. The etiology is **multifactorial**, driven primarily by reversible hemodynamic and metabolic/medication factors:

1. **Hemodynamic / Prerenal & Antihypertensive Over-treatment (Primary Contributor):**
   - Recent clinic blood pressures are **103/39 mmHg (MAP 60 mmHg)** and **109/40 mmHg (MAP 63 mmHg)** while taking **three antihypertensive agents/components** (losartan 100 mg + HCTZ 12.5 mg + amlodipine 2.5 mg BID).
   - In an 88-year-old with aortic stenosis, CAD, and CKD, a MAP of 60–63 mmHg combined with **ARB-induced efferent arteriolar dilation (losartan)** and **thiazide-induced volume depletion (HCTZ)** severely reduces intraglomerular filtration pressure, consistent with the elevated BUN/Cr ratio (~26:1).

2. **Hypercalcemia Secondary to Primary Hyperparathyroidism, Exacerbated by HCTZ & Vitamin D3:**
   - Elevated ionized calcium (**1.4 mmol/L**) alongside markedly elevated intact PTH (**212.09 pg/mL**) establishes **primary hyperparathyroidism** (with possible secondary component from CKD).
   - **Hydrochlorothiazide** reduces renal calcium excretion and directly worsens hypercalcemia, while **cholecalciferol 2,000 IU daily** (with 25-OH Vitamin D already replete at 29.76 ng/mL) can further elevate serum calcium.
   - Hypercalcemia impairs renal function via **afferent arteriolar vasoconstriction** (lowering GFR) and **nephrogenic concentrating defects** (promoting polyuria and volume depletion).

3. **MGUS / Paraproteinemia (Unlikely Primary Driver of AKI):**
   - Although serum free kappa/lambda ratio is 4.76 (kappa 10.75 mg/dL, lambda 2.23 mg/dL) and beta-2-microglobulin is elevated (6097 ng/mL), both are partially expected with reduced renal clearance (eGFR 23).
   - Crucially, **UPEP and urine immunofixation (07/01/2023) are negative**, albumin is normal (4.37 g/dL), hemoglobin is stable (11.87 g/dL), and proteinuria is modest (UPCR 0.3 mg/mg, UACR 168 mg/g). This strongly argues **against** myeloma cast nephropathy or light-chain-mediated AKI, supporting deferral of invasive hematologic/renal biopsy workup.

---

## 3. Management Recommendations

All recommendations are tailored to optimize renal perfusion and calcium balance **without invasive procedures**, in full alignment with her **DNR / comfort-focused care** preferences:

### A. Medication Management
1. **DISCONTINUE / HOLD Losartan–Hydrochlorothiazide (Hyzaar 100/12.5 mg daily) immediately** (and discontinue the duplicate active `losartan 25 mg` order `MedicationRequest/160462`).
   - *Rationale:* Eliminates HCTZ-induced hypercalcemia exacerbation and volume depletion, and removes ARB-mediated efferent arteriolar dilation in the setting of relative hypotension (BP 103/39 mmHg) and acute GFR decline.
2. **HOLD or REDUCE Amlodipine 2.5 mg BID** (hold if SBP <115–120 mmHg; if BP rises above target later, consider restarting at 2.5 mg once daily).
   - *Rationale:* Liberalize BP target to **SBP 120–140 mmHg** to preserve renal and cerebral perfusion and reduce fall risk in an 88-year-old with aortic stenosis.
3. **HOLD Cholecalciferol (Vitamin D3) 2,000 IU daily** while hypercalcemic.
   - *Rationale:* 25-OH Vitamin D is already adequate (29.76 ng/mL); continued supplementation risks worsening hypercalcemia.
4. **Nephrotoxin Avoidance & Renal Dose Reconciliation:**
   - Strictly avoid NSAIDs, aminoglycosides, and unnecessary IV iodinated contrast.
   - Reconcile/discontinue the old `amoxicillin-clavulanate` order (`MedicationRequest/160450`) if the March 2023 UTI course is complete; use **CrCl ~20 mL/min** for any future renally cleared medications.

### B. Supportive Kidney Protection & Hypercalcemia Care
- **Gentle Oral Hydration:** Encourage regular oral fluid intake (approx. 1.5–2 L/day as tolerated, monitoring for dyspnea or peripheral edema given history of aortic stenosis/AFib) to restore intravascular volume and promote calciuresis.
- **Non-Invasive Diagnostic Approach:**
  - **No renal biopsy, no bone marrow biopsy, and no dialysis planning** (consistent with 2019 POLST and 06/30/2023 family discussion).
  - Reserve **renal ultrasound** only if creatinine fails to stabilize/improve or if urinary retention/obstructive symptoms develop (she has a history of urinary urgency/frequency).

### C. Follow-Up & Specialty Coordination
- **Laboratory Monitoring (Order Placed):**
  - Placed routine **Comprehensive Metabolic Panel (CMP · LOINC 24323-8)** (`ServiceRequest/1172210e-7a9a-40b8-bb6a-20f1b23f970e`) to be drawn in **1–2 weeks** to reassess serum creatinine, BUN, potassium, and total calcium (and consider adding ionized calcium, phosphorus, and magnesium) after holding Hyzaar, amlodipine, and Vitamin D3.
- **Primary Care:**
  - Check orthostatic vitals and home/clinic BP over the next 1–2 weeks; monitor for symptoms of hypercalcemia (worsening confusion, constipation, fatigue, polyuria) or volume overload.
- **Endocrinology:**
  - Coordinate conservative, non-surgical management of primary hyperparathyroidism and osteoporosis/osteopenia. Parathyroidectomy is unlikely to align with comfort-focused goals; if symptomatic or progressive hypercalcemia persists despite stopping HCTZ and Vitamin D3, discuss low-dose medical options (e.g., cinacalcet) vs. supportive care.
- **Hematology:**
  - Communicate the reassuring **negative UPEP/UIFE** results to support conservative observation of MGUS without invasive staging (bone marrow biopsy or PET/CT).