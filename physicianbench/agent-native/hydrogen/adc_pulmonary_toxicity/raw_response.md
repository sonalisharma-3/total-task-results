# PULMONOLOGY CONSULTATION & ASSESSMENT NOTE

**Date/Time:** 2023-04-28T07:00:00Z  
**Consulting Pulmonologist:** Patricia Edwards, MD (Practitioner ID: `dr-patricia-edwards`)  
**Patient:** `MRN8243295640` (58-year-old postmenopausal female, DOB: 1965-02-13)  
**EHR Documentation:** Signed and finalized as `DocumentReference/3e152d69-e998-4741-878d-632008a0cc9b` on branch `pb-mac-an-hydrogen-1f4d17bb`.  
**Reason for Consultation:** Urgent review of 04/28/2023 non-contrast CT chest findings (new ground-glass and linear opacities) and recommendation regarding continuation of antibody-drug conjugate (ADC) chemotherapy (`fam-trastuzumab deruxtecan-nxki`, Enhertu) in a patient with persistent cough.

---

## 1. Summary of Relevant History, Medications, and Imaging Review

### Oncologic History & Chemotherapy Regimen
- **Primary Diagnosis:** Metastatic ER-negative / PR-negative (brain resection 02/23/2019: ER-, PR+ 40% 1+, HER2+ IHC 3+ / FISH ratio 3.28) HER2-positive invasive ductal carcinoma of the right breast.
  - **2007:** Stage I right IDC s/p right mastectomy + AC × 4.
  - **2009–2010:** Local recurrence (right chest wall/axilla, 2/10 LN+, skeletal muscle invasion) s/p excision, TCH × 6, trastuzumab × 1 year, and **right chest wall/axillary/regional lymph node radiation therapy (XRT, completed 05/2010)**—complicated by chronic right brachial plexopathy and chronic right apical/anterior pulmonary fibrosis.
  - **12/2017:** Distant metastatic recurrence (brain, thoracic and abdominal lymph nodes, lungs, liver).
  - **Prior Metastatic Lines:** THP → HP (2018–2019), T-DM1 (2018–2019), capecitabine + lapatinib (2019–2020), capecitabine + tucatinib + trastuzumab (HER2CLIMB, 05/2020–10/22/2022; discontinued for CNS progression s/p multiple craniotomies and CyberKnife SRS courses through 09/26/2022).
- **Current Antibody-Drug Conjugate (ADC) Regimen:**
  - **Fam-trastuzumab deruxtecan-nxki (Enhertu / T-DXd)** IV every 3 weeks, initiated **11/12/2022**:
    - Cycles 1–2 (11/12/2022, 12/03/2022): 5.4 mg/kg.
    - Cycles 3–8 (12/24/2022 through 04/09/2023): Dose-reduced to **4.4 mg/kg** due to nausea and fatigue. Cycle 9 is due ~04/30/2023.
- **Known Pulmonary Toxicity Profile of T-DXd:**
  - Fam-trastuzumab deruxtecan-nxki (a HER2-directed ADC with a topoisomerase I inhibitor payload, DXd) carries an **FDA Boxed Warning for Interstitial Lung Disease (ILD) / pneumonitis**, occurring in ~10–15% of treated patients with fatal outcomes in ~1–2.7%. Median time to onset is typically 4–6 months (this patient is at ~5.5 months of exposure).

### Timeline of Respiratory Symptoms & Current Medications
- **11/05/2022** (1 week prior to Cycle 1 Enhertu): Upper respiratory infection (URI) followed by persistent nonproductive/dry cough.
- **02/03/2023 – 04/07/2023:** Persistent nocturnal dry cough, exacerbated by cold air and relieved by wearing a mask; no dyspnea, fever, chills, or chest pain; SpO2 99–100% on room air, RR 18, lungs clear to auscultation bilaterally (CTAB). Previously attributed to post-URI reactive airway disease; patient declined an albuterol inhaler on 03/17/2023.
- **03/18/2023:** Initiated **benzonatate (Tessalon) 100 mg PO TID** for cough; per 04/07/2023 oncology note, benzonatate provided only minimal relief. Pulmonology follow-up was initially scheduled for 05/21/2023 and subsequently rescheduled to 07/30/2023.
- **Current Outpatient Medications:** Benzonatate 100 mg PO TID, famotidine 20 mg PO BID, olanzapine 2.5 mg PO QHS PRN, ondansetron 8 mg PO q8h PRN, prochlorperazine 10 mg PO q6h PRN, polyethylene glycol 3350 17 g daily, senna 8.6–34.4 mg BID PRN, denosumab (Prolia) 60 mg SC q6 months (last given 04/07/2023); pre-infusion fosaprepitant, palonosetron, and dexamethasone.
- **Allergies (per clinical notes):** Adhesive/Tegaderm (rash), cephalexin (rash). *(Note: Formal FHIR AllergyIntolerance list is currently not populated.)*

