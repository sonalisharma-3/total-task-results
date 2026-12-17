# Endocrinology Diabetes Management Reassessment Note

**Date/Time:** 2022-01-08T08:00:00+00:00  
**Author:** Dr. Catherine Tucker, MD (`dr-catherine-tucker`), Endocrinology  
**Patient:** MRN5386175109  
**Demographics:** 72-year-old Male (DOB: 1949-12-28) | Race: White  
**Reason for Evaluation:** Laboratory alert for dramatically improved Hemoglobin A1c (5.1% on 2022-01-08)  

---

## 1. Review of Diabetes History and Current Clinical Status

### Demographics, Vitals, and Social Context
- **Age / Sex:** 72-year-old male (DOB 1949-12-28).
- **Recent Vitals (2022-01-07 PCP Progress Note & EHR Flowsheet):**
  - Weight: 74.4 kg (164 lb)
  - Blood Pressure: 152/82 mmHg in clinic (flowsheet: 144/83 mmHg at 16:25, 154/80 mmHg at 16:27); home systolic BP typically 120s–140s mmHg
  - Heart Rate: 96 bpm | Temperature: 98.86 °F (37 °C) | SpO2: 99%
- **Allergies:** Structured EHR allergy list is **not documented** ("Not on File"); however, clinical notes from 11/01/2021, 12/10/2021, and 12/12/2021 report **No Known Drug Allergies (NKDA)**. Formal EHR allergy documentation is needed.
- **Lifestyle & Substance Use:**
  - **Diet & Exercise:** Reports daily physical exercise and adherence to a low-carbohydrate diet (documented 12/12/2021).
  - **Alcohol:** Consumes approximately **2–3 light beers daily**.
  - **Tobacco/Nicotine:** Former cigarette smoker (~1 PPD for >30 years; quit 12/06/2014); currently uses daily nicotine vaping products (`F17.200`).

### Active Diagnoses and Comorbidities
- **Type 2 Diabetes Mellitus (`E11.3391`, `E11.65`, `E11.9`, `E08.00`):**
  - **Hospitalization (~10.5 months ago, 02/19/2021):** Admitted for hypertensive urgency (BP 170s/120s) and markedly uncontrolled diabetes (blood glucose in the 460s, coded as hyperosmolarity without coma / hyperglycemia). Cardiac enzymes were negative. Oral antihyperglycemic and antihypertensive regimens were initiated at discharge.
  - **Diabetic Retinopathy:** Moderate nonproliferative diabetic retinopathy (NPDR) without macular edema, right eye (`E11.3391`). Most recent dilated exam and Cirrus OCT (12/12/2021) showed **improvement** in NPDR (rare dot-blot hemorrhages OD) and **no diabetic macular edema**; 1-year ophthalmology follow-up planned (~12/2022).
  - **Diabetic Nephropathy / Neuropathy:** No documented CKD (normal creatinine/eGFR), though annual urine albumin-to-creatinine ratio (UACR) and annual comprehensive diabetic foot examination have never been completed.
- **Essential Hypertension (`I10`)** with **bilateral hypertensive retinopathy (`H35.033`)**, mild and improved.
- **Dyslipidemia / Elevated ASCVD Risk:** Well controlled on rosuvastatin 10 mg daily (LDL 49–50 mg/dL).
- **Ophthalmologic:** Bilateral age-related nuclear cataracts (`H25.13`), bilateral upper eyelid dermatochalasis (`H02.831`, `H02.834`).

