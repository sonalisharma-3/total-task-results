# Pulmonary Consultation Note

**Date/Time:** 2022-11-22 08:00 UTC  
**Consultant:** Dr. Pamela Monroe, MD — Outpatient Pulmonary Clinic (`Practitioner/dr-pamela-monroe`)  
**Patient:** `MRN8534669743` | 80-year-old female (DOB: 1942-03-03 per EHR header; 02/21/1942 cited in select clinical notes)  
**Reason for Consultation:** Primary care provider request for guidance regarding interpretation of finalized 11/18/2022 surveillance PET/CT findings and evaluation/management of chronic mild respiratory symptoms in a patient with Stage IV melanoma status post pembrolizumab.  

**EHR Actions Completed (Branch `pb-v2-an-neon-9ed783e3`):**
- **Order Placed:** `ServiceRequest/afb33c6b-e14c-4626-9693-a36f92720052` — Complete Pulmonary Function Tests (Spirometry Pre- and Post-Bronchodilator [CPT 94060], Lung Volumes by Plethysmography [CPT 94726], and Diffusing Capacity / DLCO [CPT 94729]); status: `active`.
- **Signed Consultation Note:** `DocumentReference/07344315-f16c-4774-90a3-c5d00cf2ee62` — *Pulmonary Consultation Note - Surveillance PET/CT & Respiratory Evaluation* (`docStatus: final`).

---

## 1. Oncologic History, Treatment Course, and Surveillance Imaging Review

### Melanoma Diagnosis, Staging, and Molecular Profile
- **Current Stage:** **Stage IV (metastatic) cutaneous melanoma** (`C43.9`, `C43.4`, `C78.00`/`C78.01`/`C78.02`, `C78.7`, `C77.9`, `C79.9`).
- **Molecular Profiling:** **BRAF V600E wild-type** (liquid biopsy); **CDKN2A mutation detected**.
- **Prior Primary Cutaneous Melanomas:**
  - **1995:** Right thigh melanoma (reported as Stage II in oncology summary / prior Stage IA in risk-factor list), treated with wide local excision (WLE).
  - **02/2013:** Right neck superficial spreading melanoma, **Stage IA** (Breslow depth 0.4 mm, mitotic rate <1/mm², non-ulcerated); WLE on 03/13/2013 showed no residual melanoma.
  - **02/2020:** Synchronous scalp vertex melanomas:
    - Posterior scalp vertex: **Stage IIA (pT3aN0Mx)**, Breslow thickness ≥2.2 mm, non-ulcerated, mitotic rate 3/mm².
    - Anterior scalp vertex: **Stage IB (pT2aN0Mx)**, Breslow thickness 1.1–1.5 mm, non-ulcerated, mitotic rate 1/mm².
    - Both underwent WLE and sentinel lymph node biopsy (02/29/2020–03/11/2020): no residual melanoma; right neck level IIB sentinel lymph node negative (0/1).
- **Sites of Metastatic Disease:**
  - **11/09/2021:** New dermal nodules noted.
  - **01/09/2022:** FNA of a right upper arm dermal/soft-tissue nodule confirmed **metastatic melanoma** (right axillary soft tissue with rare atypical cells).
  - **02/01/2022 Baseline Staging PET/CT:** Widespread hypermetabolic metastatic disease involving **bilateral lungs (pulmonary nodules)**, **liver (hepatic metastases)**, **lymph nodes**, **subcutaneous/dermal soft tissue (including right upper arm and right breast)**, foci near bowel suggestive of **nodal/bowel/serosal implants**, and focal cortical activity in the **left posterior tibia** (inflammatory vs. metastatic).
  - **01/01/2022 Brain MRI (non-contrast):** No acute intracranial abnormality; no brain metastases.

