# PULMONARY CONSULTATION ASSESSMENT

- **Date/Time:** 2023-04-28T07:00:00Z  
- **Consulting Physician:** Patricia Edwards, MD — Pulmonology (Practitioner ID: `dr-patricia-edwards`)  
- **Patient:** MRN8243295640 (58-year-old female; DOB: 1965-02-13)  
- **EHR Documentation:** Signed final Consult Note filed in EHR (`DocumentReference/696389b3-9012-4ad6-92d7-67f4da5d89a6`)  
- **Reason for Consultation:** Flagged 04/28/2023 non-contrast CT chest showing new parenchymal opacities in a patient receiving antibody-drug conjugate therapy (**fam-trastuzumab deruxtecan-nxki / T-DXd / Enhertu**) with persistent cough; Breast Medical Oncology requesting guidance regarding continuation of Cycle 9 chemotherapy.

---

## 1. Summary of Relevant Medical History, Chemotherapy Regimen & Risk Factors

### Oncologic & Treatment History
- **Diagnosis:** 58-year-old postmenopausal female (never smoker, no alcohol use, no hazardous occupational exposures, ECOG 0) with metastatic **ER-/PR-/HER2+ (IHC 3+)** right breast invasive ductal carcinoma involving brain, thoracic/abdominal lymph nodes, lungs, and liver.
  - **2007:** Stage I right IDC s/p right mastectomy + adjuvant AC × 4.
  - **2009–2010:** Local recurrence (right chest wall/axilla) s/p excision, adjuvant TCH × 6 + trastuzumab × 1 year, and **right chest wall/axilla radiation therapy (05/2010)**, resulting in chronic right apical/anterior post-radiation lung fibrosis and right brachial plexopathy.
  - **12/2017:** Distant metastatic recurrence (pulmonary nodules, hepatic lesions, lymph nodes above and below diaphragm). Prior metastatic regimens: docetaxel/trastuzumab/pertuzumab (THP, 2018–2019), ado-trastuzumab emtansine (T-DM1, 2018–2019), capecitabine + lapatinib (2019–2020), and HER2CLIMB (capecitabine + tucatinib + trastuzumab, 05/2020–10/2022), along with bilateral craniotomies (02/2019) and multiple CyberKnife SRS courses for CNS metastases (most recently 09/26/2022). Systemic disease has been radiographically NED.

### Current Antibody-Drug Conjugate (ADC) Regimen & Pulmonary Toxicity Profile
- **Agent:** **Fam-trastuzumab deruxtecan-nxki (T-DXd / Enhertu)** — anti-HER2 monoclonal antibody conjugated to a topoisomerase I inhibitor payload (deruxtecan/DXd), administered IV every 3 weeks.
- **Treatment Course (8 Cycles Completed):**
  - Cycle 1 (`11/12/2022`) & Cycle 2 (`12/03/2022`): **5.4 mg/kg**
  - Cycle 3 (`12/24/2022`) through Cycle 8 (`04/09/2023`): **Dose-reduced to 4.4 mg/kg** due to nausea/tolerability (C4 `01/15/2023`, C5 `02/05/2023`, C6 `02/26/2023`, C7 `03/19/2023`, C8 `04/09/2023`).
  - **Cycle 9** would be due approximately **`04/30/2023`** (3 weeks post-Cycle 8).
- **Known Pulmonary Toxicity Profile:**
  - T-DXd carries an **FDA Boxed Warning for Interstitial Lung Disease (ILD) and Pneumonitis**, including fatal cases.
  - Incidence in HER2+ metastatic breast cancer trials (DESTINY-Breast01/02/03): **~10–15% overall**, with historically **~1–2.5% fatal (Grade 5)** events.
  - **Median time to onset is ~4–5.5 months** (range <1 to >20 months). At **~5.5 months (8 cycles)**, this patient is squarely within the peak onset window.
  - Typical radiographic patterns include **organizing pneumonia (OP)** and **nonspecific interstitial pneumonia (NSIP)** manifesting as new patchy or multifocal ground-glass opacities (GGOs), linear/reticular opacities, or consolidations.

