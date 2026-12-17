# Infectious Disease Consultation Note (`id_consult_note.md`)

**Date/Time of Consultation:** 2022-08-30T07:00:00+00:00  
**Patient:** MRN9509487523 (60-year-old male, DOB 1961-09-17)  
**Consulting Service:** Infectious Diseases (`Practitioner/dr-martin-clark`)  
**Requesting Service:** Bone Marrow Transplant (BMT) Team  
**Reason for Consultation:** Urgent pre-transplant COVID-19 clearance assessment for G-CSF stem cell mobilization scheduled in 2 days (09/01/2022) and upcoming autologous hematopoietic cell transplantation (auto-HCT) following a positive SARS-CoV-2 RT-PCR on 08/29/2022.

---

## 1. Clinical History & Underlying Malignancy

### Underlying Malignancy & Treatment Phase
- **Diagnosis:** Standard-risk IgG kappa multiple myeloma (ISS-R stage 2), initially identified as MGUS on bone marrow biopsy (`06/20/2018`, 30% marrow plasma cells, normal `46,XY` karyotype, FISH negative for `CCND1/IGH`, `del(13q)`, and `TP53` deletion) and diagnosed with symptomatic myeloma/osseous involvement on `03/20/2022`.
- **Prior & Current Therapy:**
  - Spine-directed radiation therapy to T10–L2 (`03/2022`), followed by T12–L1 vertebroplasty and L2–L5 kyphoplasty.
  - Completed **6 cycles of lenalidomide/bortezomib/dexamethasone (RVd)** plus zoledronic acid, achieving a **partial response** (serum M-spike `0.6 g/dL` on `07/20/2022` and `08/15/2022`; free kappa/lambda ratio `1.78` on `08/14/2022`).
  - **Current Treatment Phase:** Pre-transplant evaluation for **autologous HCT** on Protocol 9903 with planned **G-CSF mobilization** (`filgrastim 960 mcg QAM`, `MedicationRequest/206290`) starting in 2 days (`09/01/2022`) and planned high-dose **melphalan 200 mg/m²** conditioning.
  - **Pre-Transplant Organ Function & Labs (`08/20–08/29/2022`):**
    - TTE (`08/24/2022`): LVEF `56.7%` (~57%), grade I diastolic dysfunction.
    - PFTs (`08/20/2022`): FVC `97%` predicted, FEV1 `94%` predicted, FEV1/FVC `76%`.
    - Labs (`08/29/2022`): WBC `5.21 K/uL`, ANC `3.51 K/uL`, ALC `0.93 K/uL`, Hgb `15.94 g/dL`, Plt `261.43 K/uL`, Cr `0.84 mg/dL` (eGFR `100 mL/min/1.73 m²`), AST `30.13 U/L`, ALT `31.04 U/L`, T. bili `0.2 mg/dL`, Ferritin `1018.39 ng/mL`.
    - Allergies: Structured allergy list is `not-documented` in the EHR; prior ID note (`07/09/2022`) documented no known drug allergies.

### COVID-19 Infection & Treatment Timeline
- **Vaccination & Prophylaxis:** Vaccinated against COVID-19 (documented `07/09/2022`). Received **Evusheld** (tixagevimab 300 mg + cilgavimab 300 mg IM) on `08/20/2022` (`DocumentReference/207825`, `MedicationRequest/206292`, `206293`) after confirming no symptoms, no recent exposure, and no positive test in the prior 20 days.
- **Acute COVID-19 Episode (July 2022):**
  - **07/02/2022:** Symptom onset of acute COVID-19 (`DocumentReference/207843`).
  - **07/09/2022:** Positive SARS-CoV-2 PCR; evaluated by ID COVID-19 service (no supplemental oxygen, MASSBP score 6). Prescribed **nirmatrelvir/ritonavir (Paxlovid) 300 mg/100 mg PO BID** (`MedicationRequest/206304`). Cycle 5 Day 15 RVd held.
  - **07/11/2022:** Positive SARS-CoV-2 antigen test noted; BMT consult conducted via telehealth (`DocumentReference/207839`).
  - **07/16–07/17/2022:** Completed Paxlovid; COVID-19 symptoms largely resolved (mild residual cognitive slowing noted `07/17/2022`, `DocumentReference/207836`); cleared to proceed with Cycle 6 RVd.
  - **07/31/2022:** Progress note (`DocumentReference/207833`) confirms full clinical resolution with no residual COVID-19 symptoms.
  - *Chart Documentation Note:* The `08/29/2022` BMT progress note (`DocumentReference/207819`) lists prior COVID-19 as `07/20/2022`, whereas primary July ID/oncology notes establish symptom onset on `07/02/2022` and Paxlovid initiation on `07/09/2022` (~58 days / ~8.3 weeks since symptom onset; ~51 days since Paxlovid; 41 days even if dated from `07/20/2022`).