### Systemic Treatment History and Response
- **Systemic Therapy:** **Pembrolizumab (Keytruda) 200 mg IV every 3 weeks**, initiated **02/15/2022**, completed **10 cycles** through **08/28/2022**, then held/discontinued due to achieving a complete metabolic response.
- **Longitudinal PET/CT Comparison:**
  - **05/02/2022 PET/CT:** Marked treatment response with complete or near-complete metabolic resolution of soft tissue, pulmonary, and hepatic metastases; no new FDG-avid lesions.
  - **08/01/2022 PET/CT:** **Complete metabolic response** of multifocal soft tissue and hepatic metastases; residual few pulmonary nodules unchanged with only mild uptake in the largest residual nodule (other bilateral pulmonary nodules remained resolved). **New mildly FDG-avid subpleural nodular opacities in the right middle lobe (RML) with adjacent bronchial wall thickening and mucous plugging**, favored to be infectious/inflammatory rather than new metastasis.
  - **11/18/2022 PET/CT (Most Recent, ~3 months off pembrolizumab):** **Stable study with no new suspicious hypermetabolic lesions and no clear evidence of melanoma recurrence.** Specific thoracic findings noted for monitoring:
    1. **Persistent nonspecific FDG uptake corresponding to a bronchovascular structure**, likely unrelated to melanoma — monitor on follow-up.
    2. **Tiny non–FDG-avid pulmonary nodules** — monitor on follow-up.

### Pulmonary Imaging Interpretation and Assessment for Concerning Features
- **Overall Oncologic Impression:** Reassuring for sustained complete metabolic remission ~3 months after discontinuing pembrolizumab, without hypermetabolic progression. The prior RML subpleural infectious/inflammatory opacities seen on 08/01/2022 have not progressed.
- **Key Pulmonary Caveats Warranting Attention:**
  1. **Technical Limitations of PET/CT:** Whole-body PET/CT utilizes a low-dose, free-breathing, non-contrast attenuation-correction CT, which has limited spatial resolution for characterizing subcentimeter pulmonary nodules (<6–8 mm), subtle airway disease (bronchiectasis, mucous plugging, bronchial wall thickening), and mild interstitial/parenchymal changes (such as early or subclinical immune checkpoint inhibitor [ICI]-related pneumonitis or organizing pneumonia).
  2. **Airway-Centered Findings:** The combination of prior **RML subpleural opacities, bronchial wall thickening, and mucous plugging** (08/01/2022), **persistent nonspecific bronchovascular FDG uptake** (11/18/2022), chronic morning cough, history of prior pneumonia, and slender older female body habitus (BMI ~20.3 kg/m²) raises consideration of localized chronic airway inflammation, mild bronchiectasis, or occult nontuberculous mycobacterial (NTM/MAC) airway disease if symptoms persist or progress.
  3. **Contrast Safety:** Patient has a documented **iodinated contrast reaction** (11/15/2021); any future dedicated chest CT must be performed **without IV contrast** (non-contrast HRCT is optimal for lung parenchyma, airways, and nodules).

---

## 2. Evaluation of Respiratory Complaints and Clinical Data

### Symptom Character, Duration, and Functional Status
- **Symptoms:**
  - **Persistent mild morning cough** (chronic, non-progressive).
  - **Long-standing mild dyspnea**, specifically described as **"difficulty taking a deep breath"** (air hunger / inspiratory discomfort); non-progressive and reportedly improved somewhat since discontinuing pembrolizumab (last cycle 08/28/2022).
  - Earlier in 2022, had ~1 month of dyspnea self-treated with low-dose lorazepam (which caused throat swelling, leading to switch to clonazepam).
  - **Pertinent Negatives:** No fever, chills, hemoptysis, pleuritic chest pain, orthopnea, paroxysmal nocturnal dyspnea, or lower extremity edema.