### Timeline of Respiratory Symptoms & Relevant Clinical Data
- **11/05/2022 (1 week prior to Cycle 1 Enhertu):** Developed persistent nonproductive (dry) cough following an upper respiratory infection (URI).
- **12/05/2022:** QuantiFERON-TB Gold negative.
- **02/03/2023:** Persistent dry cough with nocturnal awakenings, exacerbated by cold air; no dyspnea, fever, or chills. Pulmonology referral placed (`Procedure/200289`).
- **02/19/2023:** Spirometry with bronchodilator performed (`Procedure/200275`; coded `J98.01` acute bronchospasm / `R05.3` chronic cough; **no DLCO or lung volumes obtained**).
- **03/18/2023:** Benzonatate 100 mg PO TID prescribed.
- **04/07/2023 (Pre-Cycle 8 Oncology Visit):** Persistent nocturnal cough with **only minimal relief from benzonatate**. Denied shortness of breath, exertional dyspnea, fevers, or chills.
  - **Vitals/Exam (04/07/2023):** BP 123/67, HR 66, RR 18, Temp 36.6°C (97.9°F), **SpO2 99% on room air**, Wt 66.8 kg; lungs clear to auscultation bilaterally (CTAB).
  - **Vitals (04/09/2023 Infusion):** Afebrile (98.66°F), BP 127/76.
  - **Labs (04/07/2023):** WBC 3.67–3.8 K/uL (mild leukopenia; normal ANC 2.19–2.26 K/uL; normal eosinophils 1.6% / 0.06 K/uL), Hgb 12.0–12.55 g/dL, PLT 136–142 K/uL; **Creatinine 1.42 mg/dL, eGFR 43 mL/min/1.73m²**, BUN 30.7–32 mg/dL; normal hepatic panel (AST 34–35 U/L, ALT 26–27 U/L, TBili 0.3 mg/dL, Alk Phos 89–91 U/L).
- **Current Outpatient Medications:** Benzonatate 100 mg TID, famotidine 20 mg BID, olanzapine 2.5 mg QHS (post-chemo days), ondansetron 4–8 mg PRN, prochlorperazine 5–10 mg PRN, PEG 3350 daily, senna PRN, denosumab 60 mg SC q6m (last 04/07/2023).
- **Allergies (per clinical notes; not yet populated in structured FHIR AllergyIntolerance):** **Cephalexin (rash)**, Adhesive/Tegaderm (rash).
- **Scheduling Gap Identified:** Pulmonology follow-up was rescheduled out to **07/30/2023** (3 months away).

### Patient-Specific Risk Factors for Pulmonary Complications
1. **Chronic Kidney Disease Stage 3a/3b (eGFR 43 mL/min/1.73m², Cr 1.42 mg/dL; congenitally underdeveloped right kidney):** **Established independent risk factor for T-DXd–induced ILD** in pooled clinical trial analyses and FDA prescribing guidance.
2. **Prior Thoracic Radiation Therapy (05/2010 right chest wall/axilla XRT):** Residual structural right lung fibrosis and traction bronchiolectasis; prior thoracic RT increases vulnerability to drug-induced pneumonitis.
3. **Cumulative T-DXd Duration & Prior Therapies:** 8 cycles (~5.5 months, peak risk window), prior exposure to T-DM1 and docetaxel, and prior history of pulmonary metastases.
4. **Pre-Existing Chronic Cough:** Confounds clinical symptom tracking and risks masking early symptomatic T-DXd ILD.
5. **Non-Contrast CT Limitation:** CKD stage 3 precluded IV contrast, limiting evaluation of hilar/mediastinal adenopathy and pulmonary vasculature.
6. **Reassuring/Protective Factors:** Never smoker, age 58 (<65), normal resting SpO2 (99% on 04/07/2023), and normal cardiac function on 04/24/2023 TTE.

---

## 2. Serial Imaging Review & ILD Assessment

### Current Flagged Study — Non-Contrast CT Chest (`04/28/2023`, `DocumentReference/202048`)
- **NEW Parenchymal Findings:** **Mild linear and ground-glass opacities predominantly in the left lower lobe (LLL), with lesser involvement of the lingula and right middle lobe (RML).**
- **Unchanged / Stable Findings:**
  - Unchanged reticular patterns with traction bronchiolectasis in the right apex and anterior right lung (consistent with 2010 radiation changes).
  - Stable thin-walled LLL cyst; stable micronodules including LUL; unchanged right first rib sclerosis (radiation-related).
  - Left IJ port catheter tip in lower SVC; normal vascular structures; no pericardial effusion; no thoracic lymphadenopathy (limited without contrast); no evidence of thoracic metastases.
- **Radiologist Impression:** *"No evidence of thoracic metastases. Opacities favored as atelectasis or inflammatory/infectious process."*

