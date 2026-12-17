### Hematology Consultation: Iron Overload Management in Transfusion-Dependent MDS

**Patient:** `MRN3615507143` | **Sex/Age:** Female, 76 years (DOB: 1947-07-13) | **Weight:** 72.9 kg (09/30/2023)  
**Consultation Date/Time:** 2023-10-27T16:35:00+00:00  
**Consultant:** Quentin Ortiz, MD (`Practitioner/dr-quentin-ortiz`)  
**EHR Actions Completed (Branch `pb-an-hydrogen-705196a5`):**
- **Medication Order Placed:** `MedicationRequest/21916c5b-5e87-404c-b7a2-093e3baa9995` — **Deferasirox (Jadenu) 360 mg film-coated tablet**, 720 mg PO once daily.
- **Consultation Note Documented & Signed (`final`):** `DocumentReference/81659a57-2efd-423d-b9e2-056e0b1a337c` (*Hematology Consultation: Iron Overload Management in Transfusion-Dependent MDS*).

---

### 1. Clinical Status Review

#### Demographics, Comorbidities & Allergies
- **Demographics:** 76-year-old female (weight 72.9 kg on 09/30/2023; down ~10% over the prior year from 77.4 kg on 07/29/2023).
- **Relevant Comorbidities:** Hypertension, type 2 diabetes mellitus, hypothyroidism, GERD/Barrett's esophagus (prior gastric ulcer in 2010), hyperlipidemia, pulmonary hypertension (RVSP 43.4 mmHg on 10/20/2023 TTE), non-obstructive CAD with prior Type II NSTEMI in the setting of severe anemia (04/2023), chronic diastolic heart failure (HFpEF, EF 58–59%), left internal carotid artery stenosis (50–69%), peripheral arterial disease, right brachial vein DVT (07/2022, following darbepoetin; on apixaban 2.5 mg BID + aspirin 81 mg daily), left hip periprosthetic fracture (02/2023), and an incidental 2 mm unruptured cerebral aneurysm (09/2023).
- **Allergy Status:** No structured `AllergyIntolerance` record on file (`not-documented`); recent oncology progress notes list *Red blood cells* under allergies, and blood bank testing shows a positive RBC antibody screen (`Antibody Screen: POS`).

#### MDS Diagnosis & Mutation Profile
- **05/04/2019 Bone Marrow Biopsy:** 80% hypercellular marrow, **15% ring sideroblasts**, normal cytogenetics/FISH, **`SF3B1` mutation** (favorable prognosis; MDS with ring sideroblasts [MDS-RS]), BCR-ABL negative.
- **Flow Cytometry (05/21/2020 & 10/12/2021):** Classical CD14+/CD16− monocytes with dim variable CD56 expression concerning for possible **oligomonocytic chronic myelomonocytic leukemia (CMML)**; no increase in CD34+ blasts.

#### MRI Hepatic & Cardiac Iron Quantification
- **10/04/2023 MR Abdomen/Heart (Iron T2\* Deposition & Cardiac Function, `Procedure/89196`):** **Severe hepatic iron overload**; **no myocardial or splenic iron overload**.
- **Prior Comparison (01/20/2022):** Moderate hepatic iron overload (no myocardial, pancreatic, or splenic iron overload) — demonstrating **clear progression from moderate to severe hepatic iron overload** over ~21 months.
- **08/25/2021 MR Heart:** Preserved biventricular function, no wall motion abnormality, no cardiac iron overload.

#### Transfusion Burden (Blood Bank Records)
- **Blood Bank History:** **44 documented blood bank `Transfused` status records** (`LOINC|28316-8`) from 10/19/2019 through 10/21/2023 (with **69 unique blood bank unit numbers** `LOINC|14298-4` issued/crossmatched since 06/2020 and **60 transfusion procedure entries**).
- **Recent Cadence (2023):** Chronic PRBC transfusion dependence averaging ~1 unit PRBC every 2–4 weeks (most recently 09/22/2023 and 10/21/2023; Hgb `7.67 g/dL` on 10/19/2023). Total cumulative burden substantially exceeds the >20–50 unit threshold for clinically significant transfusional iron overload.