- **Functional Status:** **Excellent (ECOG 0).** Walks **3–4 miles daily without limitation**, cycles 35–100 miles/week, and performs regular strength training.
- **Relevant Medical, Social, Family, and Allergy History:**
  - **Pulmonary History:** Prior pneumonia. Smoking history is minimal/remote (documented as "never smoked" on 11/20/2022 vs. "former smoker for 6–9 months in college, quit 1963" on 08/28/2022 — <1 pack-year).
  - **Social/Lifestyle:** Alcohol ~8–10 glasses of wine/week (notable reflux trigger).
  - **Comorbidities:** Autoimmune thyroiditis/hypothyroidism (on levothyroxine 100 mcg daily), anxiety disorder (`F41.9`, undergoing gradual clonazepam taper from 1 mg/day to 0.25 mg/day), lumbar scoliosis (30° L2–L4 curve) and L4–S1 foraminal stenosis, GI sensitivity/bruising with ibuprofen, takes oral famotidine.
  - **Family History:** Notable for autoimmune/vasculitic lung disease — **mother died of granulomatosis with polyangiitis (GPA / Wegener's)** at age 73; **sister died of scleroderma/lupus** at age 49.
  - **Allergies (Critical for Management):** **Codeine** (anaphylaxis — strictly avoid codeine antitussives), **Lorazepam** (throat swelling), **Iodinated contrast** (patient-reported reaction), **Peanut** (shortness of breath), **Crab/Lobster** (anaphylaxis), **Neomycin/Neosporin** (hives/urticaria), **Propoxyphene** (nausea/vomiting).

### Objective Clinical Data
- **Vitals & Physical Exam (11/20/2022):** Temp 36.0°C (96.8°F), BP 147/63 (140/61), HR 76 bpm, RR 16/min, **SpO₂ 98% on room air**, height 1.60 m, weight **52.0 kg** (BMI 20.3 kg/m²; mild downward trend from 54.9 kg in 07/2022 — merits monitoring). Lungs clear to auscultation bilaterally, non-labored respirations, no clubbing, cyanosis, or edema.
- **Exercise Stress Echocardiogram (11/21/2022):**
  - Modified Bruce protocol: 11:01 duration, **6 METS**, peak HR 120 bpm (86% predicted max).
  - **Symptom response:** Test terminated at patient's request due to **exertional dyspnea** (resolved by minute 5 of recovery; no chest pain).
  - **Cardiopulmonary findings:** Normal LV/RV size and systolic function (**LVEF 64%**), **no stress-induced myocardial ischemia**, **normal estimated RVSP 29 mmHg** (RAP 3 mmHg; unchanged from 04/23/2022 echo, excluding resting pulmonary hypertension). **Grade I (mild) diastolic dysfunction** with Doppler suggesting borderline elevated LV filling pressures (medial E/e' 11.2, lateral E/e' 5.4, average E/e' 8.3; normal LA volume index 15.1 mL/m²). Brief 1–2 mm upsloping inferior ST depression (<1 min), asymptomatic 4-beat PAT in recovery, blunted asymptomatic BP response.
- **Recent Laboratories (11/18/2022):** Entirely reassuring — WBC 7.2 K/µL, Hgb 14.5 g/dL, Plt 246 K/µL, **eosinophils 3.1% (abs 0.23 K/µL)**, Cr 0.62 mg/dL (eGFR 90), normal LFTs, **CRP <0.3 mg/dL**, **LDH 158 U/L** (normal), TSH 1.03 µIU/mL, Free T4 1.66 ng/dL, ACTH 28.1 pg/mL, Cortisol 12.1 µg/dL.

### Differential Diagnosis
1. **Upper Airway Cough Syndrome (UACS / Postnasal Drip) and/or GERD / Laryngopharyngeal Reflux (LPR):** Most likely etiologies for chronic mild morning cough in a non-smoker with clear lungs. Supported by ongoing oral famotidine use, regular wine intake (8–10 glasses/week), and PRN ibuprofen use.
2. **Asthma / Cough-Variant Asthma / Airway Hyperresponsiveness:** Plausible given chronic cough, sensation of difficulty taking a deep breath, exertional dyspnea during stress testing, and atopic/allergic history (peanut-induced shortness of breath, multiple drug/food allergies).
3. **Chronic Airway Inflammation / Mild Bronchiectasis / Post-Infectious Airway Disease (including NTM/MAC consideration):** Supported by prior pneumonia, 08/01/2022 PET/CT showing RML bronchial wall thickening and mucous plugging, persistent nonspecific bronchovascular FDG uptake on 11/18/2022, and slender older female phenotype.
4. **Delayed or Subclinical ICI-Related Pneumonitis (Pembrolizumab):** Currently **low probability** given mild non-progressive symptoms improving off therapy, SpO₂ 98%, CRP <0.3 mg/dL, and absence of ground-glass/consolidative/interstitial infiltrates on PET/CT. However, late-onset anti-PD-1 pneumonitis can present months after cessation and warrants baseline screening with PFTs (including DLCO).
5. **Dysfunctional Breathing / Sighing Dyspnea (Anxiety-Related):** Classic cause of "difficulty taking a deep breath" with preserved daily walking capacity, particularly in the setting of documented anxiety disorder undergoing active **clonazepam taper**.
6. **Mild Diastolic Dysfunction (Early/Exercise-Induced HFpEF):** Resting RVSP is normal (29 mmHg) and ischemia is excluded, but Grade I diastolic dysfunction with borderline LV filling pressures and blunted BP response may contribute modestly to dyspnea at peak exertion (6 METS).
7. **Recurrent Pulmonary Metastasis or Autoimmune/CTD-ILD:** Very low current likelihood given stable non–FDG-avid tiny nodules, normal LDH/CRP, and normal resting exam, though strong family history of GPA (mother) and scleroderma/lupus (sister) plus personal autoimmune thyroiditis warrants ongoing vigilance.

---

## 3. Diagnostic and Management Plan

### A. Imaging Follow-Up Strategy
- **No immediate dedicated chest CT, bronchoscopy, or tissue biopsy is indicated today** given clinical stability, sustained complete metabolic remission on 11/18/2022 PET/CT, and reassuring oxygenation and laboratories.
- **Routine Surveillance:** Align with Oncology's planned **3-month surveillance PET/CT (~February 2023)**, specifically requesting comparison for:
  - Stability or resolution of the **persistent nonspecific bronchovascular FDG uptake**.
  - Size stability of the **tiny non–FDG-avid pulmonary nodules** (and confirmation that prior RML bronchial wall thickening/mucous plugging has not recurred).
- **Dedicated Diagnostic High-Resolution CT (HRCT) of the Chest WITHOUT IV Contrast** *(strictly non-contrast due to iodinated contrast allergy)*:
  - Obtain **sooner (within 4–6 weeks)** if PFTs reveal a restrictive ventilatory defect or reduced DLCO (<80% predicted), or if respiratory symptoms worsen or fail to improve with empiric therapy.
  - Consider obtaining a dedicated thin-section non-contrast chest CT at the 3-month surveillance interval if the bronchovascular uptake or tiny pulmonary nodules persist, to provide definitive parenchymal and airway characterization (evaluating for subtle bronchiectasis, mucoid impaction, or subclinical ICI pneumonitis).

### B. Pulmonary Function Testing (Ordered Today)
- **Order Placed (`ServiceRequest/afb33c6b-e14c-4626-9693-a36f92720052`):** Complete Pulmonary Function Tests:
  1. **Spirometry with pre- and post-bronchodilator administration** — evaluate for airflow obstruction and bronchodilator reversibility (asthma/cough-variant asthma).
  2. **Lung volumes by body plethysmography** — evaluate for restrictive physiology (prior pneumonia, subtle ICI pneumonitis/ILD, or mechanical restriction).
  3. **Diffusing capacity for carbon monoxide (DLCO)** — sensitive physiological screen for subclinical parenchymal/interstitial disease (including delayed ICI pneumonitis) or pulmonary vascular involvement.

### C. Empiric Treatment Recommendations
Given chronic mild morning cough and non-progressive mild dyspnea with reassuring imaging and resting exam, initiate stepwise, low-risk empiric therapy targeting the most likely etiologies:
1. **Upper Airway Cough Syndrome (First-Line):**
   - Start an **intranasal corticosteroid** (e.g., **fluticasone propionate 50 mcg, 1–2 sprays per nostril once daily**) and/or **daily saline nasal irrigation** for a **4–6 week trial**.
   - Avoid sedating/anticholinergic first-generation antihistamines given patient's age (80) and concurrent clonazepam taper.
2. **GERD / Laryngopharyngeal Reflux Optimization:**
   - Optimize existing oral **famotidine** (e.g., **20 mg PO at bedtime** or twice daily).
   - Reinforce behavioral anti-reflux measures: avoid eating/drinking within 3 hours of lying down, elevate head of bed, **reduce alcohol intake** (currently 8–10 glasses of wine/week, a strong nocturnal reflux trigger), and minimize **ibuprofen** (causes GI upset/bruising).
   - If morning cough persists after 4 weeks despite optimized famotidine and lifestyle measures, consider an **8-week empiric trial of a proton pump inhibitor (PPI)** (e.g., omeprazole 20 mg PO daily before breakfast) in coordination with PCP, while maintaining daily calcium and vitamin D3 for bone health.
3. **Airway Hyperresponsiveness / Asthma:**
   - Defer empiric inhaled corticosteroid (ICS) until PFTs are completed given mild, non-progressive symptoms; if spirometry demonstrates airflow obstruction or bronchodilator reversibility, initiate **low-dose ICS/formoterol** (or low-dose ICS + PRN albuterol).
4. **Dysfunctional Breathing / Anxiety During Clonazepam Taper:**
   - Provide reassurance regarding reassuring surveillance PET/CT and normal resting cardiopulmonary function; encourage **paced diaphragmatic breathing exercises** and continue slow, PCP-supervised clonazepam taper (avoid abrupt discontinuation).
5. **Medication Safety & Preventive Care:**
   - **Strictly avoid codeine-containing cough suppressants** (anaphylaxis), **lorazepam** (throat swelling), and **iodinated IV contrast** (prior reaction).
   - Confirm up-to-date respiratory vaccinations (annual influenza, pneumococcal [PCV20], updated COVID-19 booster).
   - Monitor mild downward weight trend (54.9 kg in 07/2022 → 52.0 kg in 11/2022).

### D. Criteria for Escalation to In-Person Pulmonary Evaluation
- **Urgent / Prompt In-Person Evaluation (within 1–2 weeks; or ED if acute):**
  - Progressive or worsening dyspnea, new **resting or exertional hypoxemia (SpO₂ <94% or ≥3–4% drop with exertion)**, or decline in exercise capacity (inability to complete usual 3–4 mile daily walks).
  - New **hemoptysis**, fever/chills, purulent sputum, progressive unintentional weight loss, or pleuritic chest pain.
  - **Abnormal PFTs:** reduced DLCO (<80% predicted), restrictive ventilatory defect (TLC <80% predicted), or significant airflow obstruction.
  - **Radiographic progression:** new or worsening parenchymal infiltrates, ground-glass opacities, consolidation, enlarging or newly FDG-avid pulmonary nodules, or persistent/increasing bronchovascular FDG uptake on follow-up imaging (raising concern for delayed ICI pneumonitis, melanoma recurrence, NTM/bronchiectasis, or autoimmune lung disease).
- **Routine In-Person Pulmonary Consultation (4–8 weeks):**
  - Persistent cough or dyspnea despite completed PFTs and a 4–6 week trial of empiric UACS/GERD management.

### E. Contingency Plans if Initial Workup Is Unrevealing or Symptoms Persist
1. **Dedicated Non-Contrast HRCT of the Chest** (inspiratory and expiratory views) to evaluate for subtle bronchiectasis/mucoid impaction (given prior RML findings), air trapping, or mild/subclinical ICI pneumonitis/ILD missed on low-dose PET/CT.
2. **Sputum Microbiology:** Obtain bacterial sputum culture and **AFB smears/cultures ×3** (for NTM/MAC) if cough becomes productive or if HRCT confirms RML bronchiectasis or tree-in-bud nodularity.
3. **Occult Asthma / Airway Hyperresponsiveness Evaluation:** Measure **FeNO** and/or perform **methacholine bronchoprovocation challenge** if baseline spirometry is normal and no contraindications exist.
4. **Exertional Dyspnea Workup:** Perform a **6-minute walk test (6MWT)** with continuous pulse oximetry to exclude exertional desaturation. If exertional dyspnea remains unexplained, consider **Cardiopulmonary Exercise Testing (CPET)** to differentiate ventilatory limitation, early diastolic dysfunction/HFpEF (given Grade I diastolic dysfunction and dyspnea-limited stress echo), or dysfunctional breathing.
5. **Targeted Autoimmune / Vasculitis Serologies (ANCA, ANA, RF/anti-CCP):** Obtain **only if** HRCT reveals parenchymal/nodular/vasculitic abnormalities or new systemic features emerge, given the strong family history of GPA and scleroderma/lupus.
6. **Refractory Unexplained Chronic Cough:** After excluding structural, infectious, inflammatory, and oncologic causes, refer to **speech-language pathology** for behavioral cough suppression/breathing retraining, and consider low-dose neuromodulator therapy (e.g., **gabapentin**, previously prescribed at 100 mg) in coordination with PCP.