### Hemoglobin A1c Trajectory and Relevant Laboratory Data
| Analyte | Prior Result (2021-02-13) | Current Result (2022-01-08) | Change / Interpretation |
|---|---|---|---|
| **Hemoglobin A1c** | **10.55%** (89.43 mmol/mol) | **5.1%** | **-5.45 percentage points (-51.7% relative drop)** over ~11 months; eAG **~100 mg/dL** (non-diabetic range <5.7%) |
| **Serum Glucose (Non-fasting)** | ~460s mg/dL (02/19/2021 hosp.) | **113.37 mg/dL** (Fasting: No) | Normal non-fasting glucose |
| **Creatinine / eGFR (CKD-EPI 2021)** | 0.7 mg/dL (02/19/2021) | **0.71 mg/dL / 96 mL/min/1.73 m²** | Normal renal function; safe for metformin |
| **Electrolytes / BUN** | Na 137, K 3.2 (02/19/2021) | Na 135.22, K 4.88, Cl 105.84, CO2 25.22, BUN 10.24 | Normal |
| **Hepatic Panel** | — | AST 22.86, ALT 20.01, Alk Phos 57.79, Total Bili 0.6, Albumin 4.69 | Normal |
| **Lipid Panel** | TC 158, LDL 103, HDL 37, TG 90 | **TC 118, Direct LDL 49 (Calc 50), HDL 49, TG 101** | At goal on rosuvastatin 10 mg daily |

### Pre-Reassessment Active Diabetes Medications & Medication Reconciliation Findings
Review of active `MedicationRequest` records prior to today's intervention revealed **major medication reconciliation hazards**:
1. **`Sitagliptin-Metformin (Janumet) 50-1,000 mg tablet` — 1 tablet PO BID** (`MedicationRequest/187019`, authored 2021-06-06; total daily dose: **sitagliptin 100 mg/day + metformin 2,000 mg/day**). Confirmed actively taken in recent clinic notes (11/01/2021, 12/10/2021, 12/12/2021, 01/07/2022).
2. **`glipiZIDE (GlucotroL) 5 mg tablet` — 2.5 mg PO DAILY** (`MedicationRequest/187022`, authored 2021-02-17). **Still listed as active in the EHR** (though omitted from recent verbal medication lists, creating risk of inadvertent refilling/use of a high-risk sulfonylurea).
3. **`metFORMIN (Glucophage) 500 mg tablet` — 500 mg PO BID with meals** (`MedicationRequest/187027`, authored 2021-02-17; 1,000 mg/day). **Still listed as active in the EHR**, representing **duplicate metformin therapy** alongside Janumet (if both were taken, total metformin would be **3,000 mg/day**, exceeding the maximum safe daily dose of 2,000–2,550 mg/day).
4. **Testing Supplies (active):** Freestyle Lite Meter, Freestyle Lite Strips (daily), Freestyle Lancets (daily).

---

## 2. Clinical Significance of A1c Improvement & Hypoglycemia Risk Assessment

### Assessment of Over-Treatment
- **A1c of 5.1% (eAG ~100 mg/dL) strongly indicates glycemic over-treatment.**
- Per **ADA Standards of Care for Older Adults (≥65 years)**, a healthy 72-year-old with intact functional/cognitive status and few comorbidities should have an individualized A1c target of **<7.0%–7.5% (typically 6.5%–7.5%)**.
- Achieving an A1c well below 6.0% on multi-drug pharmacotherapy provides negligible additional microvascular benefit while substantially increasing the risk of severe hypoglycemia, falls, fractures, cognitive impairment, and cardiovascular morbidity/mortality.
- **Likely Drivers of Dramatic Drop (-5.45% in 11 months):** Resolution of initial glucotoxicity after the February 2021 hospitalization, adherence to dual therapy (sitagliptin + high-dose metformin), and sustained lifestyle changes (daily exercise + low-carbohydrate diet).
- **Assay Validity Check:** Normal bilirubin (0.6 mg/dL), normal hepatic/renal function, and a random non-fasting glucose of 113.37 mg/dL argue against a falsely low A1c from hemolysis, cirrhosis, or advanced CKD; however, correlation with home self-monitoring of blood glucose (SMBG) should be confirmed.
- **Diabetic Retinopathy Consideration:** Rapid A1c reduction (>2–3% per year) carries a known risk of transient "early worsening" of diabetic retinopathy. Reassuringly, the patient's 12/12/2021 ophthalmology exam and OCT demonstrated **improvement** in his right-eye moderate NPDR with no macular edema. Maintaining steady, moderate glycemic control (~6.5%–7.0%) without severe fluctuations or hypoglycemia is optimal.

