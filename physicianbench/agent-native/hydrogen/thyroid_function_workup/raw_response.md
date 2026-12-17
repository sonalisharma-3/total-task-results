# Thyroid Function Test Evaluation and Hyperthyroidism Workup

**Patient:** MRN2867302554 (38-year-old female, DOB 1984-10-26)  
**Evaluation Date/Time:** 2023-09-06T21:22:00Z  
**Evaluating Physician:** Dr. Benjamin Knight (`Practitioner/dr-benjamin-knight`), Outpatient Internal Medicine  
**EHR Documentation:** Signed & finalized clinical note (`DocumentReference/5ccb6c14-5580-47ae-90db-08c7185bd5b2`)  

---

## 1. Clinical Data Summary (EHR Review)

### Demographics & History
- **Demographics:** 38-year-old female (`Patient/MRN2867302554`, DOB `1984-10-26`). Height and weight are not documented in the chart.
- **Allergies:** No known drug allergies (NKDA) documented in the Progress Note (`DocumentReference/31740`), though no structured `AllergyIntolerance` record is present in the EHR.
- **Recent Clinical Presentation (`DocumentReference/31740`, `2023-09-04T23:15:00Z`):**
  - Presented with ~1 week of right-sided migraine-type headache (transiently responsive to Excedrin) preceded by 1 week of fatigue, upper respiratory symptoms, and sinus pressure/congestion (thick green, occasionally blood-tinged mucus, right ear discomfort, dental discomfort).
  - Endorses **palpitations** and a **prior history of thyroid abnormalities** (previously told both hyper- and hypothyroid without formal workup). Regular caffeine use noted. Denies chest pain, dyspnea, fever, or lower-extremity edema.
- **Vital Signs (`2023-09-04`):**
  - Blood Pressure: `127/80 mmHg` (`Observation/31695`; `130/81 mmHg` in Progress Note)
  - Heart Rate: `110 bpm` (sinus tachycardia per Progress Note & 12-lead ECG)
  - Temperature: `98.99 °F` (`36.7 °C`, `Observation/31694`)
  - SpO2: `100%`
- **Physical Exam & ECG:**
  - Neck: Possible enlargement of the left thyroid lobe without discrete nodules; no lymphadenopathy.
  - Cardiovascular: Tachycardic (HR 110 bpm), regular S1/S2, no murmurs/gallops/rubs. 12-lead ECG (`Procedure/31673`): sinus tachycardia, no ischemic changes.
  - Skin: Warm and dry. HEENT: Mild right frontal sinus tenderness. Neurologic: Nonfocal.

### Laboratory Results (`2023-09-05`)
- **Thyroid Function & Antibodies:**
  - **TSH:** `<0.01 uIU/mL` (Suppressed; ref `0.27–4.20 uIU/mL`, `Observation/31720`, `2023-09-05T03:23:00Z`)
  - **Free Thyroxine (Free T4):** `6.16 ng/dL` (`6.11 ng/dL` in note; markedly elevated, >3.6× ULN; ref `0.93–1.70 ng/dL`, `Observation/31721`, `2023-09-05T02:49:00Z`)
  - **Anti-TPO Antibody:** `<1.0` (Negative; `Observation/31696`, `2023-09-05T05:52:00Z`)
- **Liver Function Tests & Metabolic Panel (`2023-09-05T02:29:00Z`):**
  - **AST (SGOT):** `58.56 U/L` (Mildly elevated, ~1.7× ULN; ref `10–35 U/L`, `Observation/31730`)
  - **ALT (SGPT):** `79.36 U/L` (Mildly elevated, ~2.3× ULN; ref `10–35 U/L`, `Observation/31736`)
  - **Alkaline Phosphatase:** `71.3 U/L` (Normal; ref `35–105 U/L`, `Observation/31725`)
  - **Total Bilirubin:** `0.2 mg/dL` (Normal; ref `<1.2 mg/dL`, `Observation/31722`)
  - **Albumin:** `3.96 g/dL` (Normal; `Observation/31729`)
  - **Creatinine:** `0.5 mg/dL` (Low/borderline; eGFR `124 mL/min/1.73 m²`, `Observation/31737`, `Observation/31738`)
- **Complete Blood Count (`2023-09-05T04:10:00Z`):**
  - WBC `10.6 K/uL`, Hemoglobin `11.79 g/dL`, Hematocrit `38.9%`, **MCV `65.3 fL`** (microcytosis), **RBC `5.9 MIL/uL`**, RDW `14.3%`, Platelets `339.18 K/uL` *(incidental microcytosis with high-normal RBC and normal RDW; Mentzer index 11.1 — consider thalassemia trait vs. iron deficiency)*.

### Current Medications & Active Diagnoses
- **Medications:** Amoxicillin-clavulanate 875–125 mg PO BID × 7 days (`MedicationRequest/31674`), Excedrin PRN for headache.
- **Active Diagnoses:** Hyperthyroidism (`E05.90`), Palpitations (`R00.2`), Headache (`R51.9`), Acute frontal sinusitis (`J01.10`).

---

## 2. Interpretation of Thyroid Function Tests

