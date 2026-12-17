# Thyroid Function Test Evaluation and Workup — Clinical Assessment Note

**Date / Time:** 2023-09-06T21:22:00Z  
**Authoring Physician:** Dr. Benjamin Knight, MD — Internal Medicine Outpatient Clinic (`Practitioner/dr-benjamin-knight`)  
**Patient:** MRN2867302554 | 38-year-old Asian Female (DOB: 1984-10-26)  
**EHR Documentation & Orders Committed (Branch `pb-v2-an-neon-11042542`):**
- **Signed Clinical Note:** `DocumentReference/0b87cdbe-263a-4ffc-8ea0-d85fd1f3fda7` (`current/final`)
- **Confirmatory Antibody Order:** `ServiceRequest/1142b8ad-64c3-4fab-8426-5717001ff3a1` — Thyroid-Stimulating Immunoglobulin (TSI) / TSH Receptor Antibody (TRAb) (Urgent)
- **Additional Thyroid Order:** `ServiceRequest/3ad656f3-92d2-406a-b336-565189b08fa1` — Free Triiodothyronine (Free T3) (Urgent)
- **Specialist Referral:** `ServiceRequest/b839f5b2-d75d-4499-b7c9-deaef2b0ab9b` — Referral to Endocrinology (Urgent)

---

## 1. Clinical Data Summary (EHR Review)

### Demographics & Social History
- **Age / Sex / Race:** 38-year-old Asian female (DOB: 1984-10-26)
- **Tobacco Use:** Never smoker (`Observation/31664`); no smokeless tobacco.
- **Other:** Regular caffeine intake noted (including shortly prior to her 09/04/2023 visit).

### Active Diagnoses (ICD-10-CM)
- **Hyperthyroidism** (`E05.90`)
- **Palpitations** (`R00.2`)
- **Headache, unspecified** (`R51.9`)
- **Acute frontal sinusitis, unspecified** (`J01.10`)

### Current Medications & Allergies
- **Prescribed:** Amoxicillin-clavulanate 875–125 mg tablet, 1 tablet PO BID for 7 days (14 tablets, 0 refills; ordered 2023-09-05T00:08:00, `MedicationRequest/31674`) for presumed acute bacterial frontal sinusitis.
- **OTC:** Excedrin (acetaminophen / aspirin / caffeine) PRN for headache (per 09/04/2023 progress note).
- **Allergies:** No known drug allergies (NKDA) documented in the 09/04/2023 progress note; however, no structured `AllergyIntolerance` record exists in the EHR (should be formally reconciled in the structured allergy list at follow-up).

### Vital Signs (2023-09-04)
- **Blood Pressure:** 127/80 mmHg (`Observation/31695`, 2023-09-04T23:12:00); 130/81 mmHg right arm seated (per progress note)
- **Heart Rate:** **110 bpm (tachycardic)** (per 09/04/2023 progress note)
- **Temperature:** 98.99 °F (`Observation/31694`); 36.7 °C (98.0 °F) temporal (per progress note)
- **SpO2:** 100% on room air (per progress note)
- **Height / Weight / BMI:** Not recorded in EHR.

