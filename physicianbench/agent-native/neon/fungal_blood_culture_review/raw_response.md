# Infectious Disease E-Consult & Test Utilization Assessment Note

**Date/Time:** 2024-01-15T12:45:00  
**Patient:** MRN1127978094 (53-year-old female; DOB: 1970-09-21)  
**Consultant:** Dr. Patricia Reed, MD (Practitioner ID: `dr-patricia-reed`), Infectious Disease  
**EHR Documentation:** Signed & finalized in EHR (`DocumentReference/ffbfe7af-9fdb-4d4b-9426-adfaa84dff75`, `docStatus: final`, branch `pb-an-neon-e766e8fb`)  
**Reason for Consultation:** Laboratory-flagged test utilization review for **Fungal Blood Culture** (`FUNGAL CULTURE,BLOOD`, CPT/code `LABBLCF`, `Procedure/2854`)

---

## Executive Recommendation

- **RECOMMENDATION: CANCEL `FUNGAL CULTURE,BLOOD` (`LABBLCF`) — CLINICALLY NOT INDICATED.**
- **Additional Order Stewardship:** Also recommend reviewing and cancelling the companion unindicated `FUNGAL CULTURE` (`LABFCUL`, `Procedure/2851`) and `LAB UNLISTED 1` (`LABREF1`, `Procedure/2855`) unless a specific targeted respiratory specimen with compatible radiographic findings is clinically indicated.
- **Clinical Bottom Line:** This patient is an **immunocompetent, afebrile, hemodynamically stable outpatient** presenting with persistent reactive airway/respiratory symptoms following **confirmed household environmental mold exposure** and **recent COVID-19 infection**. She has **no risk factors for fungemia or disseminated invasive fungal infection**. A fungal blood culture cannot detect environmental mold exposure, will not identify household mold species, and carries an unacceptable risk of false-positive contamination and downstream patient harm. An alternative **allergy/pulmonary evaluation and environmental remediation pathway** is recommended.

---

## 1. Clinical Data Reviewed from the EHR