#### Current Ferritin & Iron Studies
- **Serum Ferritin:** **`1,205.58 ng/mL`** (`2023-10-19`, `Observation/94989`); peak **`1,821.12 ng/mL`** (`2023-07-20`); persistently **>1,000 ng/mL** since 04/2023.
- **Total Serum Iron:** **`144.28 µg/dL`** (`2023-10-19`, `Observation/95021`).
- **Transferrin Saturation:** **`55.36%`** (`2023-09-08`, `Observation/95389`; `76.64%` on `2023-07-27`).
- **TIBC:** `224` (`2023-04-02`, `Observation/96931`).

---

### 2. Iron Chelation Evaluation & Selection

#### Indication & Clinical Implications
- **Chelation is strongly indicated.** Per NCCN MDS guidelines, iron chelation therapy is recommended for patients with lower-risk MDS (such as *SF3B1*-mutated MDS-RS with favorable prognosis) who have received >20–25+ PRBC units (patient has >44 transfused units), have serum ferritin >1,000 ng/mL (`1,205.58 ng/mL`), and—critically—have **MRI-documented severe hepatic iron overload** that has progressed from moderate in 01/2022 to severe in 10/2023.
- **Clinical Implications:** Without chelation, progressive severe hepatic iron overload risks hepatocellular injury, hepatic fibrosis/cirrhosis, worsening insulin resistance/diabetes, and eventual extrahepatic (myocardial and endocrine) iron deposition.

#### Organ Function Assessment (10/19/2023)
- **Renal Function:** Creatinine **`0.89 mg/dL`**, BUN `26.9 mg/dL`, reported eGFR **`70 mL/min/1.73 m²`** (CKD-EPI 2021: `67.1 mL/min/1.73 m²`) — adequate for oral deferasirox initiation.
- **Hepatic Function:** AST **`24.72 U/L`**, ALT **`27.55 U/L`**, Total Bilirubin **`0.6 mg/dL`**, Albumin **`4.95 g/dL`**, Alkaline Phosphatase `111.4 U/L` (mildly above ULN 105, stable) — preserved synthetic and hepatocellular function.
- **CBC (10/19/2023):** WBC `7.53 K/µL`, Hgb `7.67 g/dL`, MCV `105.25 fL`, Platelets `400.6 K/µL` (no thrombocytopenia).

#### Comparison of Available Chelators
1. **Deferasirox — Film-Coated Tablet (`Jadenu`) [RECOMMENDED FIRST-LINE]:**
   - **Rationale:** Oral, once-daily agent with established efficacy in reducing hepatic iron concentration (LIC) and serum ferritin in transfusion-dependent MDS. **Jadenu** (film-coated tablet, taken once daily on an empty stomach or with a light meal) is strongly preferred over **Exjade** (dispersible tablet) because it has **significantly better GI tolerability** (lower rates of diarrhea, nausea, and dyspepsia)—essential given the patient's GERD/Barrett's esophagus and expressed concern regarding medication side effects.
   - **Ordered Regimen:** **Deferasirox (Jadenu) 720 mg PO once daily** (`MedicationRequest/21916c5b-5e87-404c-b7a2-093e3baa9995`). This represents a conservative starting dose (~10 mg/kg/day for 72.9 kg) to optimize GI and renal tolerability, with a plan to titrate toward the standard target of ~14 mg/kg/day (1,080 mg/day) after 4 weeks if well tolerated and ferritin/LIC remain elevated.
2. **Deferiprone (`Ferriprox`, oral TID) [CONTRAINDICATED / AVOIDED]:**
   - **Rationale:** Carries an FDA **boxed warning for agranulocytosis (1–2%) and neutropenia (~5–6%)**. It must be **avoided/contraindicated in MDS and oligomonocytic CMML** due to the risk of severe, life-threatening neutropenia/infection and confounding underlying marrow cytopenias.
3. **Deferoxamine (`Desferal`, parenteral SC/IV) [SECOND-LINE ALTERNATIVE]:**
   - **Rationale:** Safe in MDS and avoids the GI and renal toxicities of deferasirox, but requires burdensome **8–12 hour continuous subcutaneous infusions 5–7 nights/week** (plus risks of auditory/ocular toxicity and local injection-site reactions). Reserved as a second-line option if the patient cannot tolerate deferasirox or develops renal/hepatic toxicity.