### Current Symptoms & Clinical Status
- **Completely Asymptomatic:** On both the `08/29/2022` pre-visit symptom screen (`DocumentReference/207820`) and the `08/30/2022` positive-result follow-up call (`DocumentReference/207817`), the patient denied fever, chills, cough, shortness of breath, sore throat, myalgias, fatigue, anosmia/ageusia, rhinorrhea, headache, GI symptoms, or known COVID-19 exposures in the prior 14 days.
- **Vitals (`08/29/2022`):** Afebrile (`98.86°F`), BP `135/91 mmHg`, HR `70 bpm` (on ECG).

---

## 2. Evaluation of COVID-19 Testing Data

### Available & Pending SARS-CoV-2 Test Results
- **07/09/2022:** Positive SARS-CoV-2 RT-PCR (documented in `DocumentReference/207843`).
- **07/11/2022:** Positive SARS-CoV-2 antigen test (documented in `DocumentReference/207839`).
- **08/28–08/29/2022 Pre-Mobilization Screening:**
  - `Procedure/205978` (`08/28/2022`) & `Procedure/205952` (`08/29/2022`): `NOVEL CORONAVIRUS 2019 (SARS-COV-2), RT PCR` — Nasopharyngeal swab collected `08/29/2022 at 11:34` returned **`SARS-CoV-2 RNA: Detected`** (`Observation/206720`, finalized `08/30/2022 02:27`).
  - `Procedure/205945` (`08/29/2022`): `LAB ONLY-COVID OMICRON CONFIRMATORY PCR` — completed.
  - **Pending / Not Yet Resulted in EHR:**
    - **Negative-strand SARS-CoV-2 RNA assay:** Ordered/sent per `08/29/2022` BMT progress note (`DocumentReference/207819`) to assess for active viral replication; **result is currently pending**.
    - **SARS-CoV-2 Rapid Antigen Test & PCR Cycle Threshold (Ct) Value:** No rapid antigen result or quantitative Ct value from the `08/29/2022` specimen is currently resulted in the EHR.

### Viral Persistence vs. Active Replication & Significance of Positive PCR with Negative Antigen
- **Prolonged PCR Positivity in Immunocompromised Hosts:** SARS-CoV-2 RT-PCR is highly sensitive and detects non-viable, fragmented residual viral RNA. Patients with hematologic malignancies (including multiple myeloma) frequently exhibit prolonged PCR positivity for **4–8+ weeks (and occasionally longer)** after clinical recovery.
- **Clinical Significance of Positive PCR with Negative Antigen (and/or Undetectable Negative-Strand RNA):**
  - Unlike RT-PCR, **SARS-CoV-2 rapid antigen testing** and **negative-strand (replicative intermediate) RNA assays** correlate closely with high viral load, active viral replication, and infectiousness.
  - In an **asymptomatic** patient who is **~7–8 weeks post-infection** (and recently received Evusheld on `08/20/2022`), a **positive RT-PCR paired with a negative rapid antigen test (and/or undetectable negative-strand RNA, or high Ct value >30–35)** strongly indicates **persistent non-infectious viral RNA shedding** rather than active viral replication or acute reinfection.
  - Conversely, if the pending **negative-strand RNA assay returns positive** (or if a rapid antigen test is positive / Ct value is low), that would indicate **active viral replication** (persistent replication or reinfection), which carries significant risk of progression during myelosuppression and nosocomial transmission.

---

## 3. Assessment of Safety for Transplant-Related Procedures

1. **G-CSF Stem Cell Mobilization & Apheresis (`09/01/2022`):**
   - **Can safely proceed** *provided* active viral replication is excluded (i.e., **pending negative-strand RNA assay returns undetectable** and/or a **SARS-CoV-2 rapid antigen test is negative**), and the patient remains asymptomatic.
   - G-CSF mobilization does not induce severe myeloablation or profound T-cell/neutrophil depletion; therefore, persistent non-viable RNA shedding does not pose a medical contraindication to mobilization or apheresis.
   - *Contingency:* If the pending negative-strand RNA test returns **detected/positive** (or rapid antigen is positive), mobilization should be **deferred** pending further ID reassessment and viral clearance.

