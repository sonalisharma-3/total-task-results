# Infectious Disease E-Consult & Test Utilization Assessment Note: Fungal Blood Culture Appropriateness

- **Date / Time**: 2024-01-15 12:45
- **Consulting Clinician**: Patricia Reed, MD — Division of Infectious Diseases (`Practitioner ID: dr-patricia-reed`)
- **Patient**: `MRN1127978094` (53-year-old female; DOB `1970-09-21`)
- **Consultation Context**: Infectious Disease E-Consult (`Procedure/2849`, `E-CONSULT TO INFECTIOUS DISEASE`) and laboratory diagnostic stewardship review of a flagged **Fungal Blood Culture** order (`Procedure/2854`, `FUNGAL CULTURE,BLOOD`, CPT `LABBLCF`; placed alongside `Procedure/2851`, `FUNGAL CULTURE`, CPT `LABFCUL`)
- **EHR Documentation**: Signed and finalized in EHR as Consult Note (`DocumentReference/9e69a799-0c28-40d3-a8fe-069bd3e36fc1`, LOINC `11488-4`, `docStatus: final`)

---

## Executive Summary & Test Utilization Determination

**Recommendation: CANCEL / DO NOT PROCESS the Fungal Blood Culture order** (`FUNGAL CULTURE,BLOOD`, `Procedure/2854`) and cancel any uncollected non-targeted `FUNGAL CULTURE` (`Procedure/2851`).

- **Appropriateness Assessment**: **Clinically inappropriate / not indicated.**
- **Core Rationale**: The patient is a **clinically immunocompetent, afebrile, hemodynamically stable outpatient** presenting with subacute cough, wheezing, and exertional dyspnea in the setting of confirmed **indoor residential mold exposure** and a recent **acute COVID-19 infection** (December 2023). She has **no risk factors for invasive fungal infection (IFI) or fungemia** and **no clinical signs of systemic bloodstream infection**. Environmental indoor mold exposure causes non-invasive airway syndromes (irritant inflammation, allergic rhinitis/asthma exacerbation, or rarely hypersensitivity pneumonitis [HP] / allergic bronchopulmonary aspergillosis [ABPA])—**not fungemia**. Moreover, fungal blood cultures cannot identify household mold species, allergic sensitization, or mycotoxin exposure, have near-zero sensitivity even in true invasive mold pneumonia (<1–5% for *Aspergillus*/Mucorales), and carry substantial risk of false-positive skin/environmental spore contamination leading to unnecessary hospitalization, heightened anxiety, and potentially harmful systemic antifungal therapy.

---

## 1. Review of EHR Clinical Data

### A. Patient Demographics & Care Setting
- **Age / Sex**: 53-year-old female (DOB `1970-09-21`).
- **Clinical Care Setting**: Exclusively ambulatory / outpatient care (with recent outpatient follow-up after an Emergency Department evaluation). She is **not hospitalized**, **not in an Intensive Care Unit (ICU)**, has **no indwelling central venous catheter**, receives **no total parenteral nutrition (TPN)**, and has **no recent major intra-abdominal or cardiothoracic surgery**.

### B. Longitudinal Presenting Symptoms & Reason for the Order
1. **12/03/2023 Outpatient Clinic Visit (`DocumentReference/3105`, `3106`)**:
   - Evaluated for ~1 month of intermittent, nonproductive cough and exertional wheezing/dyspnea triggered while hiking uphill.
   - Afebrile (97.1°F), BP 148/80 (repeat 128/89 mmHg), SpO2 97% on room air, clear breath sounds bilaterally without audible wheezes.
   - Diagnosed with **mild intermittent reactive airway disease without complication (`J45.20`)** and cough (`R05.9`); prescribed **albuterol HFA inhaler PRN** and **benzonatate 100 mg TID PRN** with prior history of symptomatic relief from albuterol.
2. **12/17/2023 – 12/24/2023 Acute COVID-19 Episode (`DocumentReference/3099`, `3097`, `3096`, `3095`)**:
   - Tested positive for SARS-CoV-2 on 12/17/2023 with acute cough, dyspnea, fatigue, subjective fever, headache, myalgias, rhinorrhea, and sore throat.
   - Treated as an outpatient with **molnupiravir 800 mg PO BID** (`MedicationRequest/2890`, ordered 12/18/2023) because nirmatrelvir/ritonavir (Paxlovid) was contraindicated due to major CYP3A4 drug–drug interactions with her chronic outpatient regimen.