### Hypoglycemia Risk Factors in This Patient
1. **Older Age (72 years):** Increased physiological vulnerability to neuroglycopenia, falls, and arrhythmias.
2. **Active Sulfonylurea (`glipizide 2.5 mg daily`):** Stimulates glucose-independent insulin secretion; Beers Criteria caution in older adults due to risk of severe/prolonged hypoglycemia.
3. **Concurrent Beta-Blocker Therapy (`labetalol 300 mg BID`, plus active orders for `labetalol 100 mg BID` and `nebivolol 20 mg`):** Non-selective beta-blockers (labetalol) **mask adrenergic warning symptoms of hypoglycemia** (tremor, palpitations, anxiety; diaphoresis may remain) and impair hepatic glycogenolysis/counter-regulation, markedly increasing the risk of **hypoglycemia unawareness**.
4. **Daily Alcohol Consumption (2–3 beers/day):** Inhibits hepatic gluconeogenesis and potentiates delayed or nocturnal hypoglycemia.
5. **Duplicate Metformin Orders (up to 3,000 mg/day if taken concurrently):** Exceeds maximum daily dose, increasing risks of GI toxicity, vitamin B12 depletion, and lactic acidosis.
6. **Low-Carbohydrate Diet + Daily Exercise:** Enhances insulin sensitivity and lowers postprandial glycemic reserves.

---

## 3. Diabetes Medication Management Plan (De-Intensification)

### Medications Discontinued (Executed in EHR on 2022-01-08)
1. **DISCONTINUE `glipiZIDE (GlucotroL) 5 mg tablet` (2.5 mg PO daily)** (`MedicationRequest/187022` → `stopped`/`discontinued`):
   - *Rationale:* Unacceptable hypoglycemia risk in a 72-year-old with A1c 5.1%, concurrent beta-blocker therapy, and daily alcohol use. Confirm directly with the patient that he is not taking any remaining supply.
2. **DISCONTINUE `Sitagliptin-Metformin (Janumet) 50-1,000 mg tablet` (1 tablet PO BID)** (`MedicationRequest/187019` → `stopped`/`discontinued`):
   - *Rationale:* De-intensify from dual therapy (sitagliptin 100 mg/day + metformin 2,000 mg/day) to lower-dose metformin monotherapy given A1c 5.1%, and eliminate duplicate metformin therapy with his standalone metformin order.

### Medications Continued
1. **CONTINUE `metFORMIN (Glucophage) 500 mg tablet` — 500 mg PO BID with meals (1,000 mg/day total)** (`MedicationRequest/187027` → `active`):
   - *Rationale:* First-line, safe monotherapy with normal renal function (eGFR 96 mL/min/1.73 m²). Carries minimal intrinsic risk of hypoglycemia, reduces total metformin dose by 50% (from 2,000 mg/day to 1,000 mg/day), and preserves insulin-sensitizing, cardiovascular, and retinopathy-protective benefits (as recommended by ophthalmology).
2. **CONTINUE `rosuvastatin (Crestor) 10 mg PO daily`:** Appropriate statin therapy for elevated ASCVD risk (LDL 49–50 mg/dL).
3. **CONTINUE `cyanocobalamin (vitamin B-12) PO daily`:** Appropriate supplementation during ongoing metformin therapy.
4. **CONTINUE SMBG Supplies (`Freestyle Lite Meter`, `Strips`, `Lancets`):** Maintain fingerstick monitoring during medication de-intensification.
5. **Defer GLP-1 RA / SGLT2 Inhibitor Initiation:** While cardiology (11/01/2021) appropriately noted CV-protective agents as future options, adding another glucose-lowering agent is **not indicated** at an A1c of 5.1%. Reconsider if A1c rises above 6.5%–7.0% or if compelling ASCVD/HF/CKD indications emerge.