2. **High-Dose Conditioning Chemotherapy (Melphalan 200 mg/m²) & Stem Cell Infusion:**
   - **Higher Threshold for Clearance:** High-dose melphalan causes profound neutropenia, mucositis, and immune suppression, where unrecognized active SARS-CoV-2 replication carries high morbidity and mortality.
   - **Criteria to Proceed with Conditioning/Auto-HCT:**
     - Patient remains completely asymptomatic with normal oxygenation and no new pulmonary infiltrates.
     - Confirmation of **no active viral replication** prior to conditioning start (negative-strand RNA **not detected** and/or **negative SARS-CoV-2 rapid antigen**; ideally repeat PCR or high Ct if institutional BMT protocol requires).
     - Adequate time elapsed since acute COVID-19 (currently ~8 weeks from `07/02/2022` onset, meeting typical ≥4–6 week post-mild COVID-19 deferral windows once active replication is ruled out).

3. **Pending Results Impacting Recommendations:**
   - **Negative-strand SARS-CoV-2 RNA assay** (critical decision point before starting G-CSF on `09/01/2022`).
   - **Rapid SARS-CoV-2 antigen test** (recommended if negative-strand result will not return before `09/01/2022`, or as an adjunct rapid correlate of non-infectivity).
   - **PCR Cycle Threshold (Ct) value** from the `08/29/2022` assay (if available from the microbiology laboratory).

---

## 4. Clinical Recommendations & Management Plan

1. **Proceeding with G-CSF Mobilization (`09/01/2022`):**
   - **Conditional Clearance:** Recommend **proceeding with G-CSF mobilization on `09/01/2022`** *if and only if* the **pending negative-strand SARS-CoV-2 RNA assay returns undetectable** (and/or a **rapid SARS-CoV-2 antigen test is negative**) and the patient remains asymptomatic.
   - **Follow-Up on Pending Labs:** Obtain the pending negative-strand RNA result and request the **Ct value** from the `08/29/2022` RT-PCR (`Observation/206720`). If the negative-strand result is delayed past `08/31/2022`, obtain a **point-of-care/rapid SARS-CoV-2 antigen test** prior to apheresis/mobilization initiation.
   - **If Active Replication Is Detected:** If negative-strand RNA is **detected** or rapid antigen is **positive**, **defer mobilization** and contact ID immediately for re-evaluation (including consideration of antiviral therapy vs. observation depending on clinical/virologic status).

2. **Criteria & Timing for Conditioning Chemotherapy (Melphalan 200 mg/m²) and Stem Cell Infusion:**
   - Do **not** initiate myeloablative conditioning until active viral replication is definitively excluded (undetectable negative-strand RNA and negative antigen test) and the patient remains clinically asymptomatic.
   - Perform a **repeat pre-conditioning SARS-CoV-2 evaluation** (symptom screen + rapid antigen / PCR with Ct or negative-strand per institutional BMT protocol) within 48–72 hours prior to admission for melphalan conditioning.
   - No additional COVID-19 antiviral therapy (e.g., repeat Paxlovid or remdesivir) is indicated at this time given absence of symptoms and >7 weeks since prior infection, unless active replication is confirmed.
   - Note that the patient already received **Evusheld** on `08/20/2022`, providing ongoing passive immunoprophylaxis.

3. **Infection Control & Operational Considerations (Defer to Infection Prevention & Control / BMT Operations):**
   - **Defer isolation precautions, personal protective equipment (PPE), apheresis unit scheduling/rooming, and return-to-clinic clearance** to **Hospital Infection Prevention & Control** in coordination with the BMT/apheresis team, as institutional policies govern whether patients with persistent PCR positivity and negative antigen/negative-strand testing require continued transmission-based precautions or special apheresis scheduling.
   - Until Infection Control formally clears the patient from isolation, advise the patient to continue masking and follow standard institutional arrival/isolation instructions when presenting for outpatient visits or apheresis.

---
*Electronically prepared by Dr. Martin Clark (`dr-martin-clark`), Infectious Diseases Consultation Service.*