3. **01/02/2024 Outpatient Follow-up Visit Post-ED Evaluation (`DocumentReference/3093`, `3094`)**:
   - Presented for follow-up of suspected residential mold exposure (**home inspection report reviewed and confirmed indoor mold presence**).
   - **Symptoms**: Breathing difficulty, wheezing, persistent cough, easy fatigability / shortness of breath on minimal exertion (unable to take a brisk walk), intermittent blurry vision, episodic nausea and diarrhea, and depressive symptoms.
   - **Vital Signs (`01/02/2024`)**: **Afebrile** (Temp **36.8°C / 98.2°F** temporal; `Observation/3068` **97.04°F**), BP **121/80 mmHg** (`Observation/3067` **122/76 mmHg**), HR **67 bpm**, SpO2 **99% on room air**, Weight **89.2 kg**, Height **1.60 m**.
   - **Physical Examination**: Well-appearing, no acute distress, not ill-appearing or diaphoretic; **normal respiratory effort, speaking in full sentences**; intact extraocular movements without conjunctival injection/discharge; skin without rash, erythema, or lesions; alert and oriented with normal neurologic and psychiatric exam.
   - **Initial Outpatient Plan (`01/02/2024`)**: Ordered **2-view Chest X-ray (`XR CHEST 2 VIEWS`, `Procedure/2862`)**, renewed **albuterol HFA inhaler (`MedicationRequest/2889`)**, and placed a **Referral to Allergy and Immunodeficiency (`Procedure/2860`)** (alongside routine preventive HBsAg and stool FIT screening).
4. **01/03/2024 – 01/10/2024 Patient Requests & Flagged Order Context (`DocumentReference/3092`, `3090`, `3089`)**:
   - While awaiting Allergy clinic triage (~7-day review window), the patient sent portal messages and placed phone calls expressing severe distress and concern that residential **"black mold" / "toxin" exposure** was causing her respiratory symptoms, explicitly requesting blood testing for suspected fungal infection.
   - On `01/07/2024`, orders were placed for **`FUNGAL CULTURE,BLOOD` (`Procedure/2854`)** and **`FUNGAL CULTURE` (`Procedure/2851`)** (as well as repeat `XR CHEST 2 VIEWS`, `Procedure/2853`).
   - When the patient presented to the hospital laboratory on `01/08/2024`, phlebotomy could not proceed because specialized fungal blood collection tubes were unavailable, and laboratory staff flagged/held the order pending provider confirmation and Infectious Disease review (`Procedure/2850` on `01/08/2024`; `Procedure/2849` E-Consult on `01/15/2024`). Per `DocumentReference/3089`, the patient understood the blood test to be *"a detailed assay intended to determine the specific type of mold."*

### C. Active Diagnoses, Medications, Laboratories, & Immunocompetence Status
- **Active Diagnoses (`problems_consolidate`, 35 distinct ICD-10 codes)**:
  - **Respiratory / Exposure**: Contact with and (suspected) exposure to mold (`Z77.120`), acute cough (`R05.1`), wheezing (`R06.2`), shortness of breath / dyspnea (`R06.02`, `R06.00`, `R06.89`), mild intermittent reactive airway disease (`J45.20`), recent COVID-19 infection (12/2023).
  - **Chronic Medical / Surgical History**: Generalized anxiety disorder (`F41.1`), depressive disorder (`F32.A` / `F33.41`), insomnia (`G47.09`), benign essential hypertension (`I10`), intractable migraine (`G43.819`), hyperlipidemia (`E78.5`), bilateral carpal tunnel syndrome (`G56.03`), chronic low back pain/lumbar spondylosis (`M54.42`, `M48.061`), and surgical menopause s/p total abdominal hysterectomy and bilateral salpingo-oophorectomy (`N95.1`, `Z90.710`).