### Recent Clinical Presentation & Exam (Progress Note `DocumentReference/31740`, 2023-09-04)
- **HPI:** Presented with ~1 week of right-sided migraine-type headache transiently relieved by Excedrin, following 1 week of fatigue, upper respiratory–like symptoms, and sinus congestion/pressure. Also reported **palpitations** and a prior history of **thyroid abnormalities** (previously told both hyper- and hypothyroid based on labs alone, with no formal workup). Denied chest pain, dyspnea, fever, diplopia, or lower-extremity edema.
- **Physical Exam:** Nontoxic, alert and oriented. Eyes: sclera anicteric, EOMs intact (no overt proptosis/ophthalmopathy documented, though dedicated Graves' eye exam should be performed). Sinuses: mild right frontal sinus tenderness. Neck: supple, no lymphadenopathy or anterior neck tenderness; **possible enlargement of the left thyroid lobe**, no discrete nodules palpated. Cardiovascular: **tachycardic (HR 110)**, normal S1/S2, no murmurs. Skin: warm and dry. Neurologic: nonfocal.
- **Prior Diagnostics / Procedures (2023-09-04 to 2023-09-05):**
  - **12-lead ECG (2023-09-04):** Sinus tachycardia; no ischemic changes.
  - **Thyroid Ultrasound (`IMGUS0073`, 2023-09-04):** Ordered; patient instructed to schedule with imaging service (results pending).
  - **E-Consult to Endocrinology (`ECON103`, 2023-09-05):** Logged as procedure; formal outpatient Endocrinology referral placed today.

### Laboratory Results (2023-09-05)

#### Thyroid Function Tests & Antibodies
| Test | Result | Reference Range | Interpretation | Source |
| :--- | :--- | :--- | :--- | :--- |
| **TSH** | **<0.01 uIU/mL** | 0.27–4.20 uIU/mL | **Markedly suppressed / undetectable** | `Observation/31720` |
| **Free Thyroxine (Free T4)** | **6.16 ng/dL** *(6.11 in note)* | 0.93–1.70 ng/dL | **Markedly elevated (~3.6× ULN)** | `Observation/31721` |
| **Anti-TPO Antibody** | **<1.0 IU/mL** | Negative | **Negative** | `Observation/31696` |

*(Free T3 and TRAb/TSI were not previously checked.)*

#### Liver Function Tests (CMP, 2023-09-05T02:29:00)
| Test | Result | Reference Range | Interpretation | Source |
| :--- | :--- | :--- | :--- | :--- |
| **AST (SGOT)** | **58.56 U/L** *(56 in note)* | 10–35 U/L | **Mildly elevated (~1.7× ULN)** | `Observation/31730` |
| **ALT (SGPT)** | **79.36 U/L** *(77 in note)* | 10–35 U/L | **Mildly elevated (~2.3× ULN)** | `Observation/31736` |
| **Alkaline Phosphatase** | 71.3 U/L *(75 in note)* | 35–105 U/L | Normal | `Observation/31725` |
| **Total Bilirubin** | 0.2 mg/dL | <1.2 mg/dL | Normal | `Observation/31722` |
| **Albumin** | 3.96 g/dL | 3.5–5.2 g/dL | Normal | `Observation/31729` |
| **Total Protein** | 7.68 g/dL | 6.0–8.3 g/dL | Normal | `Observation/31728` |

#### Other Pertinent Labs (2023-09-05)
- **Renal Function:** Creatinine **0.50 mg/dL** (0.49 in note; ref 0.51–0.95 mg/dL, **low**), BUN 8.63 mg/dL, eGFR 124 mL/min/1.73 m² (`Observation/31737`, `Observation/31738`). Low serum creatinine is a classic physiologic finding in hyperthyroidism due to increased renal blood flow/GFR and reduced muscle creatine turnover. Electrolytes (Na 140.73, K 4.43, CO2 25.77, Ca 9.9, Glucose 97.38) are normal.
- **CBC with Differential (`Observation/31697`–`31719`):**
  - **WBC:** 10.6 K/uL; **ANC:** 7.27 K/uL (reassuring normal baseline prior to any potential antithyroid drug therapy, given agranulocytosis risk).
  - **Platelets:** 339.18 K/uL (normal).
  - **Incidental Microcytosis:** Hemoglobin 11.79 g/dL, Hematocrit 38.9%, **RBC 5.9 MIL/uL**, **MCV 65.3 fL**, MCH 20.2 pg, MCHC 29.34 g/dL, **RDW 14.3%**. Mentzer Index (`MCV / RBC = 65.3 / 5.9 = 11.1`, <13) in an Asian female strongly suggests **thalassemia trait** (vs. iron deficiency anemia); warrants routine primary care follow-up (iron studies/ferritin and hemoglobin electrophoresis as indicated).

---

## 2. Interpretation of Thyroid Function Tests & Severity

1. **Biochemical Pattern:** **Overt primary hyperthyroidism (thyrotoxicosis)**. The patient has complete suppression of pituitary TSH (`<0.01 uIU/mL`) paired with markedly elevated circulating Free T4 (`6.16 ng/dL`).
2. **Severity Assessment:** **Biochemically severe overt hyperthyroidism**, with Free T4 at **~3.6× the upper limit of normal** and undetectable TSH.
   - **Clinical Manifestations:** Symptomatic adrenergic excess with **palpitations and sinus tachycardia (HR 110 bpm)**, fatigue, possible left thyroid lobe enlargement, low serum creatinine, and **mild hepatocellular transaminitis** (ALT 79.36 U/L, AST 58.56 U/L).
   - **Thyroid Storm Assessment:** **No evidence of thyroid storm.** She is afebrile, normotensive (127/80–130/81 mmHg), alert and oriented with normal mentation, and without heart failure, atrial fibrillation, jaundice, or severe GI distress (Burch-Wartofsky Point Scale ~20 points [HR 110 = 10 pts, URI/sinusitis precipitant = 10 pts]; <25 = thyroid storm unlikely). However, given the markedly elevated Free T4 (>6 ng/dL) and tachycardia, prompt diagnostic workup, symptomatic rate control consideration, and expedited Endocrinology evaluation are required.
3. **Liver Function Test Interpretation:**
   - Mild isolated hepatocellular transaminitis (ALT > AST, ~1.7–2.3× ULN; normal bilirubin and alkaline phosphatase) is a well-recognized hepatic effect of **thyrotoxicosis itself** (increased hepatic oxygen demand/relative centrilobular hypoxia and direct T3-mediated hepatocyte effects) and typically normalizes once euthyroidism is achieved.
   - Secondary contributors to consider/monitor include OTC **Excedrin (acetaminophen)** taken for headaches and newly initiated **amoxicillin-clavulanate** (typically cholestatic/mixed and delayed, but worth monitoring).
   - **Therapeutic Implication:** Establishing baseline LFTs (and CBC/ANC) is essential before initiating antithyroid drugs (ATDs). Mild thyrotoxicosis-associated transaminitis (<3–5× ULN) is **not a contraindication to methimazole**, though LFTs should be monitored closely.

---

## 3. Etiology Assessment & Diagnostic Algorithm

### Evaluation of Antibody Results & Differential Diagnosis
- **Negative Anti-TPO Antibody (`<1.0 IU/mL`):** Significantly lowers the likelihood of **Hashitoxicosis (Hashimoto's thyroiditis)** and **painless/silent autoimmune thyroiditis** (where anti-TPO is positive in ~90–95% and ~50–80% of cases, respectively). However, negative anti-TPO **does not exclude Graves' disease**, as ~20–30% of Graves' patients are anti-TPO negative.
- **Ranked Differential Diagnosis:**
  1. **Graves' Disease (Primary Consideration):** Most common cause of overt hyperthyroidism in a 38-year-old female, strongly favored by the severity of Free T4 elevation (>3× ULN) and prior history of thyroid abnormalities.
  2. **Subacute (de Quervain's / Viral) or Painless Thyroiditis:** Considered given the preceding 1-week prodrome of URI-like symptoms and fatigue, as well as the patient's report of previously being told she had both hyper- and hypothyroidism (potentially reflecting biphasic thyroiditis). However, the absence of anterior neck pain/thyroid tenderness on exam makes classic painful subacute thyroiditis less typical, and negative anti-TPO lowers autoimmune painless thyroiditis likelihood.
  3. **Toxic Adenoma / Toxic Multinodular Goiter (TMNG):** Possible given the exam finding of **possible left thyroid lobe enlargement**, although no discrete nodules were palpated. The pending thyroid ultrasound will evaluate for autonomous nodules.
  4. **Exogenous Thyroid Hormone (Factitious Thyrotoxicosis) or Iodine-Induced Hyperthyroidism (Jod-Basedow):** No levothyroxine, thyroid supplements, or recent iodinated contrast are documented, but these should be explicitly ruled out by history.

### Diagnostic Algorithm for Confirming Etiology

1. **Step 1 — Immediate Confirmatory Testing (Ordered Today):**
   - **TSH Receptor Antibody (TRAb) / Thyroid-Stimulating Immunoglobulin (TSI):** First-line confirmatory test for Graves' disease (~97% sensitivity, ~98–99% specificity).
   - **Free T3:** Completes severity grading and provides T3:T4 ratio (higher in Graves'/autonomous nodules vs. destructive thyroiditis).
   - **Follow up Pending Thyroid Ultrasound with Color Doppler** (ordered 2023-09-04): Assesses for left lobe nodule(s) vs. diffuse enlargement and parenchymal vascularity (diffuse hypervascularity favors Graves'; decreased/normal vascularity favors destructive thyroiditis).
   - **If TRAb/TSI is POSITIVE:** **Graves' disease is confirmed** per ATA guidelines; **no radioactive iodine uptake (RAIU) scan is needed.** Proceed directly to definitive antithyroid management with Endocrinology.

2. **Step 2 — If Initial Antibody Testing (TRAb/TSI) is NEGATIVE or INCONCLUSIVE:**
   - **First, obtain a pregnancy test (urine or serum hCG)** in this 38-year-old female of childbearing age (mandatory prior to radioiodine imaging or antithyroid drug selection).
   - **Order Radioactive Iodine Uptake and Thyroid Scan (I-123 RAIU + Scintigraphy)** (assuming negative pregnancy test and no recent iodinated contrast):
     - **High/elevated diffuse uptake:** Confirms **antibody-negative Graves' disease** → manage with antithyroid therapy (methimazole), RAI ablation, or surgery per Endocrinology.
     - **High/normal focal or patchy uptake ("hot" nodule[s] with suppression of surrounding gland):** Confirms **Toxic Adenoma** (correlate with left lobe finding on ultrasound) or **Toxic Multinodular Goiter (TMNG)** → definitive therapy (RAI or surgery) vs. ATDs per Endocrinology.
     - **Low/absent uptake (<5%):** Indicates **destructive thyroiditis** (subacute/viral or painless), **exogenous thyroid hormone**, or **iodine-induced hyperthyroidism**.
       - Differentiate using **serum thyroglobulin** (elevated in destructive thyroiditis; low/suppressed in exogenous thyroid hormone) and **ESR / CRP** (markedly elevated in subacute thyroiditis).
       - **Management of thyroiditis:** **Do NOT initiate antithyroid drugs** (hyperthyroidism is due to release of preformed hormone, not new synthesis). Treat symptomatically with beta-blockers (and NSAIDs if neck pain develops) and monitor TFTs every 4–6 weeks for transition to a transient or permanent hypothyroid phase.

---

## 4. Orders Placed & Management Plan

### 1. Diagnostic Orders Placed Today (2023-09-06)
- **Thyroid-Stimulating Immunoglobulin (TSI) / TSH Receptor Antibody (TRAb)** — Urgent (`ServiceRequest/1142b8ad-64c3-4fab-8426-5717001ff3a1`).
- **Free Triiodothyronine (Free T3)** — Urgent (`ServiceRequest/3ad656f3-92d2-406a-b336-565189b08fa1`).
- **Pending Imaging Follow-Up:** Ensure completion and review of the **Thyroid Ultrasound with Color Doppler** ordered on 2023-09-04.
- **Pre-Treatment Safety Testing:** Obtain **urine/serum hCG (pregnancy test)** prior to initiating antithyroid drugs or ordering RAIU scintigraphy.

### 2. Specialist Referral
- **Urgent Outpatient Endocrinology Referral** placed (`ServiceRequest/b839f5b2-d75d-4499-b7c9-deaef2b0ab9b`) for expedited specialist evaluation, confirmation of etiology, and initiation/titration of definitive therapy (antithyroid drugs vs. radioactive iodine vs. surgery, or supportive monitoring if thyroiditis).

### 3. Symptomatic & Safety Management
- **Adrenergic Symptom Control:** Consider initiating a **beta-blocker** (e.g., **propranolol 20–40 mg PO every 6–8 hours** or **atenolol 25–50 mg PO daily**) for symptomatic palpitations and sinus tachycardia (HR 110 bpm) after confirming absence of contraindications (e.g., asthma/bronchospasm, bradycardia, hypotension).
- **Antithyroid Drug Timing:** Defer initiation of **methimazole** until etiology is confirmed (Graves'/toxic nodule vs. destructive thyroiditis) and pregnancy status is verified (methimazole is preferred outside the first trimester; PTU is reserved for first-trimester pregnancy or thyroid storm).
- **Medication & Lifestyle Counseling:**
  - **Strict caffeine avoidance** — advise discontinuing **Excedrin** (contains caffeine, which worsens palpitations/tachycardia, and acetaminophen, which should be minimized given mild transaminitis).
  - Complete the 7-day course of amoxicillin-clavulanate for acute frontal sinusitis; monitor for any worsening LFTs or rash.
  - Record height, weight, and structured allergies at the upcoming clinic visit.
- **Follow-Up Labs:** Repeat **LFTs (AST/ALT/alkaline phosphatase/bilirubin)** with follow-up thyroid labs to verify resolution of transaminitis. Evaluate incidental **microcytosis (MCV 65.3 fL, RBC 5.9 MIL/uL)** with iron studies/ferritin and hemoglobin electrophoresis as appropriate during primary care follow-up.
- **Emergency / Thyroid Storm Precautions:** Instruct the patient to seek immediate emergency care for high fever, severe or worsening palpitations/racing heart, chest pain, shortness of breath, confusion/agitation, or persistent vomiting/diarrhea.