---

### 3. Adjunctive Strategies to Reduce Transfusion Burden

#### Prior ESA Therapy & Endogenous EPO Level
- **Prior ESA Exposure:** Received **darbepoetin alfa 150 mcg** from 05/26/2022 to 11/17/2022, complicated by a **right brachial vein DVT** (07/22/2022, requiring ongoing apixaban).
- **Endogenous Serum EPO:** **`842.64 mIU/mL`** (`2023-04-07`, `Observation/96781`; increased from `99 mIU/mL` in 04/2019).
- **Recommendation:** **Do NOT add or restart an ESA.** With an endogenous EPO level **>500 mIU/mL**, the probability of erythroid response is <10%, and ESA re-exposure carries an unacceptable thrombotic risk given her prior DVT, CAD/prior NSTEMI, and cerebral aneurysm.

#### Response to Current Luspatercept Regimen
- **Regimen:** Initiated **luspatercept-aamt (Reblozyl)** on 12/02/2022 (1.0 mg/kg → 1.33 mg/kg → maximum **1.75 mg/kg SC q21d** since 05/27/2023; ≥13 cycles).
- **Response Assessment:** Despite >5 months at the maximum 1.75 mg/kg q21d dose, she **remains transfusion-dependent** (~1 unit PRBC every 2–4 weeks; Hgb `7.67 g/dL` on 10/19/2023), indicating **inadequate response / luspatercept refractoriness**.

#### Additional Interventions to Reduce Transfusion Requirements
1. **Repeat Bone Marrow Biopsy with Cytogenetics & Myeloid NGS:** Strongly recommend revisiting a bone marrow biopsy (last performed 05/04/2019, >4 years ago) to assess for blast progression, del(5q), or clonal evolution given luspatercept failure and prior oligomonocytic CMML features.
2. **Alternative Disease-Modifying Therapies (pending repeat BMBx):**
   - **Imetelstat** (telomerase inhibitor for ESA-refractory/ineligible transfusion-dependent lower-risk MDS) or **lenalidomide** (particularly if del(5q) is detected, with close VTE and cytopenia monitoring).
   - If progression to higher-risk MDS or CMML-2 is identified, consider a **hypomethylating agent (azacitidine or decitabine)**.
3. **Supportive & Reversible Contributors:**
   - Continue **vitamin B12** supplementation (cyanocobalamin 2,500 mcg daily).
   - Coordinate the planned **upper endoscopy (11/2023)** to exclude occult GI blood loss on apixaban + aspirin 81 mg (and review with cardiology whether aspirin 81 mg can be discontinued alongside apixaban for non-obstructive CAD to reduce bleeding risk).
   - Maintain a cardiac-appropriate transfusion threshold (**Hgb <8.0 g/dL**) given her CAD and prior Type II NSTEMI.

---

### 4. Monitoring & Follow-Up Plan

- **Renal & Hepatic Safety Labs (Deferasirox):**
  - Check **serum creatinine, eGFR, urinalysis/urine protein-to-creatinine ratio, and hepatic panel (AST, ALT, total bilirubin, alkaline phosphatase)** at baseline, **weekly for the first month** (or every 2 weeks) after initiation/dose adjustment, and **monthly** thereafter.
  - Hold or reduce dose if serum creatinine increases >33% above baseline on two consecutive visits, eGFR falls <40 mL/min/1.73 m², or transaminases exceed 5× ULN.
- **Hematologic & Iron Monitoring:**
  - **CBC with differential** monthly.
  - **Serum ferritin** monthly to track chelation response (target <1,000 ng/mL, ideally 500–1,000 ng/mL; hold/reduce dose if ferritin falls <500 ng/mL).
- **Specialty Surveillance:**
  - Baseline and annual **audiogram** and **ophthalmologic exam** (slit-lamp/fundoscopy).
- **Imaging Follow-Up:**
  - Repeat **MRI abdomen/heart (liver/cardiac T2\*)** in **12 months** to quantify hepatic LIC reduction and confirm ongoing absence of myocardial iron deposition.
- **Clinical Follow-Up:**
  - Return to Hematology clinic in **2–4 weeks** to assess medication tolerance, review early renal/hepatic labs, and discuss repeat bone marrow biopsy and next-line anemia management.