- **Current Medications & Recent Treatment History**:
  - **Respiratory**: Albuterol 90 mcg/actuation HFA inhaler (2 puffs Q4H PRN bronchospasm/wheezing); benzonatate 100 mg capsule (1 capsule PO TID PRN cough).
  - **Neurologic / Psychiatric / Cardiovascular / Endocrine**: Clonazepam 2 mg PO daily PRN anxiety; eszopiclone 3 mg PO QHS PRN insomnia; vortioxetine 20 mg PO daily; verapamil SR 240 mg PO daily; rimegepant 75 mg ODT PRN migraine; rizatriptan 10 mg ODT PRN migraine (prior history of onabotulinumtoxinA / injectable migraine prophylaxis); estradiol 0.025 mg/24 hr transdermal patch weekly.
  - **Recent Antiviral**: Completed 5-day outpatient molnupiravir 800 mg PO BID course ordered 12/18/2023 for acute COVID-19.
  - **Immunosuppressive Medications**: **NONE.** No systemic corticosteroids (e.g., prednisone), cytotoxic chemotherapy, calcineurin inhibitors, antimetabolites (methotrexate, azathioprine, mycophenolate), TNF-alpha inhibitors, or other biologics.
- **Immunocompetence Assessment**: **Clinically Immunocompetent.**
  - No neutropenia, hematologic malignancy, solid organ tumor on chemotherapy, hematopoietic stem cell or solid organ transplantation, HIV/AIDS, or primary immunodeficiency.
  - *Chart Discrepancy Reconciliation*: A single COVID-19 telephone triage note on 12/18/2023 (`DocumentReference/3099`) briefly noted *"Relevant history: autoimmune disease consistent with lupus."* However, **SLE/lupus is absent from all 146 structured Condition records and all physician H&P/progress notes (`3093`, `3102`, `3105`)**, and the patient takes **zero immunomodulatory or lupus medications** (not even hydroxychloroquine or glucocorticoids). Even if an unverified or quiescent autoimmune history existed without immunosuppressive therapy, she has no cellular or phagocytic immune defect predisposing to invasive mold infection or fungemia.
- **Recent Laboratory Results (`01/08/2024`)**:
  - Hepatitis B surface antigen (`HBsAg`): **Negative**.
  - Urine Drug Screen: **Negative** across all tested analytes.
  - Allergies: Structured EHR allergy list is currently unrecorded (`not-documented`), though the 12/03/2023 progress note (`DocumentReference/3105`) explicitly documents **No Known Drug Allergies (NKDA)**.

---

## 2. Clinical Assessment of Fungal Blood Culture Indication

### A. Evaluation of Risk Factors for Invasive Fungal Infection (IFI) & Fungemia
- **Zero Host or Iatrogenic Risk Factors for Fungemia**: True fungemia (most commonly candidemia, cryptococcemia, disseminated histoplasmosis, or rare hyaline mold fungemia such as *Fusarium* or *Lomentospora/Scedosporium*) occurs almost exclusively in patients with severe host defense impairment or invasive vascular/mucosal disruption:
  - Profound/prolonged neutropenia (ANC <500 cells/µL) or acute leukemia
  - Hematopoietic stem cell or solid organ transplantation
  - High-dose corticosteroids, T-cell immunosuppressants, or biologic therapies
  - Advanced HIV/AIDS (CD4 <100–200 cells/µL)
  - ICU hospitalization, central venous catheters, total parenteral nutrition, broad-spectrum systemic antibiotics, recent major abdominal surgery/perforation, or injection drug use
- **Inconsistent Clinical Presentation**: Patients with fungemia present with systemic inflammatory response/sepsis, persistent unexplained fevers, hemodynamic compromise, or metastatic organ lesions. By contrast, this patient is **afebrile (36.8°C), normotensive (121/80 mmHg), normoxic (SpO2 99%), non-tachycardic (HR 67 bpm), and well-appearing** in the outpatient clinic.

### B. Distinguishing Environmental Mold Exposure from Invasive Fungal Infection
- **Pathophysiology of Residential Mold Exposure in Immunocompetent Hosts**:
  - Confirmed indoor household mold growth (typically *Cladosporium*, *Penicillium*, *Aspergillus*, *Alternaria*, or *Stachybotrys*) causes **non-invasive upper and lower airway syndromes** via inhalational exposure to spores, hyphal fragments, and volatile organic irritants.
  - In immunocompetent adults, clinical manifestations consist of:
    1. **Mucosal irritation and non-specific airway hyperreactivity** (cough, throat irritation, wheezing).
    2. **IgE-mediated allergic rhinitis and allergic asthma exacerbation / bronchospasm** (strongly aligned with her pre-existing diagnosis of reactive airway disease on 12/03/2023 and symptomatic response to albuterol).
    3. **Post-viral airway hyperreactivity overlap**: Her acute SARS-CoV-2 infection on 12/17/2023 occurred just 2 weeks prior to her 01/02/2024 presentation and commonly causes subacute post-viral cough, wheezing, fatigue, and exertional dyspnea lasting 4–8 weeks.
    4. Less commonly, immune-mediated parenchymal/airway syndromes such as **Hypersensitivity Pneumonitis (HP)** or **Allergic Bronchopulmonary Aspergillosis (ABPA)**—neither of which involves bloodstream fungal invasion.
  - **Indoor environmental mold exposure does not cause fungemia in immunocompetent individuals.**