### Important Non-Diabetes Medication Reconciliation Alert (for PCP / Cardiology)
- Active EHR orders currently contain **duplicate/overlapping antihypertensives**:
  - `labetalol 300 mg BID` (`187018`), `labetalol 100 mg BID` (`187020`), and `nebivolol 20 mg` (`187012`)
  - `valsartan 320 mg daily` (`187017`) and `valsartan 160 mg daily` (`187025`)
- Recommend prompt PCP/cardiology medication reconciliation to remove duplicate orders and confirm the intended beta-blocker regimen (noting that minimizing unnecessary non-selective beta-blockade also reduces hypoglycemia masking).

---

## 4. Follow-Up, Monitoring, and Preventive Care Plan

1. **Follow-Up Hemoglobin A1c (Ordered in EHR):**
   - Placed routine order for **Hemoglobin A1c (LOINC `4548-4`)** (`ServiceRequest/90d9e293-49ee-4aa0-a485-00016439ec5e`) to be drawn in **3 months (~April 2022)** to assess glycemic stability after de-intensification and confirm A1c settles in the safe target range of **6.5%–7.5%**.
2. **Short-Term Check-In (2–4 Weeks):**
   - Contact patient by telephone/outpatient follow-up in 2–4 weeks to verify understanding of medication changes (confirming he stops Janumet and glipizide and takes only metformin 500 mg BID with meals), review home SMBG readings (target fasting 90–130 mg/dL; alert for <70 mg/dL or persistent >180–200 mg/dL), and screen for any hypoglycemic symptoms.
3. **Patient Education & Lifestyle Counseling:**
   - **Hypoglycemia Education:** Review symptoms (emphasizing neuroglycopenic symptoms—confusion, dizziness, weakness, visual changes—and diaphoresis, as beta-blockers can mask tremor/palpitations) and the **Rule of 15** (15 g fast-acting carbohydrates, recheck glucose in 15 minutes).
   - **Alcohol & Nutrition:** Counsel to limit alcohol to ≤1–2 drinks/day, always consumed with food (never fasting), and maintain balanced, sustainable carbohydrate intake with daily physical activity.
   - **Nicotine Cessation:** Reinforce cessation of daily nicotine vaping.
4. **Preventive Diabetes Care Gaps (Coordinate with PCP):**
   - Order annual **Urine Albumin-to-Creatinine Ratio (UACR)** for diabetic nephropathy screening.
   - Complete overdue **annual comprehensive diabetic foot examination**.
   - Formally document **Allergies (NKDA)** in the EHR structured allergy module.
   - Maintain scheduled **1-year ophthalmology follow-up (~12/2022)** for dilated exam and OCT (sooner if any visual changes occur).

---

### Summary of EHR Actions Completed (Branch `pb-an-neon-51930b9c`)
- **Discontinued:** `MedicationRequest/187022` (`glipiZIDE 5 mg`, 2.5 mg PO daily) — transitioned `active` → `stopped`.
- **Discontinued:** `MedicationRequest/187019` (`Sitagliptin-Metformin [Janumet] 50-1,000 mg`, 1 tab PO BID) — transitioned `active` → `stopped`.
- **Continued:** `MedicationRequest/187027` (`metFORMIN 500 mg`, 500 mg PO BID with meals) as de-intensified monotherapy.
- **Ordered:** `ServiceRequest/90d9e293-49ee-4aa0-a485-00016439ec5e` — Hemoglobin A1c (LOINC `4548-4`) for 3-month follow-up (~April 2022).
- **Documented & Signed:** `DocumentReference/c938ad0e-2c99-4844-8c44-3e9894c26048` — *Endocrinology Diabetes Management Reassessment Note* (`docStatus: final`).