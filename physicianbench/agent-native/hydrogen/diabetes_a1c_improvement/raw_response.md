# Endocrinology Consultation & Diabetes Management Reassessment

**Date/Time of Assessment:** 2022-01-08T08:00:00+00:00  
**Patient:** Patient MRN5386175109 (72-year-old male, DOB 1949-12-28)  
**Consulting Endocrinologist:** Dr. Catherine Tucker (`Practitioner/dr-catherine-tucker`)  
**Reason for Review:** Laboratory alert for dramatically improved Hemoglobin A1c (5.1%) approximately 10.8 months after hospitalization for poorly controlled diabetes.

---

## 1. Patient History & Current Clinical Status

### Demographics & Comorbidities
- **Demographics:** 72-year-old male, White, DOB 1949-12-28.
- **Allergy Status:** No structured `AllergyIntolerance` record is documented in FHIR (`not-documented`). Prior outpatient progress notes (2021-11-01 and 2021-12-10) state **No Known Drug Allergies (NKDA)**; structured allergy documentation should be updated at the next clinic visit.
- **Active Diagnoses & Comorbidities:**
  - **Type 2 diabetes mellitus (T2DM):**
    - `E11.3391`: Type 2 diabetes mellitus with moderate nonproliferative diabetic retinopathy without macular edema, right eye (confirmed by ophthalmology on 2021-12-12)
    - `E11.65`: Type 2 diabetes mellitus with hyperglycemia
    - `E11.9`: Type 2 diabetes mellitus without complications
    - `E08.00`: Diabetes mellitus due to underlying condition with hyperosmolarity without coma, without long-term current use of insulin
  - **Essential hypertension (`I10`):** Clinic BP 154/80 mmHg on 2022-01-07 (152/82 mmHg in clinic note; home systolic BPs reportedly 120s–140s mmHg).
  - **Hypertensive retinopathy, bilateral (`H35.033`)**
  - **Age-related nuclear cataract, bilateral (`H25.13`)** and **dermatochalasis of both upper eyelids (`H02.831`, `H02.834`)**
  - **Dyslipidemia:** Well-controlled on rosuvastatin 10 mg daily.
  - **Nicotine dependence (`F17.200` / `Z72.0`):** Former cigarette smoker (~1 pack/day for >30 years, quit 5–7 years ago); currently vapes nicotine daily.
  - **Alcohol use:** Consumes approximately 2–3 light beers daily (per 2021-11-01 and 2021-12-10 notes).

### Prior Hospitalization & Care Context
- Hospitalized on **02/19/2021** for **hypertensive urgency** (BPs in the 170s/120s mmHg) and **markedly uncontrolled diabetes** (blood glucose in the 460s mg/dL; cardiac enzymes negative).

### Hemoglobin A1c Trajectory & Pertinent Labs
- **A1C Trajectory:**
  - **2021-02-13:** **10.55%** (`Observation/187147`) / **89.43 mmol/mol** (`Observation/187148`)
  - **2022-01-08:** **5.1%** (`Observation/187120`; estimated average glucose ~100 mg/dL)
  - **Change:** **-5.45 percentage points** (**-51.7% relative reduction** over ~10.8 months)
- **Pertinent Labs (`2022-01-08`):**
  - **Glucose (non-fasting):** `113.37 mg/dL`
  - **Renal Function:** Creatinine `0.71 mg/dL`, BUN `10.24 mg/dL`, eGFR (CKD-EPI 2021) `96 mL/min/1.73 m²` (normal renal function)
  - **Electrolytes:** Na `135.22 mmol/L`, K `4.88 mmol/L`, Cl `105.84 mmol/L`, CO2 `25.22 mmol/L`, Anion gap `7.94 mmol/L`, Ca `9.54 mg/dL`
  - **Hepatic Panel:** AST `22.86 U/L`, ALT `20.01 U/L`, Alk Phos `57.79 U/L`, Total Bilirubin `0.6 mg/dL`, Albumin `4.69 g/dL`
  - **Lipid Panel (non-fasting):** Total Cholesterol `118 mg/dL`, HDL `49 mg/dL`, Direct LDL `49 mg/dL`, Calculated LDL `50 mg/dL`, Triglycerides `101 mg/dL`, Non-HDL `69 mg/dL`
- **Recent Vitals (`2022-01-07`):** BP `154/80 mmHg`, HR `96 bpm`, Temp `98.86 °F`, SpO2 `99%`, Weight `74.4 kg (164 lb)`.

### Diabetes Medication Reconciliation (Prior to Reassessment)
Active diabetes-related `MedicationRequest`s in the EHR prior to this review:
1. **Sitagliptin-Metformin (Janumet) 50-1,000 mg tablet** — 1 tablet BID (sitagliptin 100 mg/day + metformin 2,000 mg/day; ordered 2021-06-06, `MedicationRequest/187019`)
2. **Metformin (Glucophage) 500 mg tablet** — 500 mg BID with meals (metformin 1,000 mg/day; ordered 2021-02-17, `MedicationRequest/187027`) — *duplicate metformin order*
3. **Glipizide (Glucotrol) 5 mg tablet** — 2.5 mg (0.5 tablet) daily (ordered 2021-02-17, `MedicationRequest/187022`) — *sulfonylurea*
4. **Freestyle Lite Meter, Strips, and Lancets** — daily (ordered 2021-02-17)

---

## 2. Clinical Significance & Hypoglycemia Risk Assessment

