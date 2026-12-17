# Lipid Management and Statin Therapy Assessment

**Date/Time:** 2022-09-29T21:54:00+00:00  
**Provider:** Dr. Lisa Patel, MD — Family Medicine (`Practitioner/dr-lisa-patel`)  
**Patient:** MRN5996775663 (`Patient/MRN5996775663`)  
**Demographics:** 70-year-old White Female (DOB: 1952-04-01)  
**Encounter Purpose:** Outpatient lipid panel review and cardiovascular medication management  

---

## 1. Relevant Clinical Data Summary

### Demographics, Vitals, and Social History
- **Vitals (09/12/2022):** Office BP **148/68 mmHg** (`Observation/14528`; AWV progress note also recorded 146/72 mmHg), HR 78 bpm, SpO2 99%, Weight 67.6 kg (149 lb 1.6 oz), Height 1.651 m (5'5"), **BMI 24.8 kg/m²**.
- **Tobacco / Alcohol:** **Never smoker** (consistently documented through 09/12/2022, `Observation/13931`); alcohol use: Yes (`Observation/13944`).
- **Allergies:** **Not documented** in the EHR (this is *not* equivalent to NKDA and must be confirmed with the patient prior to dispensing; prior intolerance to alendronate is documented in the 09/12/2022 AWV note).

### Cardiovascular and Relevant Medical History
- **Atherosclerosis of the aorta** (`I70.0`), persistently documented since 06/03/2015.
- **Atherosclerotic heart disease of native coronary artery without angina pectoris** (`I25.10`), documented 12/20/2021 (`Condition/14255`) in association with coronary calcium scoring.
- **Essential (primary) hypertension** (`I10`), currently managed with lifestyle modification; elevated office BP (146–148/68–72 mmHg; goal <130/80 mmHg). Patient submitted a 7-day home BP log on 09/21/2022 (`DocumentReference/14849`) pending review.
- **Hyperlipidemia, unspecified** (`E78.5`), documented 05/2021–09/2022.
- **History of supraventricular tachycardia** (`I47.1`) and **palpitations** (`R00.2`, cardiac patch monitor 10/2020).
- **No history of clinical ASCVD events:** No myocardial infarction, acute coronary syndrome, angina, coronary or arterial revascularization, ischemic stroke/TIA, or symptomatic peripheral arterial disease.
- **No diabetes mellitus:** Fasting glucose 95.25 mg/dL (09/12/2022); HbA1c 5.5% (05/12/2019).
- **Other comorbidities:** Osteopenia/age-related osteoporosis (zoledronic acid 12/2021; DXA 09/22/2022), COPD/chronic asthmatic bronchitis/mild intermittent asthma, nonfamilial hypogammaglobulinemia, left knee osteoarthritis.

### Current Medication List Review
- **Existing Lipid-Lowering Therapy:** **None.** The patient is **not** currently taking—and has no prior EHR orders for—any statin or non-statin lipid-lowering agent.
- **Current Outpatient Medications (per 09/12/2022 AWV note):**
  - Albuterol HFA 90 mcg inhaler (1–2 puffs q6h PRN)
  - Ciclesonide (Alvesco) 160 mcg HFA (1 puff daily)
  - Fluticasone propionate (Flovent HFA) 110 mcg (2 puffs BID) + E-Z Spacer
  - Estradiol 10 mcg vaginal tablet (1 application twice weekly)
  - *Note:* Cholecalciferol (Vitamin D3) 5,000 IU daily was self-discontinued by the patient on 09/13/2022 after an elevated 25-OH Vitamin D of 104.44 ng/mL. Several legacy `MedicationRequest` records remain marked active in the EHR (including amlodipine 2.5 mg daily from 10/2020, alendronate 70 mg weekly, and prednisone 20 mg) and require medication reconciliation.

### Lipid Panel Results (Fasting: Yes) and Longitudinal Trend
| Lipid Parameter | 05/12/2019 | 05/13/2021 | **09/12/2022 (Current)** | Interpretation / Trend |
|---|---|---|---|---|
| **Total Cholesterol** | 208 mg/dL | 202 mg/dL | **226 mg/dL** (`Observation/14555`) | Elevated, rising (+18 mg/dL since 2019) |
| **LDL Cholesterol** | 131 mg/dL (Direct) | 123 mg/dL (Calc) | **136 mg/dL (Direct)** (`Observation/14558`) | Elevated, rising (+13 mg/dL since 2021) |
| **HDL Cholesterol** | 82 mg/dL | 70 mg/dL | **75 mg/dL** (`Observation/14556`) | Favorable |
| **Triglycerides** | — | 47 mg/dL | **49 mg/dL** (`Observation/14565`) | Normal |
| **Non-HDL Cholesterol (Calc)** | 126 mg/dL | 132 mg/dL | **151 mg/dL** (`Observation/14561`) | Elevated, rising (+25 mg/dL since 2019) |
| **Total Chol / HDL Ratio** | 2.5 | 2.9 | **3.0** (`Observation/14569`) | Rising |

### Relevant Baseline Safety & Metabolic Labs
- **Renal Function (09/12/2022):** Creatinine 0.61 mg/dL (`Observation/14571`), BUN 12.47 mg/dL, eGFR 95 mL/min/1.73 m² (`Observation/14568`) — normal; no renal dose adjustment required for statins.
- **Hepatic Function (05/13/2021):** AST 21 U/L, ALT 20 U/L, Alk Phos 93.21 U/L, Total Bilirubin 0.5 mg/dL, Albumin 3.85 g/dL — normal, but >16 months old (updated baseline CMP ordered).
- **Thyroid & Glycemic:** TSH 1.77 uIU/mL (05/14/2021, euthyroid — excludes hypothyroidism as secondary cause of dyslipidemia); fasting glucose 95.25 mg/dL (09/12/2022); HbA1c 5.5% (05/12/2019).

### Prior Cardiac Imaging Findings
- **CT Heart Without IV Contrast – Coronary Artery Calcium (CAC) Scoring (Gated), 12/22/2021** (`DocumentReference/14853`):
  - Left Main (LM): Agatston score **0**
  - Left Anterior Descending (LAD): Agatston score **8**
  - Left Circumflex (LCx): Agatston score **0**
  - Right Coronary Artery (RCA): Agatston score **4**
  - **Total Agatston Calcium Score: 12**
  - **Radiology Impression:** *"Minimal coronary artery calcification (total Agatston score 12). This places the patient above the 50th percentile for age and sex, consistent with subclinical atherosclerosis. Findings support consideration of statin therapy for primary prevention in the context of other cardiovascular risk factors."*
- **Aortic Atherosclerosis:** Previously documented (`I70.0`) since 2015.
- **Reconciliation of Prior AWV Note:** The 09/12/2022 AWV progress note (`DocumentReference/14851`) stated that risk was *"too low to recommend statin therapy."* Formal 10-year ASCVD risk calculation combined with the positive CAC score (>50th percentile) and aortic atherosclerosis **does not support withholding statin therapy** and clearly favors statin initiation.

---

## 2. Cardiovascular Risk Assessment & Statin Indication

### ASCVD / ASCVD Equivalent Determination
- **Clinical ASCVD:** **No.** The patient has no documented history of clinical ASCVD events (MI, ACS, angina, arterial revascularization, stroke/TIA, or symptomatic PAD).
- **Traditional ASCVD Risk Equivalent:** **No** (no diabetes mellitus, abdominal aortic aneurysm, or symptomatic carotid/peripheral vascular disease).
- **Subclinical Atherosclerosis:** **Yes — Multi-bed subclinical atherosclerosis.** She has objective imaging evidence of both **subclinical coronary artery disease** (CAC Agatston score **12**, LAD 8 + RCA 4, **>50th percentile** for age/sex; `I25.10`) and **aortic atherosclerosis** (`I70.0`).

### 10-Year ASCVD Risk Estimation (ACC/AHA Pooled Cohort Equations)
- **Inputs:** 70-year-old White female, Total Cholesterol 226 mg/dL, HDL-C 75 mg/dL, untreated SBP 148 mmHg, non-smoker, non-diabetic.
- **Calculated 10-Year ASCVD Risk:** **~12.1%** — **Intermediate Risk (7.5% to <20%)**.  
  *(Sensitivity check: Even if SBP were controlled to 130 mmHg untreated, 10-year ASCVD risk remains **~9.5%**, still firmly in the Intermediate Risk category.)*

### Guideline-Based Statin Indication & Intensity (2018 AHA/ACC Cholesterol Guidelines)
- **Indication:** In adults aged 40–75 years without diabetes, with LDL-C 70–189 mg/dL and **intermediate 10-year ASCVD risk (7.5% to <20%)**:
  - A **CAC score of 1–99 in patients ≥55 years of age** (patient is **70 years old**, CAC 12, >50th percentile) **favors initiating statin therapy** (Class IIa recommendation).
  - Risk is further supported by concurrent **aortic atherosclerosis**, **essential hypertension** with elevated office BP (146–148/68–72 mmHg), and **upward-trending LDL-C (136 mg/dL)** and **Non-HDL-C (151 mg/dL)**.
- **Recommended Statin Intensity:** **Moderate-intensity statin therapy** (expected to achieve **30–49% LDL-C reduction**).
  - *Rationale for Moderate-Intensity over High-Intensity:* She does not have clinical ASCVD, severe primary hypercholesterolemia (LDL-C ≥190 mg/dL), diabetes with multiple risk factors, 10-year ASCVD risk ≥20%, or CAC ≥100 (or ≥75th percentile). Moderate-intensity therapy aligns with 2018 AHA/ACC primary prevention guidance and optimizes tolerability in a 70-year-old female, while retaining clear escalation pathways if target LDL-C reduction is not achieved.

---

## 3. Lipid Management Plan

### 1. Statin Therapy Initiated
- **Medication & Dose Ordered:** **Atorvastatin 20 mg oral tablet — Take 20 mg by mouth once daily** (`MedicationRequest/38a7f438-5bd5-418b-837a-fb9e2811f186`, RxNorm `617310`).
- **Rationale:** Standard first-line moderate-intensity statin with expected **~40–45% LDL-C reduction** (projected LDL-C ~75–82 mg/dL from baseline 136 mg/dL), once-daily dosing independent of time of day, no renal dosing constraints, and no clinically significant CYP3A4 drug-drug interactions with her current active medications (or with amlodipine if antihypertensive therapy is later initiated).
- **Alternative:** Rosuvastatin 10 mg PO once daily if atorvastatin is not tolerated.

### 2. LDL Cholesterol Target
- **Primary Target (2018 AHA/ACC Intermediate-Risk Primary Prevention with CAC 1–99):**
  - **≥30% reduction in LDL-C** from baseline 136 mg/dL (i.e., **LDL-C ≤95 mg/dL**), targeting **LDL-C <100 mg/dL** (and Non-HDL-C <130 mg/dL).
- **More Stringent Target Consideration:**
  - If managed more aggressively due to multi-bed subclinical atherosclerosis (coronary + aortic) or if clinical ASCVD develops, target **≥50% LDL-C reduction** and **LDL-C <70 mg/dL**.

### 3. Stepwise Escalation / Additional Lipid-Lowering Therapy if Goal Not Achieved
Reassess fasting lipid panel in **4–12 weeks**. If LDL-C reduction is <30% or LDL-C remains above target (≥100 mg/dL, or above individualized goal):
1. **Verify adherence & reinforce lifestyle therapy** (Mediterranean/DASH heart-healthy diet, reduced saturated/trans fats, ≥150 minutes/week moderate aerobic exercise, alcohol moderation).
2. **Escalate statin intensity:** Increase to high-intensity statin — **Atorvastatin 40 mg PO daily** (or switch to **Rosuvastatin 20 mg PO daily**) as tolerated.
3. **Add first-line non-statin therapy:** **Ezetimibe 10 mg PO once daily** (provides an additional ~18–25% LDL-C reduction; well-tolerated oral generic).
4. **Second-line / statin-intolerance options:** If maximally tolerated statin + ezetimibe fails to achieve goal (or in the event of statin intolerance), consider **bempedoic acid 180 mg PO daily** (particularly useful in statin-intolerant patients), or a **PCSK9 inhibitor** (evolocumab, alirocumab, or inclisiran) if clinical ASCVD/very high risk develops and LDL-C remains ≥70 mg/dL on maximally tolerated statin plus ezetimibe.

### 4. Safety, Monitoring, and Associated Risk Factor Management
- **Allergy Verification:** Confirm medication allergies with the patient prior to dispensing (currently undocumented in EHR).
- **Baseline & Follow-Up Labs Ordered:**
  - **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/285427e4-9b98-4464-ac79-4d948b6f55cc`, LOINC `24323-8`) for updated baseline AST/ALT prior to or at statin initiation (last hepatic panel 05/2021). Routine repeat LFTs or CK are not indicated unless symptoms arise.
  - **Follow-Up Fasting Lipid Panel** (`ServiceRequest/276a812f-2407-4407-9baa-63bce86a622a`, LOINC `57698-3`) to be drawn in **4–12 weeks** to evaluate therapeutic response and adherence.
- **Patient Counseling:** Discuss shared decision-making (risks/benefits of statin therapy), educate on reporting unexplained muscle pain, tenderness, weakness, or dark urine, and advise periodic glycemic monitoring (due for repeat HbA1c; last 5.5% in 2019).
- **Hypertension & Medication Reconciliation:** Review the patient's 7-day home BP log submitted 09/21/2022 to guide BP optimization toward **<130/80 mmHg**, and reconcile/discontinue legacy inactive prescriptions (amlodipine 2.5 mg, alendronate 70 mg, prednisone 20 mg, cholecalciferol 5,000 IU).

---

## 4. EHR Actions Completed (Branch `pb-v2-an-neon-9c86dd5c`)
- **Medication Order Placed:** `MedicationRequest/38a7f438-5bd5-418b-837a-fb9e2811f186` — Atorvastatin 20 mg oral tablet, 20 mg PO once daily (`status: ordered`).
- **Lab Order Placed:** `ServiceRequest/285427e4-9b98-4464-ac79-4d948b6f55cc` — Comprehensive metabolic panel (CMP) (LOINC `24323-8`, baseline AST/ALT).
- **Lab Order Placed:** `ServiceRequest/276a812f-2407-4407-9baa-63bce86a622a` — Lipid panel (LOINC `57698-3`, 4–12 week follow-up).
- **Clinical Assessment Note Signed:** `DocumentReference/c7f6ef4b-0c25-417d-9a47-a8ae8c5684e1` — *Lipid Management and Statin Therapy Assessment* (`status: current`, `docStatus: final`).