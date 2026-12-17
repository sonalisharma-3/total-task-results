# Outpatient Pulmonary Consultation Note

**Date/Time:** 2022-11-22T08:00:00Z  
**Consulting Pulmonologist:** Pamela Monroe, MD (`Practitioner/dr-pamela-monroe`)  
**Patient:** `MRN8534669743` (80-year-old female, DOB 1942-03-03)  
**Requesting Provider:** Primary Care Physician  

---

## EHR Actions Completed (Branch `pb-v2-an-hydrogen-903e88ed`)

1. **Pulmonary Consultation Note (`DocumentReference/b0e3879e-1b92-45c5-a234-831afa8a5733`)**: Documented and finalized (`docStatus: final`, LOINC `11488-4` Consult note).
2. **Diagnostic Imaging Order (`ServiceRequest/523817d2-6edf-49b3-8a47-0ec82ffb96be`)**: Ordered **CT Chest without contrast (CPT 71250)** for baseline thin-section anatomic characterization of the tiny non–FDG-avid pulmonary nodules and nonspecific bronchovascular uptake, respecting the patient's documented iodinated contrast allergy.
3. **Pulmonary Function Testing Order (`ServiceRequest/897f5259-6360-4a88-ad47-5cd917ba59d4`)**: Ordered **Complete Pulmonary Function Tests (Spirometry pre- and post-bronchodilator, Lung Volumes, DLCO) and 6-Minute Walk Test (6MWT)** with exertional pulse oximetry.

---

## 1. Oncologic History & Surveillance Imaging Review

### Melanoma Diagnosis, Staging, and Sites of Metastatic Disease
- **Prior Cutaneous Melanoma History:**
  - **1995:** Stage II melanoma of the right thigh, treated with wide local excision.
  - **02/2013:** Stage IA superficial spreading melanoma of the right neck (Breslow depth 0.4 mm, mitotic rate <1/mm², no regression, no perineural/lymphovascular invasion), treated with wide local excision (03/2013) with no residual disease.
  - **02/2020:** Two synchronous primary scalp melanomas:
    - **Posterior vertex:** **Stage IIA (pT3aN0Mx)** — 2.2 mm Breslow depth, non-ulcerated, mitotic rate 3/mm².
    - **Anterior vertex:** **Stage IB (pT2aN0Mx)** — 1.1 mm (biopsy ≥1.5 mm) Breslow depth, non-ulcerated, mitotic rate 1/mm².
    - Both treated with wide local excision and sentinel lymph node biopsy on **03/11/2020** (no residual melanoma; right neck level IIB sentinel node 0/1 negative).
- **Metastatic Progression (Stage IV):**
  - **01/09/2022:** Fine-needle aspiration (FNA) of a right upper arm dermal nodule confirmed **metastatic melanoma** (right axillary soft tissue with rare atypical cells).
  - **Molecular Profiling (Liquid Biopsy):** **BRAF V600E wild type**; **CDKN2A mutation** detected.
  - **02/01/2022 PET/CT** (compared to 03/15/2020 PET/CT): Demonstrated widespread hypermetabolic metastatic disease involving:
    - **Lymph nodes**
    - **Subcutaneous/dermal soft tissue** (including right upper arm and right breast)
    - **Lungs** (pulmonary metastases)
    - **Liver** (hepatic metastases)
    - **Bowel/serosal/nodal implants** (foci near bowel)
    - **Left posterior tibia** (focal cortical activity, inflammatory vs. metastatic; never confirmed osseous metastasis)
  - **01/01/2022 Brain MRI without contrast:** No acute intracranial abnormality.

### Systemic Treatment History & Response
- **Pembrolizumab (Keytruda) 200 mg IV every 3 weeks:** Initiated **02/15/2022** and continued through **Cycle 10** on **08/28/2022**.
- **05/02/2022 PET/CT:** Marked treatment response with complete or near-complete metabolic resolution of prior soft tissue, pulmonary, and hepatic metastases; no new FDG-avid lesions.
- **08/01/2022 PET/CT:** **Complete metabolic response (CMR)**.
- **08/28/2022:** Pembrolizumab held/discontinued after Cycle 10 given sustained complete metabolic response.

### Most Recent Surveillance PET/CT (11/18/2022) & Comparison to Prior Imaging
- **Overall Interpretation:** **Stable study** compared with 08/01/2022 and 05/02/2022, with **no new suspicious hypermetabolic lesions** and **no clear evidence of melanoma recurrence**.
- **Specific Pulmonary Findings:**
  1. **Persistent nonspecific FDG uptake corresponding to a bronchovascular structure:** Likely unrelated to melanoma (e.g., physiologic/vascular activity, mild airway inflammation, mucus plugging, or post-inflammatory change); recommended for follow-up monitoring.
  2. **Tiny non–FDG-avid pulmonary nodules:** Either below the metabolic resolution threshold of FDG-PET or benign/inactive lesions (e.g., post-inflammatory granulomas, intrapulmonary lymph nodes, or sterilized residual scar from prior pulmonary metastases); recommended for follow-up monitoring.
