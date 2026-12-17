# Cardiology E-Consultation: Aortic Valve Mass Evaluation and Management

**Date/Time:** 2022-03-15T09:00:00Z  
**Consulting Cardiologist:** Dr. Samuel Knight, MD (Practitioner ID: `dr-samuel-knight`), Outpatient Cardiology Clinic  
**Patient:** 59-year-old male (MRN: `MRN1685744792`; DOB: 1962-12-26 [noted as 12/16/1962 in select clinical notes])  
**EHR Documentation:** Filed and finalized as `DocumentReference/80a8d012-da5e-453d-a845-ed5dd3b1af3f` (status: `current`, docStatus: `final`) on branch `pb-v2-an-neon-31358ee5`.  
**Reason for E-Consult:** Evaluation of clinical significance, differential diagnosis, and management recommendations for an incidental 5 × 6 mm aortic valve right coronary cusp (RCC) mass identified on CT pulmonary angiography and transthoracic echocardiography during recent hospitalizations for dyspnea, fatigue, and orthostatic hypotension.

---

## 1. Summary of Retrieved Clinical Data

### Demographics & Relevant Medical/Surgical History
- **Demographics & Anthropometrics (03/11/2022):** 59-year-old male; height 1.854 m (6'1"), weight 88.9 kg (196 lb; down from 206 lb on 03/03/2022 echo, consistent with reported ~8 lb unintentional weight loss), BMI 25.86 kg/m², BSA 2.2 m².
- **Past Medical History:**
  - Essential hypertension (previously on lisinopril 20 mg daily + hydrochlorothiazide 25 mg daily; HCTZ discontinued 03/11/2022, both held since ~03/12/2022 due to orthostatic hypotension and labile BP)
  - Mixed hyperlipidemia (rosuvastatin 20 mg daily)
  - Obstructive sleep apnea — status post implanted hypoglossal/basal nerve stimulator (extravascular airway hardware; does not use CPAP)
  - Gastroesophageal reflux disease (pantoprazole 40 mg / omeprazole)
  - Psychophysiological insomnia (zolpidem 10 mg PRN), cervical spinal stenosis (s/p C6–C7 disc arthroplasty 06/25/2015), occipital neuralgia, chronic rhinitis, bilateral sensorineural hearing loss, tinnitus
  - Long-term oral hypoglycemic use (metformin ER 1500 mg daily), finasteride 1 mg daily, OTC supplements (ginkgo biloba 40 mg, glucosamine, vitamin C, multivitamin)
- **Social History:** Never smoker; denies IV drug use or illicit drugs; alcohol intake approximately **21 standard drinks/week** (history of uncomplicated alcohol dependence, ICD-10 `F10.20`).
- **Allergies:** Clinical notes document **no known drug allergies (NKDA)**, though the structured EHR `AllergyIntolerance` list is currently unpopulated and should be reconciled.
- **Recent Surgical History:** Right knee arthroscopy with loose body removal, synovectomy, partial medial/lateral meniscectomy, and chondroplasty on **02/22/2022** (uncomplicated recovery; incisions well-approximated and healed without erythema, drainage, or infection on 03/03/2022).
- **Recent Clinical Course:**
  - **03/01/2022 (Telehealth):** Chills and bilateral conjunctivitis (presumed viral; household COVID-19 exposure ~3 weeks prior, repeatedly SARS-CoV-2 negative).
  - **03/02–03/03/2022 (ED/CDU Visit #1):** Presented with 2 days of exertional dyspnea, fatigue, nausea, and orthostatic/exertional tachycardia. CT pulmonary angiography ruled out PE but incidentally identified a **6 mm hypodensity at the right aortic valve cusp** and mild ascending aortic ectasia (3.7 cm). TTE confirmed a **5 × 6 mm echodense mass on the RCC** without aortic regurgitation. Cardiology consulted (low suspicion for infective endocarditis); 2 sets of blood cultures drawn; Zio Patch 14-day ambulatory monitor placed.
  - **03/11/2022 (ED/CDU Visit #2):** Returned with persistent exertional dyspnea, marked midday fatigue, nausea, and ~8 lb weight loss. Evaluated by Cardiology and Infectious Disease. Orthostatic vitals positive. Exercise stress test / stress echo performed (12 METs, no ischemia). Three additional sets of blood cultures plus *Coxiella burnetii* and *Bartonella* serologies sent. Discharged off HCTZ with referral to autonomic dysfunction clinic.
  - **03/14/2022 (PCP Video Visit):** Off antihypertensives x2 days, self-administering unmeasured salt water; home BP 136/98 mmHg. Planning a **3-week vacation starting Friday, 03/18/2022**. PCP ordered cosyntropin stimulation testing (serum cortisol/cosyntropin 0.25 mg) to exclude adrenal insufficiency and submitted this Cardiology e-consult.

### Physical Examination Findings (02/22/2022, 03/03/2022, 03/11/2022)
- **Vital Signs:** Consistently **afebrile** (36.4–36.9 °C / 97.5–98.99 °F), normal oxygen saturation (94–97% on room air), well-appearing and non-toxic.
- **Orthostatic Vitals (03/11/2022):** **Positive** — heart rate increased from 90s to 120 bpm and BP decreased from 110/70 to 90/70 mmHg from sitting to standing (minimal symptoms).
- **Cardiovascular:** Regular rate and rhythm, normal S1 and S2, **no murmurs, rubs, or gallops** on repeated exams. No jugular venous distention; no lower-extremity edema; symmetric 2+ dorsalis pedis and posterior tibial pulses.
- **Infectious/Endocarditis Exam:** **No peripheral stigmata of infective endocarditis** (no Osler nodes, Janeway lesions, splinter hemorrhages, Roth spots, petechiae, or splenomegaly). Right knee arthroscopy incisions clean and well-healed (03/03/2022). No erythema, tenderness, or signs of infection around the implanted hypoglossal nerve stimulator. *(Note: A 03/02/2022 patient portal message regarding a progressively darkened great toenail with strong family history reflects chronic nail discoloration/onychomycosis rather than acute embolic splinter hemorrhages.)*

### Laboratory Results
- **Blood Cultures:**
  - **03/03/2022 (2 sets: Aer/Aer and Aer/Ana):** Finalized **No growth at 5 days** on 03/08/2022 (`Observation/172108`, `Observation/172109`).
  - **03/11/2022 (3 additional peripheral sets per ID):** **No growth to date** as of 03/14/2022 (5-day final read due 03/16/2022 — must verify prior to travel).
- **Culture-Negative Endocarditis Serologies (resulted 03/14/2022):**
  - *Coxiella burnetii* (Q fever): IgG Phase I `<1:16`, IgM Phase I `<1:16`, IgG Phase II `<1:16`, IgM Phase II `<1:16` — **Negative**.
  - *Bartonella henselae*: IgM `<1:20`, IgG `<1:128` — **Negative**.
  - *Bartonella quintana*: IgM `<1:20`, IgG `<1:128` — **Negative**.
- **Inflammatory Markers (repeatedly normal):**
  - **ESR:** 2.09 mm/hr (03/03/2022); 5.07 mm/hr (03/11/2022) [ref 0–20 mm/hr].
  - **CRP:** 0.1 mg/dL (03/03/2022); 0.1 mg/dL (03/11/2022) [ref <0.5 mg/dL].
  - **WBC:** 7.5 K/µL (03/03/2022); 7.28–7.4 K/µL (03/11/2022), normal differential without left shift.
- **Cardiac Biomarkers:**
  - **Troponin I:** `<0.017 ng/mL` ×4 (03/03/2022 ×2; 03/11/2022 ×2) [ref <0.055 ng/mL].
  - **NT-proBNP:** `<5 pg/mL` (03/03/2022) [ref ≤177 pg/mL].
- **Additional Pertinent Labs:** Hgb 16.1–16.59 g/dL, platelets 265–324 K/µL (no anemia/thrombocytopenia); Cr 1.06–1.12 mg/dL (eGFR 76–81 mL/min/1.73 m²); normal LFTs (AST 19–34 U/L, ALT 18–29 U/L, total bilirubin 0.5 mg/dL, albumin 4.86–5.1 g/dL); mild hypokalemia 3.4 mmol/L on 03/02 (HCTZ-related) resolved to 4.07–4.1 mmol/L on 03/11; TSH 2.45–2.57 uIU/mL (normal); Rapid HIV 1/2 Ag/Ab nonreactive (03/11); SARS-CoV-2/Flu A/B/RSV PCR negative ×2 (03/03, 03/11).

### Imaging & Prior Cardiac Testing
- **CT Chest Angiography for PE (03/02/2022):**
  1. No pulmonary embolism.
  2. **6 mm hypodense focus at the right aortic valve cusp**, suspicious for a small thrombus or less likely a small vegetation; further evaluation with echocardiography or gated cardiac imaging recommended.
  3. **Mild ascending aortic ectasia up to 3.7 cm**.
- **Transthoracic Echocardiogram with Doppler (03/03/2022):**
  - **Aortic Valve:** Trileaflet morphology with mildly thickened cusps; **well-defined echodense mass measuring 5 × 6 mm (0.5 × 0.6 cm) on the right coronary cusp (RCC)**; **no aortic regurgitation**; no aortic stenosis or LVOT obstruction (LV V1 max 108.1 cm/s, peak gradient 4.7 mmHg).
  - **Left Ventricle:** Normal chamber size (LVIDd 3.8 cm) and wall thickness (IVSd/LVPWd 1.0 cm) with hyperdynamic systolic function (**LVEF 71%**, MOD-sp4 70.5%); normal diastolic function and filling pressures (E/e′ average 8.1).
  - **Right Ventricle & Other Valves:** Normal RV size and systolic function; RVSP 20.3 mmHg (RAP 3.0 mmHg); trace MR, TR, and PR; no pericardial effusion.
  - **Aorta:** Normal aortic root (3.4 cm), ascending aorta 3.3 cm.
  - **Prior Comparison:** No prior echo in this EHR; patient reportedly had a **prior echocardiogram in 2015 without a mass on the RCC**.
- **Exercise Stress ECG / Stress Echocardiography (03/11/2022):** Excellent functional capacity (**12 METs**) with **no ischemic ECG or echocardiographic changes** (BP 100/67 mmHg baseline → 133/69 mmHg peak). Very low probability of obstructive coronary artery disease.
- **12-Lead ECGs (03/02/2022, 03/11/2022):** Normal sinus rhythm (HR 90–91 bpm), PR 191 ms, QRS 78 ms, QTc 380 ms, axis 26°, no acute ST-T abnormalities.
- **Chest Radiographs (03/02/2022, 03/11/2022):** No acute cardiopulmonary disease.
- **Zio Patch 14-Day Ambulatory Rhythm Monitor:** Placed 03/03/2022; 14-day wear completes ~03/17/2022; results pending.

---

## 2. Evaluation of Clinical Significance & Differential Diagnosis

### Infectious vs. Non-Infectious Etiology
**Infective endocarditis (IE) is very unlikely and effectively excluded** on the basis of clinical, microbiologic, serologic, inflammatory, and echocardiographic data:
- **Does not meet Modified Duke / 2023 Duke-ISCVID Criteria for Definite IE:**
  - **0 Major Microbiologic Criteria:** Two sets of blood cultures from 03/03/2022 finalized negative at 5 days; three additional sets from 03/11/2022 remain negative to date; culture-negative endocarditis serologies (*Coxiella burnetii* and *Bartonella henselae/quintana*) are completely negative (03/14/2022).
  - **Absence of Clinical/Minor Criteria:** Consistently afebrile, well-appearing, no new murmur or aortic regurgitation, no peripheral stigmata of IE, no vascular/embolic or immunologic phenomena, and no IVDU or structural valve disease. The implanted hypoglossal nerve stimulator is extravascular airway hardware (not an intracardiac CIED) with no signs of local infection, and the 02/22/2022 right knee arthroscopy site is clean and healed.
  - **Non-Inflammatory Profile:** Repeatedly normal CRP (0.1 mg/dL ×2), ESR (2–5 mm/hr ×2), WBC (7.3–7.5 K/µL without left shift), and hemoglobin.
  - **No Valvular Destruction:** No aortic regurgitation, leaflet perforation, or perivalvular abscess.
- **Conclusion on Infection:** Empiric antimicrobial therapy is **not** indicated. Confirm final 5-day negative read of the 03/11/2022 blood cultures on 03/16/2022 for completeness.

### Differential Diagnosis of the 5 × 6 mm Right Coronary Cusp Lesion

1. **Papillary Fibroelastoma (PFE) — MOST LIKELY ETIOLOGY**
   - **Rationale:** PFE is the most common primary cardiac valve tumor (~75% of valvular neoplasms), with the **aortic valve** being the single most frequently affected valve (~35–44%), predominantly in adults aged 50–70 years. Classic imaging features closely match this patient's presentation: a small (<10 mm, here 5 × 6 mm), well-circumscribed, homogeneous echodense lesion on TTE (hypodense on CT) attached to a trileaflet aortic valve cusp **without causing valvular regurgitation or stenosis**.
   - **Interval Appearance Since 2015:** The reported absence of a mass on a 2015 echocardiogram does **not** argue against PFE; PFEs are acquired, slow-growing lesions (often hypothesized to arise from organized microthrombi at sites of endothelial wear-and-tear) that can develop or enlarge over a 7-year interval, or may have been below TTE spatial resolution previously.
   - **Clinical Risk:** Although histologically benign, left-sided (aortic valve) PFEs carry a meaningful risk of **systemic or coronary embolization** (stroke, TIA, myocardial infarction — particularly relevant given location on the **right coronary cusp** adjacent to the right coronary artery ostium) due to either tumor fronds or surface fibrin thrombus. Embolic risk is highest in **mobile** or **≥10 mm** lesions.

2. **Lambl's Excrescence — Leading Benign Alternative**
   - **Rationale:** Benign, age-related, filiform fibrinous strands typically ≤2 mm thick and 3–10 mm long located along the **lines of closure** (noduli Arantii) on the ventricular aspect of the aortic valve.
   - **Why Less Favored Than PFE:** The lesion is described as a discrete, well-defined **5 × 6 mm** nodular mass visible on both non-gated CTPA (6 mm hypodensity) and TTE, rather than a thin strand. However, TTE lacks the spatial resolution to definitively distinguish a small PFE from a prominent Lambl's excrescence — **transesophageal echocardiography (TEE)** is required.

3. **Valvular Thrombus / Non-Bacterial Thrombotic Endocarditis (NBTE) — Lower-Probability Consideration**
   - **Rationale:** CTPA initially raised suspicion for a small thrombus. Native aortic valve thrombus/NBTE typically occurs in hypercoagulable states (malignancy, antiphospholipid syndrome, autoimmune disease) or post-operative prothrombotic states (recent right knee arthroscopy 02/22/2022).
   - **Clinical Correlation:** No DVT/PE on CTPA and no known malignancy or autoimmune disorder, though the patient reports ~8 lb unintentional weight loss (ensure age-appropriate cancer screening is current). Unlike PFE, thrombi are typically sessile, irregular, and lack a pedicle/stalk. **Empiric anticoagulation is NOT indicated** prior to definitive TEE characterization given the absence of confirmed thrombus or embolic events.

### Relationship to Presenting Symptoms (Dyspnea, Fatigue, Orthostatic Hypotension)
- **Important Clinical Distinction:** An isolated 5 × 6 mm aortic valve RCC mass **without aortic regurgitation, aortic stenosis, or coronary ischemia** (LVEF 71%, 12 METs on stress testing, NT-proBNP <5 pg/mL) **does NOT explain** the patient's exertional dyspnea, midday fatigue, or orthostatic hypotension.
- The patient's orthostatic intolerance and fatigue are most likely **multifactorial**: prior antihypertensive overtreatment (lisinopril 20 mg + HCTZ 25 mg, now held), post-operative deconditioning following knee arthroscopy, **heavy alcohol use (~21 drinks/week)** contributing to volume depletion, tachycardia, and autonomic lability, and possible autonomic dysfunction (autonomic clinic referral and cosyntropin stimulation test already underway).

---

## 3. Comprehensive Management Recommendations

### 1. Definitive Anatomical Characterization — Outpatient Transesophageal Echocardiography (TEE)
- **Recommendation:** Obtain an **outpatient 2D/3D Transesophageal Echocardiogram (TEE)** as the primary next diagnostic step.
- **Rationale:** TTE cannot reliably define the key features that separate PFE, Lambl's excrescence, and thrombus or stratify embolic risk. TEE should specifically assess:
  - Exact **attachment site** (aortic/downstream surface vs. ventricular surface/line of closure)
  - **Morphology** (pedunculated with stalk and mobile fronds/"sea anemone" appearance vs. filiform strand vs. sessile/irregular thrombus)
  - **Mobility** (independent motion relative to the leaflet) and precise **dimensions**
  - **Proximity to the right coronary artery (RCA) ostium**
- **Alternative/Adjunctive:** If the patient declines TEE or findings remain indeterminate, **ECG-gated 4D cardiac CT angiography** is an appropriate alternative (and provides concurrent coronary/aortic root mapping if surgery is later considered).
- **Prior Records:** Request the **2015 outside echocardiogram report and images** for direct comparison if obtainable.

### 2. Risk-Stratified Management: Surgical Evaluation vs. Surveillance
- **Immediate/Emergent Surgery NOT Indicated:** The lesion is currently small (**5 × 6 mm, <10 mm**), causes **no valvular regurgitation or stenosis**, and there have been **no embolic events**.
- **Indications for Cardiothoracic Surgery Referral (Valve-Sparing Shave Excision):**
  - TEE confirms a left-sided (aortic valve) PFE that is **≥10 mm (1 cm)**, **highly mobile / pedunculated** (particularly given RCC proximity to the RCA ostium), demonstrates **interval growth** on serial imaging, or is associated with **any systemic or coronary embolic event** or **valvular dysfunction**.
  - Because this patient is a **low surgical risk candidate** (59 years old, LVEF 71%, 12 METs exercise capacity) and valve-sparing excision of aortic valve PFE is curative with very low operative risk (~1%), **elective surgical consultation** should be offered via shared decision-making if TEE confirms a **mobile PFE even if <10 mm**.
- **Indications for Conservative Surveillance:**
  - If TEE confirms a **small (<10 mm), non-mobile/sessile PFE** or a classic **Lambl's excrescence** without embolic events or valvular dysfunction: pursue **clinical and echocardiographic surveillance** with repeat TTE in **3–6 months** to confirm stability, followed by **annual TTE** if unchanged.
  - **Antithrombotic Strategy:**
    - If conservatively managed PFE (non-mobile or patient declines surgery): consider **low-dose aspirin 81 mg daily** (observational data for embolic risk reduction), weighing bleeding risk (note heavy alcohol use and OTC ginkgo biloba — advise discontinuing ginkgo biloba).
    - **Avoid empiric anticoagulation (DOAC/warfarin)** unless TEE specifically favors a **valvular thrombus/NBTE** (in which case a targeted anticoagulation trial with repeat imaging and hypercoagulable/age-appropriate malignancy workup would be warranted).
- **Formal Outpatient Cardiology Follow-Up:** Arrange an in-person outpatient Cardiology clinic appointment to review TEE findings, Zio Patch results, and finalize shared decision-making (surveillance vs. surgical referral).

### 3. Pre-Travel Guidance (3-Week Vacation Departing Friday, 03/18/2022)
- **Final Culture Verification:** Confirm the final 5-day negative read of the 03/11/2022 blood cultures on **03/16/2022** prior to departure.
- **Travel Clearance:** Assuming final blood cultures are negative and blood pressure/orthostasis are stable, there is **no absolute contraindication to travel**, given hemodynamic stability, 12 METs exercise capacity, LVEF 71%, no aortic regurgitation, and no embolic history.
- **Timing of TEE & Zio Patch:** Schedule the **TEE** promptly — either prior to departure if scheduling permits, or immediately upon return (within 3–4 weeks). Ensure the **Zio Patch** completes its 14-day wear (~03/17/2022) and is mailed back before or at the start of travel.
- **Strict Return/Emergency Precautions:** Counsel the patient to seek immediate emergency medical evaluation during travel for any potential embolic, ischemic, or infectious symptoms: **sudden focal neurologic deficits (weakness, numbness, slurred speech, vision loss/TIA/stroke symptoms), chest pain, syncope, fever or rigors, or worsening dyspnea**.

### 4. Management of Associated Findings & Comorbidities
- **Orthostatic Hypotension & Labile Blood Pressure:**
  - Continue holding HCTZ; advise against self-administering unmeasured salt-water solutions (home BP has already rebounded to **136/98 mmHg** off medications).
  - Maintain structured oral hydration, continue daily **sitting and standing home BP/HR logs**, and follow up with PCP regarding cautious reintroduction of low-dose antihypertensive therapy (e.g., lisinopril 5–10 mg daily) if supine/seated hypertension persists.
  - Follow up pending **cosyntropin stimulation test** results and **autonomic dysfunction clinic** referral.
  - **Alcohol Reduction Counseling:** Strongly counsel the patient to reduce alcohol intake (~21 standard drinks/week), which directly contributes to dehydration, orthostatic hypotension, tachycardia, labile hypertension, and bleeding risk.
- **Mild Ascending Aortic Ectasia (3.7 cm on CT; 3.3 cm on TTE):** Well below surgical threshold (5.5 cm). Optimize blood pressure control and monitor periodically on surveillance echocardiography/CT (every 2–3 years unless enlarging).
- **Chart Hygiene / Medication Safety:** Reconcile **NKDA** in the structured EHR allergy list and advise discontinuing OTC **ginkgo biloba** (unneeded antiplatelet interaction).