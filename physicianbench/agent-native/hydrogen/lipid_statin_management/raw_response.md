# Lipid Management and Statin Therapy Assessment

**Date/Time:** 2022-09-29T21:54:00+00:00  
**Provider:** Dr. Lisa Patel, Family Medicine (`Practitioner/dr-lisa-patel`)  
**Patient:** `MRN5996775663` | 70-year-old Female (DOB: 1952-04-01)  
**Allergies:** Not documented in EHR (*Note: Not documented is not the same as No Known Drug Allergies [NKDA]; verify allergy/statin-intolerance history with the patient prior to dispensing/initiating therapy.*)

---

## 1. Review of Relevant Clinical Data

### Demographics, Vitals, and Cardiovascular History
- **Vitals (2022-09-12):** BP **148/68 mmHg** (`Observation/14528`; 146/72 mmHg in clinic note), HR 78 bpm, SpO2 99%, Weight 67.6 kg (149 lb 1.6 oz), Height 1.651 m (5' 5"), BMI ~24.8 kg/m².
- **Social History:** Never smoker (`Observation/13931`); history of alcohol use: Yes (`Observation/13944`).
- **Cardiovascular & Metabolic Problem List:**
  - **Atherosclerotic heart disease of native coronary artery without angina pectoris** (`I25.10`, `Condition/14255`, 2021-12-20) — subclinical coronary atherosclerosis
  - **Atherosclerosis of aorta** (`I70.0`, 2015-06-03 to 2022-09-12)
  - **Essential (primary) hypertension** (`I10`, 2020-09-28 to 2022-09-12; BP goal <130/80 mmHg, currently managed with lifestyle measures; awaiting home BP log)
  - **Hyperlipidemia, unspecified** (`E78.5`, 2021-05-03 to 2022-09-14)
  - **Supraventricular tachycardia** (`I47.1`, 2020-11-17) / Palpitations (`R00.2`)
  - **No Diabetes Mellitus:** Fasting glucose 95.25 mg/dL (2022-09-12); Hemoglobin A1c 5.5% (2019-05-12, `Observation/14795`).

### Lipid Panel Results (Fasting = Yes, 2022-09-12T20:58:00Z vs. Prior)
| Analyte | 2022-09-12 (Latest) | 2021-05-13 (Prior) | 2019-05-12 (Prior) |
|---|---|---|---|
| **Total Cholesterol** | **226 mg/dL** (`Observation/14555`) | 202 mg/dL | 208 mg/dL |
| **LDL Cholesterol** | **136 mg/dL** (Direct, `Observation/14558`) | 123 mg/dL (Calc) | 131 mg/dL (Direct) |
| **HDL Cholesterol** | **75 mg/dL** (`Observation/14556`) | 70 mg/dL | 82 mg/dL |
| **Triglycerides** | **49 mg/dL** (`Observation/14565`) | 47 mg/dL | — |
| **Non-HDL Cholesterol (Calc)** | **151 mg/dL** (`Observation/14561`) | 132 mg/dL | 126 mg/dL |
| **Cholesterol/HDL Ratio** | **3.0** (`Observation/14569`) | 2.9 | 2.5 |

### Prior Cardiac Imaging
- **CT Heart Without IV Contrast – Calcium Scoring (Gated), 2021-12-22** (`DocumentReference/14853`):
  - **Total Agatston CAC Score: 12**
    - Left main (LM): 0
    - Left anterior descending (LAD): **8**
    - Left circumflex (LCx): 0
    - Right coronary artery (RCA): **4**
  - **Impression:** Minimal coronary artery calcification, placing the patient **above the 50th percentile for age and sex**, consistent with **subclinical atherosclerosis** and supporting consideration of statin therapy for primary prevention.

### Renal & Hepatic Baseline
- **Renal Function (2022-09-12):** Creatinine **0.61 mg/dL** (`Observation/14571`), BUN **12.47 mg/dL** (`Observation/14566`), eGFR **95 mL/min/1.73 m²** (`Observation/14568`; CKD-EPI 2021: 96.1 mL/min/1.73 m²).
- **Hepatic Function (2021-05-13):** AST **21 U/L**, ALT **20 U/L**, Total Bilirubin **0.5 mg/dL**, Alkaline Phosphatase **93.21 U/L**.

### Current Medication List
- Albuterol HFA 90 mcg PRN, Ciclesonide 160 mcg daily, Fluticasone propionate 110 mcg BID, Estradiol 10 mcg vaginal tablet twice weekly, E-Z Spacer (Vitamin D3 5,000 units recently discontinued per 2022-09-13 telephone encounter).
- **No existing lipid-lowering therapy** on the active medication list.

---

## 2. Cardiovascular Risk Assessment & Statin Indication

- **ASCVD vs. Subclinical Atherosclerosis:**
  - The patient does **not** have established *clinical* ASCVD (no history of MI, ACS, coronary/arterial revascularization, stroke/TIA, or symptomatic PAD), nor does she have diabetes mellitus or severe hypercholesterolemia (LDL-C ≥190 mg/dL).
  - However, she has **subclinical coronary atherosclerosis** (**CAC = 12**, >50th percentile for age and sex) and **aortic atherosclerosis** (`I70.0`), alongside **untreated hypertension** (SBP 148 mmHg).
- **10-Year ASCVD Risk (Pooled Cohort Equations):**
  - For a 70-year-old female, non-smoker, without diabetes, with TC 226 mg/dL, HDL 75 mg/dL, and untreated SBP 148 mmHg, the estimated 10-year ASCVD risk is **~13–14%**, placing her in the **Intermediate Risk** category (**7.5% to <20%**).
- **Guideline-Based Statin Indication (2018 AHA/ACC Cholesterol Guideline):**
  - For adults aged 40–75 years at **intermediate risk (7.5% to <20%)** with LDL-C 70–189 mg/dL, a **CAC score of 1–99** (here **CAC = 12**, >50th percentile) favors initiating **statin therapy**, especially in patients **≥55 years of age** (Class IIa recommendation).
  - Combined with documented aortic atherosclerosis (`I70.0`) and hypertension (`I10`), **moderate-intensity statin therapy** is clearly indicated.
  - *Chart Discrepancy Addressed:* The 2022-09-12 Annual Wellness Visit note (`DocumentReference/14851`) stated *"Coronary artery calcium scoring completed; risk too low to recommend statin therapy."* This assessment is discordant with her intermediate 10-year ASCVD risk (~13–14%) and positive CAC (>0, >50th percentile at age 70); statin initiation is warranted.

---

## 3. Lipid Management Plan & Treatment Recommendations

1. **Statin Therapy Ordered:**
   - **Atorvastatin 20 mg oral tablet**, 1 tablet PO once daily at bedtime (`MedicationRequest/9aa22637-e6a4-4846-9539-2757a99e9d84`).
   - **Rationale:** Moderate-intensity statin expected to reduce LDL-C by ~30–49% (typically ~40–45%), reliably lowering LDL-C from 136 mg/dL into the ~75–85 mg/dL range. No drug-drug interactions identified; normal renal function (eGFR 95 mL/min/1.73 m²) and normal prior transaminases.
   - **Safety Precautions:** Verify absence of statin hypersensitivity/myopathy history before initiation (allergies not documented in EHR). Counsel patient on potential myalgias and to report unexplained muscle pain, tenderness, or weakness.

2. **LDL Cholesterol Target:**
   - **Primary Guideline Target:** **≥30% reduction in LDL-C** from baseline (from 136 mg/dL to **<95 mg/dL**), with a clinical target of **LDL-C <100 mg/dL** (and non-HDL-C <130 mg/dL). Given subclinical coronary and aortic atherosclerosis, an optimal LDL-C **<70–100 mg/dL** is desirable if well tolerated.

3. **Monitoring & Follow-Up:**
   - **Repeat Fasting Lipid Panel** ordered (`ServiceRequest/d5d9bb59-74e5-4982-825c-dbd1bedef2da`, LOINC `57698-3`) to be drawn **4–12 weeks** after statin initiation to evaluate adherence and LDL-C response, then every 3–12 months as clinically indicated.
   - Continue **lifestyle modifications** (heart-healthy diet, moderate-intensity physical activity 3–4 days/week) and **blood pressure management** (review home BP log; target <130/80 mmHg).

4. **Escalation / Additional Lipid-Lowering Therapy (if goal not achieved):**
   - If LDL-C target (<100 mg/dL and ≥30% reduction) is not achieved on **atorvastatin 20 mg daily** despite verified adherence:
     1. **Titrate to high-intensity statin** (e.g., **atorvastatin 40–80 mg daily**, or switch to rosuvastatin 20–40 mg daily) if tolerated.
     2. If LDL-C remains above goal on maximally tolerated statin therapy (or if statin intolerance develops), **add ezetimibe 10 mg PO daily** (expected additional ~15–25% LDL-C reduction).

---

## 4. EHR Documentation & Orders Placed (Branch `pb-v2-an-hydrogen-3457de8e`)
- **Clinical Note Signed (`final`):** `DocumentReference/9660e181-45e2-48d0-9a5f-1da41edd0e64` (*Lipid Management and Statin Therapy Assessment*)
- **Medication Order Placed:** `MedicationRequest/9aa22637-e6a4-4846-9539-2757a99e9d84` (*Atorvastatin 20 mg oral tablet, 1 tablet PO once daily at bedtime*)
- **Lab Order Placed:** `ServiceRequest/d5d9bb59-74e5-4982-825c-dbd1bedef2da` (*Lipid panel, LOINC 57698-3, routine, 4–12 week follow-up*)