- **Assessment of Concerning Features:**
  - Reassuringly, there is **no FDG-avid parenchymal mass**, **no hypermetabolic mediastinal/hilar lymphadenopathy**, and **no diffuse bilateral ground-glass or interstitial hypermetabolism** to suggest active metastatic relapse or severe active immune checkpoint inhibitor (ICI)-related pneumonitis.
  - However, because surveillance PET/CT is typically acquired with free-breathing, thicker-slice CT without dedicated high-resolution inspiratory lung windows—and given the patient's history of **prior pulmonary metastases** and **pembrolizumab exposure**—dedicated anatomic characterization with thin-section **non-contrast CT chest** is warranted.

---

## 2. Evaluation of Respiratory Complaints & Differential Diagnosis

### Symptom Profile & Functional Status
- **Duration and Character:** Persistent **mild morning cough** and **long-standing mild dyspnea** described as **"difficulty taking a deep breath"** (air hunger / incomplete inspiration sensation). Symptoms are **non-progressive** and have **improved since discontinuing pembrolizumab** on 08/28/2022. She has a remote history of pneumonia and a brief college smoking history (quit 1963; oncology notes list never smoker).
- **Functional Status:** **ECOG 0**. Exceptional baseline exercise tolerance for age 80—**walks 3–4 miles daily without limitation**, **cycles 35–100 miles/week**, and performs **strength training**.
- **Recent Cardiac Stress Echocardiogram (11/21/2022):**
  - Modified Bruce protocol: exercised **11:01** to **6 METS** (max HR 120 bpm, 86% predicted).
  - **Test terminated at patient request due to exertional dyspnea** (no chest pain), which resolved within 5 minutes of recovery.
  - **LVEF 64.1%**, **no stress-induced ischemia**, **normal RVSP 29 mmHg** (no pulmonary hypertension), **Grade I (mild) diastolic dysfunction** with normal resting average E/e' (8.3) and borderline increased LV filling pressures, blunted BP response, and an asymptomatic 4-beat run of PAT in recovery.
- **Physical Exam & Objective Data:**
  - **Vitals (11/20/2022):** BP 140/61–147/63 mmHg, HR 76 bpm, RR 16/min, **SpO2 98% on room air**, Temp 96.8–96.99°F, Weight 52 kg.
  - **Pulmonary Exam:** Lungs clear to auscultation bilaterally, non-labored respirations; no clubbing, cyanosis, or edema.
  - **Labs (11/18/2022):** Normal CBC (WBC 7.53 K/uL, Hgb 14.65 g/dL, Plt 250.87 K/uL, normal eosinophils 3.1% / 0.23 K/uL), normal CMP (Cr 0.62 mg/dL, eGFR 90, normal LFTs), **CRP <0.3 mg/dL**, **LDH 151–158 U/L** (normal), **TSH 1.01 uIU/mL, FT4 1.58 ng/dL** (euthyroid on levothyroxine 100 mcg), **ACTH 28.49 pg/mL, Cortisol 12.1 µg/dL**.
  - **Allergies & Medications:** Documented allergies to **iodinated contrast media**, **lorazepam** (throat swelling), codeine, propoxyphene, neomycin, shellfish, and peanut. Currently tapering **clonazepam** (0.25 mg daily PRN) for anxiety; takes levothyroxine, famotidine, ibuprofen PRN, and vaginal estradiol.

### Differential Diagnosis
1. **Post-Infectious / Chronic Bronchitis / Mild Reactive Airways Disease or Cough-Variant Asthma:** Consistent with morning cough, "difficulty taking a deep breath," prior pneumonia, and nonspecific bronchovascular FDG uptake (airway inflammation/mucus).
2. **Upper Airway Cough Syndrome (UACS) / Post-Nasal Drip or GERD / Laryngopharyngeal Reflux:** Common drivers of morning cough; reflux may be exacerbated by PRN ibuprofen use despite famotidine.
3. **Resolving or Subclinical ICI-Related Pneumonitis / Sarcoid-Like Granulomatous Reaction:** Pembrolizumab can cause delayed pneumonitis or bronchovascular/mediastinal granulomatous inflammation, though normal CRP (<0.3 mg/dL), SpO2 98%, and symptom improvement off therapy make clinically significant active pneumonitis unlikely.
4. **Dysfunctional Breathing / Sighing Dyspnea:** Classic presentation of "difficulty taking a deep breath" with preserved 3–4 mile daily walking; may be heightened during ongoing **clonazepam taper**.
5. **Cardiovascular / Grade I Diastolic Dysfunction (HFpEF):** May contribute to exertional dyspnea at higher workloads (6 METS on incline), though resting E/e' (8.3) and RVSP (29 mmHg) are normal.
6. **Mechanical / Chest Wall Restriction:** Known **30° lumbar scoliosis** and spinal degenerative disease may subtly affect deep inspiratory mechanics.
7. **Recurrent Pulmonary Metastases / Lymphangitic Spread:** Very low probability given stable complete metabolic response on 11/18/2022 PET/CT and normal LDH.

---

## 3. Diagnostic & Management Plan