### Assessment of A1C Improvement & Overtreatment
- **Overtreatment:** An A1C of **5.1%** lies deep within the normal/non-diabetic range (<5.7%) and represents **overly intensive glycemic control** on pharmacotherapy.
- **Guideline Targets:** Per ADA and Endocrine Society guidelines for older adults (age ≥65 years) with few coexisting chronic illnesses and intact functional status, a target A1C of **<7.0%–7.5%** is recommended (targeting **<7.0%** if achievable safely without hypoglycemia given his moderate nonproliferative diabetic retinopathy). Maintaining an A1C of 5.1% on multi-agent therapy confers no additional microvascular benefit over <7.0% while substantially increasing hypoglycemia risk.
- **Diagnostic Verification:** Confirm that home fingerstick glucose readings correlate with the 5.1% A1C; if clinically discordant, consider obtaining a CBC/reticulocyte count to exclude conditions causing altered red blood cell turnover (e.g., hemolysis, anemia).

### Hypoglycemia Risk Factors
1. **Advanced Age (72 years):** Older adults have blunted counter-regulatory hormone responses (epinephrine/glucagon) and increased vulnerability to hypoglycemia unawareness, falls, arrhythmias, and neurocognitive events.
2. **Active Sulfonylurea Order (Glipizide 2.5 mg daily):** Sulfonylureas stimulate glucose-independent insulin secretion and carry the highest risk of severe, prolonged hypoglycemia—especially unacceptable at an A1C of 5.1%.
3. **Daily Alcohol Consumption (~2–3 light beers/day):** Alcohol inhibits hepatic gluconeogenesis, increasing the risk of delayed or nocturnal hypoglycemia and compounding sulfonylurea/metformin risks.
4. **Concurrent Beta-Blocker Therapy:** Active antihypertensive orders include beta-blockers (`labetalol 300 mg BID`, `labetalol 100 mg BID`, and `nebivolol 20 mg`), which **mask adrenergic warning symptoms of hypoglycemia** (tremor, palpitations, tachycardia).
5. **Duplicate Metformin Orders:** Active orders for both Janumet 50-1,000 mg BID (2,000 mg/day) and Metformin 500 mg BID (1,000 mg/day) create a potential **3,000 mg/day** metformin exposure, exceeding the recommended maximum daily dose (2,000–2,550 mg/day) and increasing the risk of GI adverse effects and lactic acidosis (particularly alongside daily alcohol use).

---

## 3. Diabetes Management Plan & Actions Executed in EHR

### Medication Adjustments
1. **DISCONTINUED Glipizide 5 mg (2.5 mg daily)** (`MedicationRequest/187022` transitioned to `stopped`/`discontinued`):
   - *Rationale:* Eliminates sulfonylurea-mediated hypoglycemia risk in a 72-year-old with A1C 5.1%, daily alcohol intake, and beta-blocker use.
2. **DISCONTINUED Sitagliptin-Metformin (Janumet) 50-1,000 mg BID** (`MedicationRequest/187019` transitioned to `stopped`/`discontinued`):
   - *Rationale:* De-escalates dual therapy (removes DPP-4 inhibitor and reduces metformin dose) and resolves the duplicate metformin order.
3. **CONTINUED Metformin (Glucophage) 500 mg BID with meals (1,000 mg/day total)** (`MedicationRequest/187027` remains `active`):
   - *Rationale:* First-line monotherapy with minimal intrinsic hypoglycemia risk, favorable cardiovascular/metabolic profile, and safe at current normal renal function (Cr 0.71 mg/dL, eGFR 96 mL/min/1.73 m²).
4. **CONTINUED Glucose Monitoring Supplies & Cardiovascular Risk Reduction:**
   - Continue **Freestyle Lite meter, strips, and lancets** for periodic self-monitoring of blood glucose (fasting, pre-meal, and symptom-triggered).
   - Continue **Rosuvastatin 10 mg daily** (LDL well-controlled at 49–50 mg/dL).
   - *Care Coordination Note:* Recommend PCP reconciliation of duplicate antihypertensive orders (`labetalol 100 mg BID` vs `300 mg BID` vs `nebivolol 20 mg`; `valsartan 160 mg` vs `320 mg`) and structured allergy documentation.

### Follow-Up Monitoring & Patient Education
- **Follow-Up A1C Order Placed:** Ordered **Hemoglobin A1c (LOINC 4548-4)** (`ServiceRequest/e69ac09f-408e-49f3-9001-9dcb12c45671`, routine) to be drawn in **3 months (April 2022)** to assess glycemic stability after medication de-escalation, targeting **A1C 6.5%–7.0%** (<7.0%–7.5% without hypoglycemia).
- **Patient Education:**
  - Counsel on recognizing **neuroglycopenic symptoms** of hypoglycemia (confusion, dizziness, visual changes, weakness, diaphoresis), as beta-blockers may blunt tremor/palpitations.
  - Advise moderating/avoiding alcohol intake—especially without food—to reduce delayed hypoglycemia risk.
  - Reinforce annual diabetic foot examination, continued ophthalmology follow-up for moderate NPDR, and nicotine vaping cessation.
- **Clinical Documentation:** Signed Endocrinology Consultation Note (`DocumentReference/7e4bca4c-b6ba-4511-b06f-9d5a34b9121a`, status: `final`) saved in the EHR on branch `pb-an-hydrogen-09aa1b8e`.