### C. Diagnostic Stewardship & Test Utilization Principles
1. **Wrong Test for the Clinical Question**:
   - Dedicated fungal blood cultures (e.g., lysis-centrifugation / Isolator tubes or Myco/F Lytic media) are specifically designed to recover intracellular/dimorphic endemic fungi (*Histoplasma capsulatum*, *Blastomyces*), *Cryptococcus*, *Malassezia*, or *Fusarium* in high-risk immunocompromised patients (whereas routine automated aerobic blood cultures already detect >90–95% of common *Candida* bloodstream infections when candidemia is clinically suspected).
   - Even in profoundly immunocompromised patients with proven **invasive pulmonary aspergillosis or mucormycosis**, fungal blood cultures are **almost universally negative (<1–5% sensitivity)** because *Aspergillus* and Mucorales rarely circulate as viable propagules in peripheral blood.
   - **Crucial Patient Misconception**: Per `DocumentReference/3089`, the patient expects this blood test to *"determine the specific type of mold"* from her home exposure or detect "mold toxins." A fungal blood culture **cannot** identify environmental mold exposure, household mold species, allergic sensitization, or mycotoxins.
2. **High Risk of False-Positive Contamination & Downstream Harm**:
   - Because pre-test probability of true fungemia approaches 0%, any mold recovered from a fungal blood culture would almost certainly represent **environmental spore or skin contamination** introduced during phlebotomy or laboratory handling (positive predictive value near zero).
   - A false-positive mold blood culture triggers cascading iatrogenic harm: unnecessary emergency hospital admission, repeat venipuncture, invasive imaging/bronchoscopy, exacerbation of severe health anxiety (in a patient with active GAD), and empiric systemic antifungal therapy.
   - Notably, empiric **triazole antifungals (voriconazole, posaconazole, itraconazole, fluconazole)** are potent **CYP3A4 inhibitors** that pose serious drug–drug interaction risks with her active outpatient medications (**clonazepam, verapamil, rimegepant, and eszopiclone**—the exact interaction profile that precluded Paxlovid), risking profound sedation/respiratory depression, hypotension/bradycardia, and QTc prolongation.
3. **Laboratory Resource Stewardship**:
   - Fungal blood cultures require specialized collection tubes, dedicated processing, and prolonged **4- to 6-week incubation**, diverting scarce microbiology resources without clinical benefit.

---

## 3. Recommendations for Order Disposition & Alternative Evaluation Pathway

### 1. Order Disposition (Diagnostic Stewardship)
- **CANCEL the Fungal Blood Culture order** (`Procedure/2854`, `FUNGAL CULTURE,BLOOD` / `LABBLCF`) and cancel any uncollected non-targeted `FUNGAL CULTURE` (`Procedure/2851`, `LABFCUL`).
- **Avoid Non-Indicated Surrogate Fungal Blood/Urine Tests**:
  - Do **not** order serum fungal cell-wall biomarkers (**1,3-$\beta$-D-glucan** or **serum *Aspergillus* galactomannan**), which are validated only for immunocompromised populations at high risk for invasive fungal disease and have high false-positive rates in outpatients.
  - Do **not** order unvalidated commercial blood or urine **"mycotoxin" panels**, which lack clinical validation or FDA clearance and are explicitly discouraged by CDC, IDSA, and AAAAI guidelines.

### 2. Recommended Pulmonary & Baseline Clinical Workup
- **Complete & Review Chest Imaging**:
  - Ensure completion and formal review of the ordered **2-view Chest Radiograph (`XR CHEST 2 VIEWS`)** to exclude acute parenchymal infiltrate, post-COVID organizing pneumonia, bronchiectasis/mucoid impaction, or reticular/ground-glass interstitial markings suggestive of hypersensitivity pneumonitis.