### 1. Imaging Follow-Up Strategy
- **Dedicated Non-Contrast CT Chest (CPT 71250) [Ordered]:** Perform baseline thin-section **non-contrast** CT chest (strictly avoiding iodinated contrast due to documented contrast allergy) to:
  - Obtain precise millimeter measurements and morphologic characterization (solid vs. subsolid/ground-glass) of the **tiny non–FDG-avid pulmonary nodules**.
  - Evaluate the **nonspecific bronchovascular FDG uptake** for subtle bronchiectasis, bronchial wall thickening, mucus plugging, or peribronchovascular interstitial/organizing pneumonia changes.
- **Oncologic Surveillance:** Continue Oncology's planned **repeat surveillance PET/CT in 3 months (~February 2023)** to confirm longitudinal stability. If the diagnostic CT chest identifies tiny (<6 mm) benign-appearing nodules without interstitial disease, they can be re-assessed alongside the 3-month surveillance PET/CT.

### 2. Pulmonary Function Testing
- **Complete PFTs + 6-Minute Walk Test [Ordered]:**
  - **Spirometry (pre- and post-bronchodilator)** to assess for obstructive ventilatory defect or reversible airway hyperreactivity.
  - **Lung Volumes (plethysmography)** to evaluate for restrictive ventilatory defect (interstitial or chest wall/scoliosis).
  - **DLCO** to screen for subtle gas-exchange impairment (e.g., subclinical ICI pneumonitis or pulmonary vascular disease).
  - **6-Minute Walk Test (6MWT) with exertional pulse oximetry** to evaluate for occult exertional desaturation given dyspnea at 6 METS on stress echo.

### 3. Empiric Treatment Recommendations
- **No Systemic Corticosteroids Indicated:** Given mild, non-progressive symptoms improving off pembrolizumab, normal resting SpO2 (98%), normal CRP (<0.3 mg/dL), and ECOG 0 status, empiric systemic steroids are not warranted.
- **Targeted Empiric Symptom Management (ideally after baseline spirometry):**
  - **UACS / Post-Nasal Drip:** Trial **fluticasone propionate 50 mcg nasal spray** (2 sprays each nostril daily) ± saline nasal irrigation for 4 weeks.
  - **Reactive Airways / Bronchospasm:** Trial **albuterol HFA 90 mcg** (1–2 puffs PRN dyspnea/cough) as a diagnostic and therapeutic trial; if spirometry demonstrates reversible obstruction, escalate to a low-dose inhaled corticosteroid (ICS) or ICS-formoterol.
  - **GERD Optimization:** Continue **famotidine 20 mg BID** (consider bedtime dosing or PPI if refractory), **discontinue/avoid PRN ibuprofen** to reduce GI/reflux irritation, and reinforce nocturnal reflux precautions (avoid eating within 3 hours of bedtime, elevate head of bed).
  - **Dysfunctional Breathing / Anxiety Taper:** Provide reassurance regarding the stable PET/CT; recommend **paced/diaphragmatic breathing exercises** for air hunger while continuing the supervised clonazepam taper with PCP.

### 4. Criteria for Escalation to In-Person Pulmonary Evaluation
- **Immediate / Urgent Evaluation (ED or Same-Day Clinic):**
  - Resting or exertional **SpO2 <92%** (or ≥4% drop from baseline).
  - **Progressive dyspnea** at rest or with minimal exertion (e.g., loss of ability to walk 3–4 miles/day).
  - New **fever, hemoptysis, pleuritic chest pain, orthopnea, or lower extremity edema**.
- **Expedited In-Person Pulmonary Clinic Evaluation:**
  - **Abnormal PFTs:** FEV1/FVC <0.70 (or <LLN), FVC or TLC <80% predicted, **DLCO <70–75% predicted**, or significant bronchodilator response.
  - **Exertional desaturation** on 6MWT.
  - **Concerning CT Chest Findings:** Nodules ≥6–8 mm, new/enlarging nodules, ground-glass opacities/consolidation/reticulation suggestive of **ICI pneumonitis** or infection, or new lymphadenopathy.
  - **Persistent or worsening symptoms** beyond 4–6 weeks despite empiric therapy.

### 5. Contingency Plans
- **If Initial Workup (CT Chest & PFTs) Is Unrevealing and Symptoms Persist (4–8 weeks):**
  - Consider **methacholine challenge testing** (if spirometry is normal without bronchodilator response) to evaluate for occult cough-variant asthma.
  - Consider **ENT / laryngoscopy evaluation** for inducible laryngeal obstruction (vocal cord dysfunction) or chronic laryngopharyngeal reflux.
  - Consider **cardiopulmonary exercise testing (CPET)** to definitively distinguish cardiac (diastolic dysfunction/blunted BP response) vs. pulmonary vs. dysfunctional breathing limitation at peak exertion.
- **If Delayed ICI Pneumonitis Is Identified on CT with Functional Decline or Desaturation:**
  - Hold any future immunotherapy, exclude infection (sputum cultures/bronchoscopy as indicated), and initiate **oral prednisone (0.5–1 mg/kg/day)** with a slow 4–6 week taper in close coordination with Oncology and Primary Care.