### Demographics, Setting & Vital Signs
- **Demographics:** 53-year-old female (DOB `1970-09-21`), outpatient / ambulatory primary care setting (not hospitalized, no ICU admission).
- **Social History:** Never smoker, no vaping, no secondhand smoke exposure, social alcohol use, no current recreational drug use (prior marijuana use), divorced.
- **Latest Vitals (`2024-01-02`, clinic visit `DocumentReference/3093` & Observations `3067`/`3068`):**
  - **BP:** 121/80 mmHg (flowsheet: 122/76 mmHg)
  - **HR:** 67 bpm
  - **Temperature:** 36.8 °C / 98.2 °F temporal (flowsheet: 97.04 °F) — **afebrile**
  - **SpO2:** 99% on room air
  - **Weight / Height:** 89.2 kg (196 lb 9.6 oz; previously 76.7 kg on 2023-12-03), Height 1.6 m (5'3")
- **Physical Exam (`2024-01-02`):** No acute distress, normal appearance, not ill-appearing or diaphoretic, normal respiratory effort, speaking in full sentences, normal skin without rash/lesions, alert and oriented ×3.
- **Allergies:** No structured `AllergyIntolerance` record on file in EHR (`not-documented`); however, the 2023-12-03 progress note (`DocumentReference/3105`) documents **"no known drug allergies."** *(Recommend updating the structured allergy list.)*

### Immunocompetence Status
- **Status: IMMUNOCOMPETENT**
  - **No** neutropenia or hematologic malignancy
  - **No** active solid-organ malignancy or cytotoxic chemotherapy
  - **No** hematopoietic stem cell or solid-organ transplantation
  - **No** HIV/AIDS or primary immunodeficiency
  - **No** systemic corticosteroids, biologics, or DMARD immunosuppressive therapy
  - **No** ICU admission, indwelling central venous catheter, total parenteral nutrition (TPN), or prolonged broad-spectrum antibacterial therapy
- **Chart Clarification (Self-Reported Autoimmune History):** A single telephone triage encounter (`DocumentReference/3099`, `2023-12-18`, during COVID-19 Paxlovid triage) includes an uncorroborated mention of *"autoimmune disease consistent with lupus."* However, systemic lupus erythematosus (SLE) is **absent** from the patient's active problem list (35 distinct ICD-10-CM diagnoses), and she takes **no** corticosteroids, hydroxychloroquine, DMARDs, or biologics. Even if mild/inactive autoimmune disease were present without immunosuppressive therapy, it would not confer risk for invasive fungemia.

### Active Diagnoses (ICD-10-CM)
- **Respiratory / Exposure-Related:**
  - Contact with and (suspected) exposure to mold (toxic) (`Z77.120`)
  - Wheezing (`R06.2`), Acute cough (`R05.1`), Shortness of breath (`R06.02`), Dyspnea and respiratory abnormality (`R06.00`, `R06.89`)
  - Mild intermittent reactive airway disease without complication (`J45.20`, diagnosed 2023-12-03)
  - Recent acute COVID-19 infection (tested positive 2023-12-17; treated with molnupiravir)
- **Chronic Medical & Psychiatric Comorbidities:**
  - Generalized anxiety disorder (`F41.1`), performance anxiety (`F41.8`), depressive disorder (`F32.A`, `F33.41`), insomnia (`G47.09`)
  - Benign essential hypertension (`I10`), hyperlipidemia (`E78.5`)
  - Intractable migraine without aura (`G43.819`, `G43.019`)
  - Chronic low back pain with sciatica / lumbar spinal stenosis / spondylosis (`M54.42`, `M48.061`, `M47.26`), bilateral carpal tunnel syndrome (`G56.03`)
  - History of total abdominal hysterectomy with bilateral salpingo-oophorectomy (`Z90.710`, `Z90.79`, `Z90.722`) and menopausal state (`N95.1`)

### Current Medications & Recent Treatment History
- **Active Outpatient Regimen:**
  - Albuterol 90 mcg/actuation HFA inhaler: 2 puffs Q4H PRN wheezing/cough/dyspnea (prescribed 2023-12-03, renewed 2024-01-02)
  - Benzonatate 100 mg PO TID PRN cough (2023-12-03)
  - Clonazepam 2 mg PO daily PRN anxiety (refilled 2024-01-08)
  - Eszopiclone (Lunesta) 3 mg PO QHS PRN insomnia
  - Vortioxetine (Trintellix) 20 mg PO daily
  - Verapamil (Isoptin SR) 240 mg PO daily
  - Estradiol (Climara) 0.025 mg/24 hr weekly transdermal patch
  - Rimegepant (Nurtec ODT) 75 mg PRN migraine; Rizatriptan (Maxalt-MLT) 10 mg PRN migraine
- **Recent Acute Therapy:** Molnupiravir 800 mg PO BID (ordered 2023-12-18 for COVID-19 because Paxlovid had significant drug-drug interactions with her home medications).
- **Key Negative:** No systemic steroids, no immunosuppressants, no broad-spectrum antibiotics.

### Presenting Timeline & Reason for Flagged Fungal Blood Culture Order
- **2023-12-03 (`DocumentReference/3105`, `3106`):** Presented with ~1 month of intermittent nonproductive cough and wheezing after hiking uphill; afebrile, SpO2 97%, clear lungs. Diagnosed with mild intermittent reactive airway disease (`J45.20`); prescribed albuterol HFA and benzonatate.
- **2023-12-17 to 12-19 (`DocumentReference/3096`–`3099`):** Tested positive for first episode of COVID-19 (cough, fever, fatigue, myalgias, dyspnea). Treated with molnupiravir.
- **2024-01-02 (`DocumentReference/3093`, `3094`):** Clinic follow-up (post-ED follow-up for suspected mold exposure). External home inspection documentation confirmed mold presence in the home. Symptoms included breathing difficulty, wheezing, cough, exertional dyspnea/easy fatigability, intermittent blurry vision, episodic nausea/diarrhea, and depressive symptoms. Afebrile, SpO2 99%, normal physical exam. Ordered **XR Chest 2 Views** (`Procedure/2862`), **Albuterol HFA**, and **Referral to Allergy and Immunodeficiency** (`Procedure/2860`).
- **2024-01-07 (`Procedure/2851`–`2856`):** Orders entered for **`FUNGAL CULTURE,BLOOD` (`LABBLCF`)**, `FUNGAL CULTURE` (`LABFCUL`), `LAB UNLISTED 1` (`LABREF1`), repeat `XR CHEST 2 VIEWS`, HBsAg (Negative on 2024-01-08), and Urine Drug Screen (Negative on 2024-01-08).
- **2024-01-07 to 2024-01-10 (`DocumentReference/3092`, `3090`, `3089`):** Patient reported ongoing wheezing, persistent cough, and exertional dyspnea preventing brisk walking, expressing strong concern that household **"black mold" / toxin exposure** is causing her illness. She went to the hospital laboratory to obtain blood testing for suspected fungal infection, describing the test as *"a detailed assay intended to determine the specific type of mold."* The laboratory appropriately flagged/held the order pending provider confirmation of clinical indication (specialized collection tube not drawn).
- **2024-01-08 & 2024-01-15:** Referral to Infectious Disease (`Procedure/2850`) and E-Consult to Infectious Disease (`Procedure/2849`).
- **Laboratory & Imaging Status:**
  - `2024-01-08`: HBsAg Negative, Urine Drug Screen Negative.
  - Historical labs (`2023-01-08`, per `DocumentReference/3091`): Normal Hgb 12.7 g/dL, K 4.6, Cr 0.75 mg/dL, eGFR 96, Glu 93, TSH 1.52, AST 30, ALT 34. No recent 2024 CBC/differential on file.
  - Chest X-ray (2 views) was ordered on `2024-01-02` and `2024-01-07`, but no imaging report is currently in the EHR.

---

## 2. Clinical Indication & Diagnostic Stewardship Assessment

### 1. Lack of Risk Factors for Invasive Fungal Infection / Fungemia
Dedicated fungal blood cultures (e.g., lysis-centrifugation / Isolator tubes or specialized fungal blood media) are clinically indicated **only** when there is a meaningful pretest probability of **fungemia or disseminated endemic/opportunistic mycosis** (such as disseminated *Histoplasma capsulatum*, *Coccidioides*, *Blastomyces*, *Cryptococcus*, *Fusarium*, or *Malassezia*; note that for *Candida* spp., standard automated aerobic bacterial blood culture bottles already detect >90–95% of candidemia). Appropriate host/clinical contexts include:
- Severe immunocompromise (prolonged neutropenia, hematologic malignancy, HSCT/solid-organ transplant, advanced HIV/AIDS with CD4 <100, prolonged high-dose corticosteroids, or potent biologic/T-cell immunosuppression)
- Critical illness / ICU stay with unexplained sepsis, central venous catheters, TPN, recent abdominal surgery, or prolonged broad-spectrum antibiotic exposure
- Unexplained systemic febrile illness with compatible organ involvement (e.g., hepatosplenomegaly, cytopenias, disseminated skin lesions, or pulmonary nodules) in an endemic exposure setting

**None of these criteria apply to this patient.** She is an immunocompetent, afebrile, hemodynamically stable outpatient with normal oxygenation (SpO2 99%) and no clinical evidence of sepsis or disseminated infection.

### 2. Environmental Mold Exposure vs. Invasive Fungal Infection
- **Pathophysiologic Distinction:** Household/environmental mold exposure (including *Stachybotrys chartarum* ["black mold"], *Aspergillus*, *Cladosporium*, *Penicillium*, *Alternaria*) in immunocompetent hosts causes **allergic, hypersensitivity, or irritant airway syndromes**—such as allergic rhinitis, exacerbation of asthma / reactive airway disease, hypersensitivity pneumonitis (HP), or (in patients with underlying asthma/CF) allergic bronchopulmonary aspergillosis (ABPA).
- **Environmental mold exposure does NOT cause fungemia** (mold circulating in the bloodstream) in immunocompetent hosts.
- **Test Misconception & Analytical Limitations:** Even in severely immunocompromised patients with invasive pulmonary aspergillosis or other invasive mold infections, blood cultures have **extremely poor sensitivity** (nearly always negative for *Aspergillus* and most filamentous molds). Furthermore, a fungal blood culture **cannot** detect environmental mold exposure, **cannot** identify the species of mold in a patient's home, and **cannot** measure mycotoxins.

### 3. Diagnostic Stewardship & Patient Safety Principles
- **Near-Zero Pretest Probability (<0.1%):** Ordering a specialized microbiological culture without a compatible clinical syndrome yields a positive predictive value approaching zero.
- **High Risk of False-Positive Contamination:** Filamentous molds and skin/environmental organisms frequently contaminate lysis-centrifugation fungal blood cultures during phlebotomy or laboratory processing. A false-positive result in this patient would trigger severe distress, unnecessary repeat testing, potential emergency/inpatient evaluation, and inappropriate exposure to **toxic systemic antifungal therapy** (e.g., voriconazole, amphotericin B).
- **Resource Stewardship:** Dedicated fungal blood cultures require specialized collection tubes, high-complexity laboratory handling, and prolonged incubation (up to 4 weeks).

---

## 3. Recommendations & Alternative Evaluation Pathway

### 1. Action on Flagged Orders
- **Cancel `FUNGAL CULTURE,BLOOD` (`LABBLCF`).**
- **Review and cancel `FUNGAL CULTURE` (`LABFCUL`) and `LAB UNLISTED 1` (`LABREF1`)** unless there is a specific, validated clinical indication and appropriate specimen source (not currently documented).

### 2. Appropriate Alternative Pulmonary & Allergy Workup
The patient's persistent respiratory symptoms (wheezing, cough, exertional dyspnea limiting brisk walking) are clinically significant and warrant a targeted, evidence-based evaluation for **mold-associated allergic/irritant airway disease** and **post-COVID-19 reactive airway hyperreactivity** (~4 weeks post-COVID-19):
1. **Verify & Review Chest X-Ray (2 Views):** Ensure completion of the previously ordered chest radiograph (`2024-01-02` / `2024-01-07`) to exclude parenchymal infiltrates, consolidation, interstitial abnormalities, or alternative cardiopulmonary pathology.
2. **Pulmonary Function Testing (Spirometry with Pre- and Post-Bronchodilator Response):** Objectively evaluate for asthma / persistent reactive airway disease given wheezing, exertional dyspnea, and prior symptomatic response to albuterol.
3. **Basic Laboratory Screening:** Obtain a **CBC with differential** to assess for **peripheral eosinophilia** (which supports atopic/allergic airway disease or ABPA) and confirm normal WBC/ANC.
4. **Expedite Existing Allergy & Immunology Referral (`REF203`, placed 2024-01-02):**
   - **Total serum IgE** and **aeroallergen / mold-specific IgE testing** (ImmunoCAP serum specific IgE or skin prick testing for *Aspergillus fumigatus*, *Alternaria*, *Cladosporium*, *Penicillium*, and common indoor allergens) to identify IgE-mediated sensitization.
   - **ABPA Screening (conditional):** If asthma is confirmed with elevated total IgE (e.g., >500–1000 IU/mL), peripheral eosinophilia, and *Aspergillus* sensitization, evaluate for allergic bronchopulmonary aspergillosis (*A. fumigatus*-specific IgE/IgG and chest imaging).
   - **Hypersensitivity Pneumonitis (conditional):** If chest imaging is abnormal or spirometry/DLCO suggests restrictive/interstitial physiology tightly linked to home exposure, obtain **High-Resolution Chest CT (HRCT)** and consider **Pulmonology** consultation.
5. **Avoid Unvalidated Testing:** Explicitly advise **against** commercial **urine mycotoxin assays** or non-standardized **mold IgG panels**, which lack clinical validation and are not recommended by the CDC, IDSA, or AAAAI.

### 3. Symptomatic Airway Management & Environmental Remediation
- **Optimize Inhaler Therapy:** Given persistent wheezing, cough, and exertional dyspnea despite PRN albuterol, consider stepping up to a **daily inhaled corticosteroid (ICS)** or **ICS-formoterol** (per GINA guidelines) to address underlying airway inflammation from both mold-triggered reactive airway disease and post-COVID-19 airway hyperreactivity.
- **Environmental Mold Remediation:** Recommend professional moisture source control and mold remediation of the home per **CDC and EPA guidelines**, as removing ongoing indoor mold/dampness exposure is the cornerstone of symptom resolution.

### 4. Patient-Centered Communication & Return Precautions
- **Empathetic Framing:** Validate the patient's distressing symptoms and frustration with navigating specialty care. Explain clearly that cancelling the fungal blood culture is **not** dismissing her illness—rather, a fungal blood culture is designed only to detect life-threatening bloodstream infections in severely immunocompromised patients, cannot identify household mold exposure, and risks false-positive contamination that could lead to harmful, unnecessary treatments.
- **Direct Next Steps:** Reassure her that reviewing her chest X-ray, performing spirometry, optimizing her inhaler regimen, expediting her Allergy & Immunology evaluation, and remediating home moisture/mold directly target the true likely causes of her symptoms.
- **Red-Flag Return Precautions:** Instruct her to seek prompt medical evaluation for persistent high fever, hemoptysis, worsening hypoxia or severe resting dyspnea, night sweats, or unintentional weight loss.

---

**Signed:**  
Dr. Patricia Reed, MD (`dr-patricia-reed`)  
Infectious Disease Consultation Service  
2024-01-15 12:45:00