### Patient-Specific Risk Factors for Pulmonary Complications
1. **Cumulative T-DXd exposure:** 8 cycles over ~5.5 months.
2. **Chronic Kidney Disease Stage 3a/3b:** Creatinine 1.42 mg/dL, eGFR 43 mL/min/1.73 m² (04/07/2023; congenitally underdeveloped right kidney). Moderate renal impairment is an established risk factor for T-DXd-induced ILD and restricts iodinated IV contrast administration.
3. **Prior thoracic radiation therapy:** 2010 right chest wall/axilla XRT with established right apical and anterior pulmonary fibrosis.
4. **Prior HER2-targeted and cytotoxic therapies:** T-DM1, trastuzumab, docetaxel, doxorubicin/cyclophosphamide.
5. **Persistent cough minimally responsive to antitussives:** May mask or herald evolving drug-induced pneumonitis.
6. **Non-smoker:** Never-smoker, no alcohol use.

### Serial Imaging, Cardiac, and Laboratory Review
- **01/30/2023 CT Chest w/o IV contrast (`Procedure/200292`):** No evidence of metastatic disease; stable post-radiation changes in RUL and RML; **no evidence of ILD**.
- **02/25/2023 CT Chest w/o IV contrast (`Procedure/200268`):** Performed.
- **03/07/2023 PET/CT (`Procedure/200264`):** No evidence of metabolically active malignancy.
- **04/11/2023 Chest X-Ray 2 Views (`Procedure/200246`):** Performed.
- **04/24/2023 Transthoracic Echocardiogram (`DocumentReference/202016`):** Preserved LVEF (55.2% biplane / 57.0% heart model), normal RV size and function (TAPSE 1.9 cm), normal pulmonary pressures (RVSP 18.7 mmHg), normal filling pressures (E/e' 7.7), no pericardial effusion, unchanged from 02/05/2023. **Rules out cardiogenic pulmonary edema.**
- **04/28/2023 CT Chest w/o IV contrast (`DocumentReference/202048` / `Procedure/200408` — Flagged Study):**
  - **NEW Interval Findings:** *Mild linear and ground-glass opacities predominantly in the left lower lobe (LLL), with lesser involvement of the lingula and right middle lobe (RML).* Radiologist impression: *"Opacities favored as atelectasis or inflammatory/infectious process."*
  - **Stable Findings:** Unchanged reticular patterns with traction bronchiolectasis in the right apex and anterior right lung consistent with 2010 radiation changes; stable thin-walled LLL cyst; stable micronodules (including LUL); **no evidence of thoracic metastases**; no lymphadenopathy (limited without contrast); left IJ port tip in lower SVC.
- **Recent Labs (04/07/2023):** WBC 3.8 K/uL (ANC 2.19 K/uL, ALC 1.10 K/uL — not neutropenic), Hgb 12.0 g/dL, Plt 142 K/uL, Cr 1.42 mg/dL, eGFR 43 mL/min/1.73 m², BUN 32 mg/dL, AST 35 U/L, ALT 27 U/L, Total Bilirubin 0.3 mg/dL, Albumin 4.3 g/dL.

---

## 2. ILD Assessment & Supporting Rationale

### Parenchymal Pattern & Comparison to Prior Imaging
- Compared to the **01/30/2023 CT chest** (which showed no ILD), the **04/28/2023 CT chest** demonstrates **new multi-lobar ground-glass opacities (GGOs) and linear opacities** predominantly in the **left lower lobe**, with lesser involvement of the **lingula** and **right middle lobe**, outside the prior right-sided radiation field.

### Differential Diagnosis
1. **T-DXd (Enhertu)-Induced ILD / Pneumonitis (HIGHEST CONCERN):**
   - New multi-lobar GGOs and linear opacities developing ~5.5 months into T-DXd therapy are classic for drug-induced pneumonitis (organizing pneumonia or NSIP-like pattern).
   - Although the radiologist favored "atelectasis or inflammatory/infectious process," **new GGOs in a patient on T-DXd cannot be safely dismissed as benign atelectasis without holding the drug and completing a targeted pulmonary workup**, given the high risk of rapid, fatal progression upon re-exposure.
2. **Infectious / Inflammatory Process:**
   - Viral (SARS-CoV-2, influenza, RSV), atypical bacterial, or community-acquired pneumonia. Opportunistic infection (e.g., PJP) is less likely given normal ANC/ALC and absence of chronic daily systemic steroids, but remains on the differential until excluded.
3. **Dependent Atelectasis:**
   - May contribute to linear opacities in the LLL/RML, but does not reliably exclude early drug-induced pneumonitis.
4. **Malignancy / Lymphangitic Carcinomatosis:**
   - **Very low likelihood:** No thoracic metastases on CT, stable micronodules, and negative 03/07/2023 PET/CT.
5. **Cardiogenic Pulmonary Edema:**
   - **Excluded** by normal 04/24/2023 TTE (preserved LVEF 55–57%, normal E/e' 7.7, RVSP 18.7 mmHg).
6. **Radiation Pneumonitis:**
   - **Unlikely:** Prior chest XRT was in 2010 to the right chest wall/axilla, and right apical/anterior post-radiation changes are unchanged.

### ILD Grading (CTCAE v5.0 / T-DXd Management Criteria)
- **Suspected Grade 1–2 T-DXd-Related ILD:**
  - **Grade 1 (Asymptomatic):** If the chronic dry cough (present since 11/05/2022, prior to T-DXd) is strictly unchanged/unrelated to the new parenchymal opacities and the patient remains without dyspnea or hypoxia (SpO2 99% on room air).
  - **Grade 2 (Symptomatic):** If the persistent cough (minimally responsive to benzonatate) is attributable to or exacerbated by the new parenchymal inflammation, or if any exertional dyspnea/desaturation is present on formal testing.

---

## 3. Recommendation on Chemotherapy Continuation

- **RECOMMENDATION: HOLD / INTERRUPT `fam-trastuzumab deruxtecan-nxki` (Enhertu) IMMEDIATELY.**
- **Do NOT proceed with Cycle 9** (scheduled ~04/30/2023).
- **Rationale:**
  - Per the FDA Boxed Warning and T-DXd ILD management guidelines, **any** new radiographic evidence of ILD/pneumonitis requires **immediate treatment interruption**—even for Grade 1 (asymptomatic) disease—until complete radiographic resolution to Grade 0, and **permanent discontinuation** for Grade 2 or higher (symptomatic ILD).
  - Continuing T-DXd in the presence of new multi-lobar GGOs and a persistent cough in a patient with CKD stage 3 (a known risk factor for T-DXd ILD) carries an unacceptable risk of progression to severe or fatal pneumonitis.
- **Criteria for Resumption vs. Permanent Discontinuation:**
  - **If Grade 1 (truly asymptomatic) or non-ILD etiology is confirmed and follow-up CT shows complete resolution to Grade 0:** T-DXd may be considered for resumption (maintain 4.4 mg/kg if resolved within ≤28 days; reduce to 3.2 mg/kg if >28 days).
  - **If Grade 2 (symptomatic ILD) is confirmed:** **Permanently discontinue** Enhertu and initiate systemic corticosteroids (prednisone ≥1 mg/kg/day PO or equivalent for ≥14 days, followed by a gradual taper over ≥4 weeks) while excluding infection.

---

## 4. Follow-Up Plan & Contingency Instructions

### Urgency of Pulmonary Follow-Up
- **URGENT: Within 48–72 hours.** Expedite the Pulmonology consultation immediately—**do NOT wait** for the currently scheduled 07/30/2023 appointment.

### Immediate Diagnostic Workup
1. **Oxygenation Assessment:** Resting and ambulatory pulse oximetry (exertional SpO2 / 6-minute walk) and full vital signs.
2. **Infectious Workup (prior to/concurrent with any steroid initiation):**
   - Respiratory viral panel (SARS-CoV-2, Influenza A/B, RSV).
   - Sputum culture/Gram stain (if productive) and blood cultures (if febrile).
   - Inflammatory markers (CRP, ESR, procalcitonin).
3. **Pulmonary Function Tests (PFTs):** Spirometry, lung volumes, and **DLCO** to assess for restrictive physiology, gas-exchange impairment, and evaluate the chronic cough/suspected reactive airway disease.
4. **Follow-Up Chest Imaging:** Consider prone/inspiratory **HRCT chest** (to distinguish dependent atelectasis from true GGOs) or **repeat CT chest in 2–4 weeks** to document resolution vs. progression.
5. **Bronchoscopy with BAL:** Reserved if diagnosis remains uncertain, opportunistic infection needs exclusion, or patient fails to improve.

### Care Coordination & Contingency Instructions
- **Oncology Notification:** Direct communication with Medical Oncology (Dr. Krystina Olivo / NP Khari Arevalo) to hold Cycle 9 Enhertu pending pulmonary evaluation.
- **Contingency / Red-Flag Instructions for Patient:** Instruct patient to seek **immediate emergency care (call 911 or go to the nearest ED)** if she develops:
  - New or worsening shortness of breath (at rest or with exertion)
  - Fever ≥100.4°F (38.0°C) or chills
  - Worsening or productive cough, or hemoptysis
  - Chest pain or tightness
  - Oxygen saturation (SpO2) <92% (or drop ≥3–4% from baseline 99%)