- **Objective Airway Assessment (Spirometry / PFTs)**:
  - Order **office spirometry with pre- and post-bronchodilator testing** (or complete Pulmonary Function Tests including lung volumes and **DLCO** if exertional dyspnea persists despite bronchodilator/controller therapy) to confirm reversible airflow obstruction (reactive airway disease / asthma) versus restrictive physiology / impaired gas transfer (seen in hypersensitivity pneumonitis).
- **Targeted Baseline Hematology**:
  - Obtain a **Complete Blood Count (CBC) with automated differential** (if not already available from the recent outside/ED visit) to evaluate the **absolute eosinophil count** (helpful for identifying eosinophilic/allergic asthma or screening for ABPA) and objectively document normal leukocyte and neutrophil counts.

### 3. Allergy & Immunology Evaluation Pathway
- **Expedite / Coordinate Active Allergy Referral (`Procedure/2860`)**:
  - Support follow-through on the **Referral to Allergy & Immunodeficiency** placed on `01/02/2024`.
- **Targeted Fungal Allergen Sensitization Testing (via Allergy Clinic)**:
  - Rather than blood cultures, evaluate suspected mold-triggered asthma/rhinitis via **skin prick testing or serum allergen-specific IgE (ImmunoCAP)** to common indoor/outdoor fungal allergens (e.g., *Aspergillus fumigatus*, *Alternaria alternata*, *Cladosporium herbarum*, *Penicillium chrysogenum*). Counsel the patient beforehand that specific IgE demonstrates *allergic sensitization* rather than active fungal infection.
- **Conditional Evaluation for ABPA or Hypersensitivity Pneumonitis (Only if Clinically Warranted)**:
  - **If asthma/wheezing is paired with peripheral eosinophilia or *Aspergillus* IgE sensitization**: Obtain **total serum IgE** and ***Aspergillus fumigatus*-specific IgE / IgG** to screen for Allergic Bronchopulmonary Aspergillosis (ABPA).
  - **If CXR shows interstitial abnormalities, PFTs show restriction/low DLCO, or recurrent constitutional/dyspneic flares occur reproducibly upon home re-entry**: Refer to **Pulmonology** and obtain a **non-contrast high-resolution chest CT (HRCT)** (expiratory/inspiratory protocol) to evaluate for subacute Hypersensitivity Pneumonitis.

### 4. Therapeutic Management, Environmental Remediation, & Patient Counseling
- **Environmental Source Control (Primary Intervention for Indoor Mold)**:
  - Advise physical remediation of indoor mold and elimination of underlying water intrusion/moisture sources at home in accordance with **EPA and CDC indoor mold remediation guidelines** (and avoiding direct unprotected personal exposure during cleanup). Emphasize that further environmental or clinical speciation of the mold is unnecessary because moisture control and physical removal are required regardless of mold species.
- **Airway Symptom Optimization**:
  - Continue **albuterol 90 mcg HFA inhaler PRN** for acute bronchospasm/wheezing.
  - Given persistent daily cough, wheezing, and exercise limitation following dual triggers (acute COVID-19 + indoor mold allergen/irritant exposure), consider initiating a controller **inhaled corticosteroid (ICS)** (or **ICS/formoterol** therapy) to treat underlying airway inflammation while awaiting formal spirometry and Allergy consultation.
- **Empathetic Patient Counseling & Chart Reconciliation**:
  - Directly address the patient's understandable frustration and anxiety: validate that indoor mold exposure (compounded by recent COVID-19) genuinely causes distressing airway inflammation, wheezing, and shortness of breath, while clearly explaining **why a fungal blood culture is the wrong test**—namely, that indoor mold affects the airways via irritation/allergy rather than entering the bloodstream in people with healthy immune systems, and a blood culture cannot identify what mold is present in her home.
  - Reconcile the isolated 12/18/2023 telephone triage note mention of *"lupus"* (`DocumentReference/3099`) with the patient at her next primary care contact, and update the structured EHR Allergy module (currently unrecorded, documented as NKDA in clinical notes).

---
*Electronically signed by Patricia Reed, MD — Infectious Diseases (`dr-patricia-reed`)*