- **Biochemical Pattern:** **Overt primary hyperthyroidism (thyrotoxicosis)**, characterized by a fully suppressed TSH (`<0.01 uIU/mL`) and markedly elevated Free T4 (`6.16 ng/dL`, >3.6× upper limit of normal).
- **Severity Assessment:** **Severe biochemical thyrotoxicosis** (Free T4 >3× ULN) with **symptomatic cardiovascular involvement** (sinus tachycardia at 110 bpm and palpitations). There are currently no clinical features of **thyroid storm** (patient is afebrile at 36.7 °C, normotensive at 127/80–130/81 mmHg, alert and oriented without CNS dysfunction, and without GI/hepatic decompensation).
- **Additional Labs Informing Etiology & Systemic Impact:**
  - **Negative Anti-TPO (`<1.0`):** Reduces the likelihood of Hashimoto's thyrotoxicosis ("hashitoxicosis"), though it does not exclude **Graves' disease** (anti-TPO is absent in ~20–30% of Graves' cases) or **subacute/painless thyroiditis**.
  - **Mild Hepatocellular Transaminitis (AST 58.56 U/L, ALT 79.36 U/L; normal Alk Phos and Bilirubin):** Mild transaminitis is a recognized systemic effect of thyrotoxicosis (increased hepatic metabolic demand/relative hypoxia or direct thyroid hormone toxicity), though concurrent Excedrin (acetaminophen) and amoxicillin-clavulanate may also contribute. Establishing this baseline is essential prior to initiating thionamides (methimazole/PTU), which carry hepatotoxicity risk (mild thyrotoxic transaminitis is not an absolute contraindication to methimazole and typically resolves as euthyroidism is restored).
  - **Low Serum Creatinine (`0.5 mg/dL`):** Consistent with hyperthyroidism-induced hyperfiltration (elevated GFR) and decreased skeletal muscle mass.

---

## 3. Likely Etiology, Workup, and Diagnostic Algorithm

### Differential Diagnosis
1. **Graves' Disease (Most Likely):** Leading cause of overt hyperthyroidism in a 38-year-old female, supported by marked FT4 elevation, possible left thyroid lobe enlargement, and prior history of fluctuating thyroid abnormalities.
2. **Subacute (de Quervain's) or Painless/Silent Thyroiditis:** Patient had a preceding 1-week viral/URI prodrome; destructive release of preformed thyroid hormone causes suppressed TSH and elevated FT4 with negative antibodies. Absence of anterior neck pain/tenderness argues against classic painful subacute thyroiditis, though painless thyroiditis remains in the differential.
3. **Toxic Adenoma / Toxic Multinodular Goiter:** Less likely given young age and absence of discrete palpable nodules, though possible left lobe enlargement warrants ultrasound evaluation.

### Orders Placed (`2023-09-06T21:22:00Z`)
The following `ServiceRequest` orders were placed in the EHR:
1. **TSH Receptor Antibody (TRAb)** (`LOINC 30563-1`) — `ServiceRequest/e0e10048-471d-42a0-b30c-b8f86e9b955d` (high sensitivity/specificity for Graves' disease).
2. **Thyroid-Stimulating Immunoglobulin (TSI)** (`LOINC 30564-9`) — `ServiceRequest/2d825a45-007e-4f02-86c6-bfd6231afb55` (functional stimulatory antibody confirmatory for Graves' disease).
3. **Free T3 (Triiodothyronine, Free)** (`LOINC 3051-0`) — `ServiceRequest/13c642a1-960f-46ad-bd25-3a4b54ad4923` (evaluates severity of T3 thyrotoxicosis and T3:T4 ratio).
4. **Thyroglobulin Antibody (TgAb)** (`LOINC 8099-4`) — `ServiceRequest/f64c9c7c-0a02-4de2-a3a9-4ffb317eda5d` (completes autoimmune thyroid panel given negative Anti-TPO).
5. **Referral to Endocrinology** (`SNOMED 183519002`) — `ServiceRequest/f5d2a3da-ea8a-40e8-bbf8-831671e10c14` (specialist evaluation and definitive management).
*(Note: Thyroid Ultrasound [`Procedure/31670`] was previously ordered and is pending scheduling by the patient to evaluate gland size, nodules, and Doppler vascularity.)*

### Diagnostic Algorithm if Initial Testing is Inconclusive
- **If TRAb/TSI are positive:** **Graves' disease is confirmed**; proceed with Endocrinology-guided definitive therapy (methimazole vs. radioactive iodine ablation vs. thyroidectomy).
- **If TRAb/TSI are negative AND Thyroid Ultrasound with Doppler is non-diagnostic** (e.g., equivocal vascularity or indeterminate nodules):
  1. **Exclude Pregnancy:** Obtain urine or serum β-hCG prior to nuclear medicine imaging.
  2. **Radioactive Iodine Uptake and Scan (I-123 RAIU):**
     - **Diffusely increased uptake:** Confirms antibody-negative **Graves' disease**.
     - **Focal or patchy increased uptake:** Confirms **toxic adenoma** or **toxic multinodular goiter**.
     - **Low/absent uptake (<5%):** Confirms **destructive thyroiditis** (subacute or painless) or **exogenous thyroid hormone / iodine excess** → manage supportively with beta-blockers and serial TFTs (monitor for subsequent transient hypothyroid phase).

---

## 4. Management & Follow-Up Plan

1. **Symptomatic & Rate Control:** Consider initiating a beta-blocker (e.g., **propranolol** 10–40 mg PO TID–QID, or atenolol) for sinus tachycardia (HR 110 bpm) and palpitations (no asthma/wheezing contraindication documented).
2. **Avoidance of Stimulants & Hepatotoxins:** Reinforce avoidance of caffeine and sympathomimetic decongestants. Minimize acetaminophen-containing Excedrin given mild transaminitis; repeat LFTs with Endocrinology follow-up.
3. **Reproductive Counseling:** Given childbearing age, counsel on contraception and confirm pregnancy status before any RAIU scan or antithyroid drug initiation (methimazole vs. PTU selection depends on pregnancy/trimester).
4. **Follow-Up & Return Precautions:** Expedited Endocrinology consultation and primary care follow-up. Reviewed ED precautions for **thyroid storm** (high fever, worsening tachycardia >130–140 bpm, chest pain, dyspnea, agitation/confusion, or persistent vomiting).