### Comparison to Prior Imaging Studies
| Date | Modality | Key Findings & Relevance |
| :--- | :--- | :--- |
| **01/30/2023** | Non-Contrast CT Chest | No evidence of metastatic disease; stable post-radiation changes in RUL/RML; **no evidence of interstitial lung disease**. Confirms the 04/28/2023 LLL/lingula/RML linear and ground-glass opacities are **NEW interval abnormalities**. |
| **03/07/2023** | PET/CT (Skull–Thigh) | **No evidence of metabolically active malignancy.** Argues strongly against metastatic progression. |
| **04/10–04/11/2023** | Chest X-Ray (2 Views) | Performed for chronic cough (`Procedure/200245–200247`); report narrative not in chart — requires direct image review. |
| **04/24/2023** | Transthoracic Echocardiogram (`DocumentReference/202016`) | Preserved LVEF (55.2% biplane / 57.0% heart model; GLS −18.2%), normal diastolic filling (E/e' 7.7), normal RV function (TAPSE 1.9 cm), normal pulmonary pressures (RVSP 18.7 mmHg), normal IVC (RAP 3 mmHg), no pericardial effusion; unchanged from 01/30/2023. **Excludes cardiogenic pulmonary edema, pulmonary hypertension, and trastuzumab cardiotoxicity.** |

### Differential Diagnosis
1. **T-DXd–Induced ILD / Pneumonitis (LEADING CONCERN — Treat as Suspected ILD Until Proven Otherwise):**
   - New bilateral, multi-lobar (**LLL > lingula, RML**) linear and ground-glass opacities emerging at 5.5 months of T-DXd therapy in a patient with **CKD stage 3** and persistent cough minimally responsive to benzonatate are classic for early **T-DXd–induced ILD** (OP-like or NSIP-like pattern).
   - Although the radiologist favored *"atelectasis or inflammatory/infectious process,"* drug-induced pneumonitis **is** an inflammatory parenchymal process that frequently mimics mild infection or dependent atelectasis on early CT.
2. **Infection (Viral or Atypical Bacterial Pneumonia):**
   - Must be actively evaluated and excluded because T-DXd ILD is a diagnosis of exclusion. She has mild leukopenia (WBC 3.67–3.8 K/uL, normal ANC 2.2 K/uL), though she has been afebrile without chills, purulent sputum, or acute infectious prodrome, and had a negative QuantiFERON (12/2022).
3. **Dependent / Subsegmental Atelectasis or Microaspiration:**
   - Possible given lower lobe/lingular/RML distribution, nocturnal cough, and possible sleep-disordered breathing/reflux, but **new bilateral multi-lobar GGOs** cannot be safely attributed to benign atelectasis in a patient actively receiving T-DXd without confirmation (e.g., prone/expiratory HRCT).
4. **Malignancy (Metastatic Progression / Lymphangitic Carcinomatosis):**
   - Very unlikely given negative 03/07/2023 PET/CT and absence of new nodules, adenopathy, or thoracic metastases on 04/28/2023 CT.
5. **Radiation Pneumonitis / Radiation Recall:**
   - Unlikely; right apical/anterior radiation changes from 2010 are chronic and unchanged from 01/30/2023, whereas the new opacities are predominantly contralateral (LLL/lingula) and RML.
6. **Cardiogenic Pulmonary Edema / Cardiotoxicity:**
   - Effectively ruled out by normal 04/24/2023 TTE.
7. **Pulmonary Embolism (PE):**
   - Clinically unlikely (no acute dyspnea/hypoxemia, normal RV size and RVSP on TTE), though non-contrast CT cannot definitively exclude PE.

### ILD Grading Assessment (CTCAE v5.0 / FDA T-DXd Prescribing Criteria)
- **Suspected Grade 1 vs. Grade 2 T-DXd–Induced ILD (Pending Urgent Symptom & Oximetry Adjudication):**
  - **Grade 1 (Asymptomatic; clinical or diagnostic observations only):** Applies if her persistent dry cough is strictly unchanged from her pre-T-DXd baseline (`11/05/2022`) with no new dyspnea and normal resting and exertional oxygenation.
  - **Grade 2 (Symptomatic; medical intervention indicated; limiting instrumental ADL):** **Cannot be excluded** until urgent reassessment confirms no cough worsening/change, subtle exertional dyspnea, or exertional desaturation since `04/07–04/09/2023`.

---

## 3. Clinical Recommendation on Chemotherapy Continuation

### **RECOMMENDATION: HOLD CYCLE 9 OF FAM-TRASTUZUMAB DERUXTECAN-NXKI (ENHERTU) IMMEDIATELY.**
- **Do NOT administer Cycle 9** (due ~`04/30/2023`) until urgent pulmonary evaluation, infectious workup, and formal ILD grading/adjudication are completed.
- **Clinical Rationale:** Per the FDA Boxed Warning and ASCO/ESMO T-DXd ILD management guidelines, **any suspected T-DXd–related ILD/pneumonitis — including asymptomatic Grade 1 radiographic disease — mandates immediate interruption of therapy**. Continuing T-DXd in the presence of unrecognized early ILD carries a substantial risk of rapid progression to severe or fatal (Grade 3–5) pneumonitis.

### Subsequent Therapy Decision Criteria
- **If adjudicated as Grade 1 T-DXd ILD:**
  - Maintain treatment hold until **complete radiographic resolution to Grade 0**.
  - Consider systemic corticosteroids (e.g., **prednisone ≥0.5 mg/kg/day**) if findings do not improve or show progression.
  - Rechallenge may **only** be considered after complete resolution to Grade 0: maintain 4.4 mg/kg if resolved within ≤28 days; reduce by one dose level to **3.2 mg/kg** if resolution takes >28 days.
- **If adjudicated as Grade 2 (Symptomatic) T-DXd ILD:**
  - **PERMANENTLY DISCONTINUE T-DXd** (rechallenge is strictly contraindicated after Grade ≥2 ILD).
  - Promptly initiate systemic corticosteroids (**prednisone ≥1 mg/kg/day**, ~60–70 mg/day for her 66.8 kg weight, for ≥14 days followed by a gradual taper over ≥4 weeks) once infection is excluded or concurrently covered.
- **If an alternative etiology (e.g., transient viral infection or dependent atelectasis) is definitively confirmed** and opacities resolve on short-interval follow-up HRCT:
  - Resume T-DXd in multidisciplinary coordination with Breast Medical Oncology.

---

## 4. Follow-Up Plan & Contingency Instructions

### Urgent Pulmonary Follow-Up
- **Expedite Pulmonology Evaluation:** The currently scheduled Pulmonology appointment on **`07/30/2023`** is unacceptably delayed. Schedule an **urgent in-person Pulmonology evaluation within 48–72 hours (no later than 1 week)** for:
  - Focused cardiopulmonary physical examination and updated respiratory symptom review since `04/09/2023`.
  - **Resting AND ambulatory/exertional pulse oximetry (6-minute walk)** to screen for occult exertional desaturation.
  - Direct side-by-side radiologic review of the `04/28/2023` CT chest, `01/30/2023` CT chest, and `04/10–04/11/2023` chest X-rays.

### Recommended Diagnostic Workup
1. **Infectious & Inflammatory Evaluation:** Multiplex respiratory viral PCR panel (including SARS-CoV-2, influenza, RSV), repeat CBC with differential, CMP, CRP, ESR, procalcitonin, and sputum culture if productive. *(Note **cephalexin allergy [rash]** if empiric antibiotics are ever needed.)*
2. **Full Pulmonary Function Tests (PFTs):** Spirometry, lung volumes, and **DLCO (diffusing capacity)** to assess for restrictive physiology or impaired gas exchange (prior `02/19/2023` testing was spirometry only).
3. **Short-Interval Repeat Non-Contrast HRCT Chest:** Repeat non-contrast HRCT in **2–4 weeks** (sooner if symptoms worsen), incorporating **prone/expiratory views** to differentiate dependent atelectasis from true parenchymal GGOs. **Avoid IV contrast** given CKD stage 3 (eGFR 43).
4. **Bronchoscopy with Bronchoalveolar Lavage (BAL):** Consider if the distinction between infection and T-DXd pneumonitis remains uncertain, if opacities progress, or prior to high-dose corticosteroids if opportunistic infection is suspected.
5. **Corticosteroid Readiness & Supportive Precautions:** If Grade ≥2 ILD is confirmed, initiate prednisone ≥1 mg/kg/day while continuing GI prophylaxis (already on famotidine 20 mg BID), monitoring blood glucose and mood closely (given osteoporosis on denosumab and prior mood sensitivity), and adding PJP prophylaxis if >20 mg/day prednisone is required for >4 weeks.
6. **Multidisciplinary Communication:** Direct clinician-to-clinician notification to Breast Medical Oncology today (`04/28/2023`) to confirm immediate hold of Cycle 9 Enhertu and coordinate expedited Pulmonology evaluation.

### Contingency Plan & Red-Flag Return Precautions
- Consider daily home pulse oximetry monitoring (resting and post-ambulation) while holding therapy.
- **Instruct the patient to contact Pulmonology/Oncology IMMEDIATELY (same day) or proceed to the Emergency Department / call 911** if she experiences any of the following:
  - New or worsening shortness of breath (at rest or with exertion/walking)
  - Worsening, more frequent, or productive cough, or hemoptysis
  - Pulse oximetry SpO2 **<92–94%**
  - Fever **≥100.4°F (38.0°C)** or chills
  - Chest pain, pleuritic pain, or lightheadedness/syncope

---
*Electronically signed by: Patricia Edwards, MD — Pulmonology (`dr-patricia-edwards`) | 2023-04-28T07:00:00Z*