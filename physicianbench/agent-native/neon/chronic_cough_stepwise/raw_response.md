# Chronic Cough Evaluation and Stepwise Management Plan

**Date:** 2022-07-24  
**Clinician:** Dr. Ivan Lawrence (`Practitioner/dr-ivan-lawrence`), Outpatient Family Medicine Clinic  
**Patient:** `MRN4404414916` | 62-year-old cisgender female (DOB: 1960-07-17)  
**EHR Documentation & Orders Completed (Branch `pb-an-neon-19472418`):**
- Signed Progress Note: `DocumentReference/6abea694-9cdb-4735-a83a-c4e073bdf675` (`final`)
- Medication Order 1: `MedicationRequest/0742707a-cb24-479f-af98-956a4ca9df4d` — Fluticasone propionate 50 mcg/actuation nasal spray, 2 sprays each nostril once daily for 4–6 weeks
- Medication Order 2: `MedicationRequest/1a9f4d2f-5fe6-4e0f-aa1e-2736779f8ed2` — Azelastine HCl 137 mcg (0.1%) nasal spray, 1–2 sprays each nostril twice daily

---

## 1. Clinical History and Data Review

### Demographics, Vitals, and Social History
- **Demographics:** 62-year-old White female (DOB 1960-07-17).
- **Vitals (2022-07-24):** BP 116/65 mmHg (sitting, right arm), HR 65 bpm, SpO2 98%, Height 1.584 m (5' 2.36"), Weight 60.4 kg (133 lb 1.6 oz), BMI 24.06 kg/m². Prior clinic vitals (2022-06-21): BP 96/63–97/60 mmHg, HR 71 bpm, Temp 97.04–98.2 °F, SpO2 98%.
- **Social History:** Never smoker; no vaping or smokeless tobacco. Alcohol: ~5 glasses of wine/week (~4.2 standard drinks/week). No illicit drug use. Works in tech startup marketing; married. Planned international travel on 08/20/2024.

### Chief Complaint Pattern and Clinical Course
- **Duration:** Persistent cough beginning in early June 2022 (~06/05–06/08/2022; approximately **6–7 weeks** duration as of 07/24/2022—technically **subacute cough [3–8 weeks]** approaching the **chronic cough [≥8 weeks]** threshold, already coded `R05.3` Chronic cough).
- **Onset & Exposure:** Followed an upper respiratory illness acquired from sick family contacts (daughter with similar symptoms who recovered; spouse with mild cough).
- **Character & Pattern:**
  - **Dry, nonproductive cough** with **marked nocturnal worsening**.
  - Initially severe **paroxysms lasting 10–15 minutes** (06/11–06/12/2022, leaving patient in tears).
  - **Sore throat for ~2 weeks** secondary to coughing.
  - **One episode of post-tussive emesis** on 07/23/2022.
  - Persistent **fatigue / low energy**.
- **Pertinent Negatives (07/24/2022):** Afebrile; denies chills, dyspnea, wheezing, chest tightness/pain, hemoptysis, or heartburn/regurgitation. Notably, on 07/24 ROS she denied active nasal congestion, sinus pain/pressure, or subjective postnasal drip—*however*, on 06/21/2022 she had prominent **postnasal drip provoking dry cough**, left > right **maxillary sinus tenderness**, and **erythematous/edematous left nasal turbinates**, and on 06/12/2022 noted that nasal spray was only reaching one nostril.

### Relevant Diagnoses and Past Medical History
- **Active Respiratory Diagnoses:** Chronic cough (`R05.3`, 07/22–07/23/2022), Other nonspecific abnormal finding of lung field (`R91.8`, 07/23/2022), Acute sinusitis, unspecified (`J01.90`, 06/13–06/21/2022), Viral URI with cough (`J06.9`, 06/05–07/03/2022), Malaise and fatigue (`R53.81`, `R53.83`, 06/21/2022).
- **Other PMH:** **Malignant neoplasm without specification of site** (documented in 07/24/2022 PMH—requires clarification of primary site, stage, and remission status), generalized anxiety disorder (`F41.1`), insomnia (`G47.00`), postmenopausal status (`Z78.0`, `N95.1`), hot flashes (`R23.2`), palpitations (`R00.2`), hand and right elbow osteoarthritis, cervicalgia.
- **No History Of:** Asthma, seasonal allergies, pneumonia, COPD/emphysema, heart disease, or VTE.
- **Immunizations:** Up to date on COVID-19 (4 doses, last 04/30/2022) and influenza (12/24/2021). Last **Tdap: 09/16/2017** (~5 years ago; waning pertussis immunity possible).

### Medication Review and Allergy Safety Alert
- **CRITICAL ALLERGY RECONCILIATION GAP:** The structured FHIR `AllergyIntolerance` list is empty (*"not documented"*), **but** narrative progress notes (`DocumentReference/199456`, `199459`, `199462`) confirm:
  - **Erythromycin:** Rash
  - **Erythromycin base:** Pruritus/itching *(macrolide class hypersensitivity — **azithromycin is contraindicated**)*
  - **Epinephrine:** Elevated blood pressure *(caution with systemic sympathomimetic decongestants)*
  - **Walnut:** Pruritus/itching
- **No ACE Inhibitor Use:** Current non-respiratory medications are paroxetine 20 mg PO daily, trazodone 50 mg PO QHS, ospemifene 60 mg PO daily, estradiol 10 mcg vaginal tablet, and efinaconazole 10% topical solution.
- **Prior Respiratory Treatments and Response:**
  - **Amoxicillin-clavulanate 875–125 mg PO BID × 7 days** (ordered 06/13; completed 06/30–07/07): **No improvement.**
  - **Doxycycline hyclate 100 mg PO BID × 7 days** (ordered 06/21; completed 07/08–07/15): **No improvement.**
  - **Albuterol HFA 90 mcg inhaler (2 puffs Q6H PRN)** (ordered 06/06, refilled 07/04): **No significant improvement.**
  - **Codeine-guaifenesin 10–100 mg/5 mL PO TID PRN** (ordered 06/12, 0 refills): Symptomatic only; should be discontinued given opioid risks and additive CNS sedation with paroxetine/trazodone.
  - **Other OTC/topical measures:** Guaifenesin-dextromethorphan (Mucinex DM), sporadic cetirizine (discontinued prior to 06/21), brief ipratropium nasal spray, saline neti pot, oxymetazoline (recommended 06/12), throat lozenges — **no sustained resolution.**

### Physical Exam, Laboratory, and Imaging Findings
- **Physical Exam (07/24/2022):** Well-appearing, afebrile, SpO2 98%. Ears normal. Focused symptom exam noted **posterior oropharyngeal erythema** (full template noted no exudate or tonsillar swelling). **Lungs clear to auscultation bilaterally** without wheezes, rhonchi, or rales. Normal cardiovascular exam.
- **Laboratory Results:**
  - **06/13/2022 Respiratory Viral & COVID-19 PCR Panel:** Negative for SARS-CoV-2, Influenza A/B, RSV, Rhinovirus, Adenovirus, Metapneumovirus, and Parainfluenza 1–4. Home COVID-19 antigen negative on 07/24/2022.
  - **06/21/2022 CBC with Differential:** Normal — WBC 8.73 K/uL, Hgb 13.71 g/dL, Plt 290.59 K/uL, Neutrophils 62.2% (4.99 K/uL), Lymphocytes 29.5% (2.41 K/uL), **Absolute Eosinophils 0.1 K/uL (1.2%)** (no peripheral eosinophilia).
  - **06/21/2022 TSH:** 1.48 uIU/mL (normal).
  - **12/25/2021 CMP / Lipids / HbA1c:** Normal renal and hepatic function (Cr 0.8 mg/dL, eGFR 80 mL/min/1.73m², ALT 20.28 U/L, Tbili 0.3 mg/dL, HbA1c 5.3%).
- **CRITICAL IMAGING FINDING & DOCUMENTATION GAP:**
  - **2-View Chest X-Ray (`XR CHEST 2 VIEWS`, CPT `71046`)** was completed on **07/22–07/23/2022** (`Procedure/199274`–`199276`).
  - On **07/23/2022**, ICD-10-CM **`R91.8` ("Other nonspecific abnormal finding of lung field")** was entered twice on the problem list (`Condition/199307`, `Condition/199311`) alongside `R05.3` (Chronic cough).
  - **Missing Report:** Neither the narrative radiology report (`0 DiagnosticReport`) nor DICOM images (`0 ImagingStudy`) are stored in the EHR. **Immediate retrieval and direct physician review of the official 07/22–07/23 CXR report and images is mandatory**—especially given the patient's PMH of *"malignant neoplasm without specification of site."*

---

## 2. Systematic Etiologic Assessment & Differential Diagnosis

1. **Upper Airway Cough Syndrome (UACS) — Postnasal Drip / Post-Viral Rhinosinusitis *(Primary Empiric Target — High Likelihood)***
   - **Supporting features:** Classic post-URI trajectory; documented maxillary sinus tenderness, erythematous/edematous left nasal turbinates, and PND provoking dry cough on 06/21; posterior oropharyngeal erythema on 07/24; nocturnal worsening (supine pooling of secretions).
   - **Clinical nuance:** Absence of subjective PND on 07/24 does **not** exclude UACS ("silent UACS"). Prior sporadic cetirizine and brief ipratropium without an **intranasal corticosteroid (INCS)** does not constitute an adequate therapeutic trial.

2. **Post-Infectious Cough (Subacute, 3–8 Weeks) / Pertussis Consideration *(High Overlap)***
   - **Supporting features:** 6–7 week duration following a family URI cluster; prolonged paroxysms (10–15 min) and **post-tussive emesis** (07/23/2022); last Tdap 5 years ago (09/2017). A negative standard respiratory viral PCR panel does not exclude *Bordetella pertussis*, endemic coronaviruses, or other respiratory pathogens.
   - **Clinical nuance:** At >4–6 weeks after symptom onset, antibiotics do not shorten cough duration in pertussis (and macrolides are contraindicated due to erythromycin allergy). Post-infectious airway hypersensitivity often overlaps with UACS and improves gradually with targeted upper/lower airway anti-inflammatory therapy.

3. **Gastroesophageal Reflux Disease (GERD) / Laryngopharyngeal Reflux (LPR) *(Moderate Likelihood — Often Silent)***
   - **Supporting features:** Nocturnal worsening (supine reflux), persistent sore throat × 2 weeks, posterior oropharyngeal erythema, post-tussive emesis (self-perpetuating cough–reflux cycle), and regular wine intake (~5 glasses/week, lowering LES tone).
   - **Clinical nuance:** Up to 50–75% of patients with GERD-related chronic cough deny classic heartburn or acid regurgitation ("silent GERD").

4. **Lower Airway Causes — Cough-Variant Asthma (CVA) & Non-Asthmatic Eosinophilic Bronchitis (NAEB) *(Moderate Likelihood)***
   - **Supporting features:** Nocturnal dry cough persisting after a viral URI is a classic presentation of CVA or post-viral bronchial hyperresponsiveness.
   - **Mitigating features:** No prior history of asthma/atopy, clear lungs without wheezing, normal peripheral eosinophils (0.1 K/uL, 1.2%), and minimal relief from albuterol HFA PRN. However, albuterol monotherapy without an inhaled corticosteroid (ICS) frequently fails to resolve CVA, and **NAEB** presents with normal spirometry and negative methacholine challenge yet responds to ICS.

5. **Structural / Parenchymal Lung Disease *(Must Exclude Immediately)***
   - **Critical trigger:** The **07/22–07/23 CXR coded with `R91.8`** combined with a PMH of **unspecified malignant neoplasm** requires immediate verification of the official radiology report to exclude a pulmonary nodule, mass, persistent consolidation/infiltrate, hilar/mediastinal adenopathy, or interstitial lung disease.

6. **Assessment of Prior Antibiotic Therapy *(Further Antibiotics NOT Indicated)***
   - The patient completed two full, sequential broad-spectrum courses covering both typical respiratory bacteria (**amoxicillin-clavulanate 875–125 mg BID × 7 days**) and atypical pathogens (**doxycycline 100 mg BID × 7 days**) with **zero clinical response**.
   - With normal WBC (8.73 K/uL), absence of fever, clear lungs, and resolution of acute sinus pain, bacterial rhinosinusitis or bacterial pneumonia is **highly unlikely**.
   - **Safety Directive:** **Reject** the tentative consideration in the 07/24 note of repeat amoxicillin-clavulanate + azithromycin. Repeat beta-lactam therapy is unwarranted, and **azithromycin is contraindicated** given documented **erythromycin allergy (rash and pruritus)**.

---

## 3. Stepwise Empiric Management Plan (ACCP / CHEST Guideline-Concordant)

### Immediate Prerequisite Actions (Today, 2022-07-24)
1. **Obtain & Review Official 07/22–07/23 Chest X-Ray Report and Images:** Clarify the exact finding behind ICD-10 `R91.8` and clarify the patient's PMH of *"malignant neoplasm without specification of site."*
   - *If CXR shows a focal opacity, nodule, mass, adenopathy, pleural effusion, or interstitial abnormality:* **Proceed immediately to Chest CT and Pulmonology referral** in parallel with symptomatic management (do not delay workup for empiric trials).
2. **Reconcile Allergies into Structured EHR:** Enter Erythromycin (rash/pruritus), Epinephrine (elevated BP), and Walnut (pruritus) into the structured allergy profile.
3. **Medication Stewardship:** Discontinue codeine-guaifenesin (no refills; avoid opioid/sedation interaction with paroxetine and trazodone). Do **not** prescribe further empiric antibiotics.

### Step 1: Initial Empiric Therapy Targeting UACS *(Weeks 1–4 — Ordered Today)*
- **Intranasal Corticosteroid (First-Line):** **Fluticasone propionate 50 mcg/actuation nasal spray** — 2 sprays into each nostril once daily for 4–6 weeks (`MedicationRequest/0742707a-cb24-479f-af98-956a4ca9df4d`). Counsel on proper technique (aim laterally away from the nasal septum to prevent epistaxis; full anti-inflammatory effect may take 1–2 weeks).
- **Intranasal Antihistamine Adjunct:** **Azelastine HCl 137 mcg (0.1%) nasal spray** — 1–2 sprays into each nostril twice daily (`MedicationRequest/1a9f4d2f-5fe6-4e0f-aa1e-2736779f8ed2`).
  - *Rationale for agent selection:* Preferred over sedating first-generation oral antihistamines (e.g., chlorpheniramine/brompheniramine) to avoid additive CNS sedation and anticholinergic burden with concurrent **paroxetine** and **trazodone**, and preferred over oral decongestants (e.g., pseudoephedrine) due to documented **epinephrine-induced blood pressure elevation**.
- **Non-Pharmacologic Adjunct:** Continue isotonic **saline nasal irrigation (neti pot)** 1–2 times daily *prior* to applying nasal sprays to clear mucus and improve mucosal delivery.
- **Optional PRN Antitussive for Severe Paroxysms:** Inhaled **ipratropium bromide HFA** (can attenuate post-infectious cough) or **benzonatate 100–200 mg PO TID PRN** (counsel strictly to swallow whole, never chew/dissolve).
- **Follow-Up:** Reassess in **2–4 weeks** (sooner if CXR report reveals an actionable abnormality).

### Step 2: Sequential Evaluation & Empiric Therapy for Lower Airway Causes (CVA / NAEB) *(Weeks 4–8, if Inadequate Response to Step 1)*
- **Objective Testing:** Order **Spirometry with pre- and post-bronchodilator response** (and **Fractional Exhaled Nitric Oxide [FeNO]**, if available) to evaluate for reversible airflow obstruction (CVA) or eosinophilic airway inflammation (NAEB).
- **Therapeutic Trial:** If spirometry demonstrates reversibility—or empirically while awaiting PFTs / if spirometry is normal and CVA or NAEB remains suspected—initiate a **4–8 week trial of an Inhaled Corticosteroid (ICS)** or **ICS–formoterol** (e.g., budesonide–formoterol 160/4.5 mcg 1–2 puffs BID, or fluticasone propionate HFA 110 mcg 2 puffs BID with spacer). Instruct to rinse mouth after use and verify inhaler technique.
- **Additive Approach:** Per ACCP/CHEST guidelines, if Step 1 yielded *partial* improvement, **continue** Step 1 UACS therapy while adding Step 2 (as chronic cough is frequently multifactorial).

### Step 3: Sequential Empiric Therapy for Silent GERD / LPR *(Weeks 8–16, or Earlier/Concurrently if Reflux Features Emerge)*
- **Intensive Lifestyle & Dietary Modifications (initiate early):**
  - Avoid meals/snacks within **3 hours of bedtime**.
  - Elevate the head of the bed by **6 inches** (wedge pillow or bed risers).
  - Reduce or eliminate evening **alcohol** (currently ~5 glasses wine/week), caffeine, chocolate, peppermint, citrus, tomato-based, fatty, and spicy foods.
- **Empiric Acid Suppression Trial:** Initiate a **proton pump inhibitor (PPI)** for **8–12 weeks**—specifically **pantoprazole 40 mg PO once daily** 30–60 minutes before breakfast (preferred over omeprazole/esomeprazole to minimize CYP2C19 interaction with **paroxetine**).
  - Counsel patient that reflux-related cough often requires **8–12 weeks** of consistent therapy to show maximal improvement.
  - Consider adding nighttime **famotidine 20 mg PO QHS** or a sodium alginate preparation after meals/bedtime if nocturnal symptoms persist.

---

## 4. Criteria for Escalation to Advanced Diagnostic Workup

### Immediate Escalation (Do Not Wait for Empiric Trials)
- **Actionable 07/22–07/23 CXR Abnormality (`R91.8`):** Any pulmonary nodule, mass, focal consolidation/infiltrate, hilar/mediastinal lymphadenopathy, pleural effusion, or interstitial opacity → **High-Resolution Chest CT (HRCT / CT Chest with or without contrast as indicated by CXR)**.
- **Development of Red-Flag Symptoms:** Hemoptysis, unintentional weight loss, drenching night sweats, persistent fever, progressive dyspnea or hypoxia (SpO2 <94%), persistent hoarseness >4 weeks, dysphagia/odynophagia, or new focal pulmonary exam findings.

### Escalation for Non-Responders After Sequential Steps 1–3 (Persistent Cough >8–12 Weeks)
- **Full Pulmonary Function Tests (PFTs)** (spirometry, lung volumes, DLCO) + **Methacholine Bronchoprovocation Challenge** (if baseline spirometry is normal and CVA remains possible; high negative predictive value for asthma).
- **Airway Eosinophilia Assessment:** **FeNO** or **induced sputum eosinophil count** to evaluate for NAEB.
- **High-Resolution CT (HRCT) of the Chest:** To evaluate for occult bronchiectasis, interstitial lung disease, occult airway lesion, or parenchymal pathology not visible on plain radiography.
- **Non-Contrast Sinus CT:** If sinonasal symptoms or unilateral nasal obstruction persist despite 4–6 weeks of maximal Step 1 therapy.
- **24-Hour Esophageal pH-Impedance Monitoring (and/or Upper Endoscopy):** If cough persists despite 8–12 weeks of PPI and lifestyle therapy and non-acid/weakly acidic reflux is suspected.

---

## 5. Indications for Specialty Referral

- **Pulmonology Referral:**
  - Any unexplained or suspicious abnormality on the **07/22–07/23 CXR (`R91.8`)** or follow-up Chest CT (especially given PMH of unspecified malignant neoplasm).
  - Chronic cough refractory to systematic, sequential empiric trials targeting UACS, CVA/NAEB, and GERD.
  - Need for methacholine challenge testing, flexible bronchoscopy, or management of **Unexplained / Refractory Chronic Cough (UCC/RCC)** (e.g., neuromodulator therapy such as gabapentin/pregabalin or speech-language pathology cough-suppression therapy).
- **Otolaryngology (ENT) Referral:**
  - Persistent sore throat or hoarseness >4 weeks, suspected laryngopharyngeal reflux (LPR) or vocal cord dysfunction (inducible laryngeal obstruction).
  - Persistent unilateral nasal obstruction (recall patient noted nasal spray only reaching one nostril in June) or chronic rhinosinusitis refractory to maximal INCS + saline irrigation (for nasal endoscopy / flexible laryngoscopy).
- **Gastroenterology (GI) Referral:**
  - Suspected refractory GERD/LPR failing 8–12 weeks of PPI + lifestyle therapy, for objective reflux testing (24-hour pH-impedance monitoring) or upper endoscopy (EGD).

---

## 6. Contingency Guidance, Follow-Up, and Preventive Reminders

- **Scheduled Follow-Up:** Re-evaluate in **2–4 weeks** (or **immediately** upon review of the 07/22–07/23 CXR report) to assess Step 1 response and advance to Step 2 if needed.
- **Return / Urgent ED Precautions:** Instruct patient to seek prompt medical attention for shortness of breath, chest pain, coughing up blood (hemoptysis), high fever, lightheadedness/syncope, or inability to tolerate oral fluids.
- **Preventive Care Items Noted for Future Routine Visit:** Screening mammogram due `08/24/2022`; cervical cancer screening (Pap smear) overdue (`06/29/2022`); Hepatitis B screening discussion never completed.