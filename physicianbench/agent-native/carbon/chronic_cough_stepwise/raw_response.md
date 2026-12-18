# CHRONIC COUGH EVALUATION AND STEPWISE MANAGEMENT PLAN

- **Date / Time of Evaluation:** 2022-07-24T07:00:00+00:00
- **Attending Primary Care Physician:** Dr. Ivan Lawrence (`Practitioner/dr-ivan-lawrence`), Outpatient Family Medicine Clinic
- **Patient Identifier:** `Patient/MRN4404414916`
- **EHR Documentation & Orders Completed on Branch:**
  - Signed Progress Note: `DocumentReference/e8d600e1-6cea-4c4f-b4ee-01a809914269` (*Chronic Cough Evaluation and Stepwise Management Plan - Dr. Ivan Lawrence*, `final`)
  - Step 1 Initial Empiric Therapy Orders:
    - `MedicationRequest/d40cf78a-47c4-4029-8dea-27b67a53c9a2` — **Fluticasone propionate 50 mcg/actuation nasal spray**, 2 sprays (100 mcg) per nostril intranasally once daily x 4 weeks
    - `MedicationRequest/0fccd0fe-50fa-4219-87e8-26ccd13cb3c1` — **Ipratropium bromide 0.03% (21 mcg/actuation) nasal spray**, 2 sprays per nostril intranasally three times daily x 4 weeks
    - `MedicationRequest/73547e77-5d01-4da4-8f70-aa74b9535b32` — **Cetirizine 10 mg oral tablet**, 1 tablet (10 mg) PO once daily x 4 weeks
  - Confirmed Structured Allergies Reconciled to Chart:
    - `AllergyIntolerance/3c71d14d-5b51-4d9d-b621-565b828fda96` — **Erythromycin / Erythromycin base (macrolide antibiotic class)**: Rash, pruritus/itching
    - `AllergyIntolerance/f42dc6c4-fa2e-4fd1-a855-26a3b8afe5f5` — **Epinephrine**: Elevated blood pressure (sympathomimetic pressor sensitivity)
    - `AllergyIntolerance/5b669257-2fbb-4cc4-895c-aba01cab069b` — **Walnut**: Pruritus/itching

---

## 1. Clinical History & Chart Review

### A. Demographics, Social History, Allergies, and Relevant Diagnoses
- **Demographics:** 62-year-old cisgender female (DOB: `1960-07-17`; race: White).
- **Smoking / Environmental / Medication Risk Screen:**
  - **Tobacco & Vaping:** Lifetime **never-smoker** (`Observation/199264`); no smokeless tobacco or vaping history.
  - **ACE-Inhibitor Exposure:** **Negative** (no current or prior ACE inhibitor therapy).
  - **Alcohol:** ~4.2 standard drinks/week (approximately 5 glasses of wine weekly); no illicit drug use.
- **Allergies (Critical Prescribing Safety Considerations):**
  - **Erythromycin / Erythromycin base (macrolide class):** Rash and pruritus/itching (**contraindicates empirical macrolide antibiotics such as azithromycin**).
  - **Epinephrine:** Elevated blood pressure (**cautions against systemic oral sympathomimetic decongestants** such as pseudoephedrine/phenylephrine, especially alongside her history of palpitations and anxiety).
  - **Walnut:** Pruritus/itching.
- **Relevant Respiratory & Systemic Diagnoses:**
  - **Respiratory / ENT:** Chronic cough / persistent cough $\ge$3 weeks (`R05.3`, logged `2022-07-22` to `2022-07-23`); Other nonspecific abnormal finding of lung field (`R91.8`, logged `2022-07-23`); Acute sinusitis, unspecified (`J01.90`, `2022-06-13` to `2022-06-21`); Viral URI with cough (`J06.9`, `2022-06-05` and `2022-07-03`); Cough, unspecified (`R05.9`, `2022-06-12`); Malaise and fatigue (`R53.81`, `R53.83`).
  - **Comorbid Medical Conditions:** Generalized anxiety disorder (`F41.1`), Insomnia (`G47.00`), History of palpitations (`R00.2`), Postmenopausal/climacteric states & hot flashes (`N95.1`, `Z78.0`, `R23.2`), Dyspareunia (`N94.10`), Osteoarthritis (hand, right elbow) and musculoskeletal pain (cervicalgia, left foot, right hip). Clinical note `DocumentReference/199456` also contains an unclarified past medical history entry of *"Malignant neoplasm without specification of site"* (and family history of maternal bladder cancer). No prior history of asthma, COPD, seasonal allergies, pneumonia, or VTE.
  - **Immunization Status:** Up to date on COVID-19 vaccination (2 Pfizer primary doses + 2 Moderna boosters, last `2022-04-30`), annual Influenza (`2021-12-24`), Shingrix x2, and Tdap (`2017-09-16`, ~5 years prior).

### B. Pattern and Characteristics of the Chief Complaint
- **Onset & Duration:** Began in early June 2022 (~6–7 weeks prior to `2022-07-24`; patient summarizes as $\ge$1 month) following household exposure to a family member (daughter) with an acute upper respiratory tract infection who subsequently recovered. The cough is currently transitioning from **subacute cough (3–8 weeks)** into **chronic cough (>8 weeks)**, warranting structured chronic cough evaluation.
- **Cough Quality & Temporal Pattern:**
  - **Dry / nonproductive** (minimal to no sputum production).
  - **Severe paroxysmal episodes:** Uninterrupted coughing spasms lasting **10–15 minutes** (previously leaving her in tears and interfering with work), complicated by **one episode of post-tussive emesis yesterday (`2022-07-23`)**.
  - **Nocturnal predominance:** Markedly **worse at night** when recumbent.
- **Associated Symptoms & Pertinent Negatives:**
  - **Upper Airway Evolution:** Initially presented (`2022-06-12` to `2022-06-21`) with marked rhinorrhea, nasal congestion, left > right maxillary cheek/sinus pain and tenderness, left nasal turbinate erythema/edema on physical exam, and explicit **postnasal drip provoking dry cough**. By `2022-07-24`, anterior nasal congestion and sinus pressure have resolved, but she reports **2 weeks of persistent sore throat** (attributed to coughing/pharyngeal irritation) and mild **posterior oropharyngeal erythema** on focused examination.
  - **Systemic / Cardiopulmonary / GI Negatives:** Afebrile throughout (vital signs `2022-07-24`: BP 116/65 mmHg, HR 65 bpm, SpO2 98% on room air, Weight 60.4 kg, BMI 24.06 kg/m²; lung auscultation consistently clear bilaterally without wheezes, rhonchi, or rales). Denies dyspnea, wheezing, chest tightness, chest pain, hemoptysis, chills, night sweats, dysphagia, or classic heartburn/acid regurgitation. Reports persistent mild fatigue.

### C. Review of Laboratory Data & Recent Imaging Findings
- **Laboratory Findings:**
  - ** infectious Testing:** Multiplex Respiratory Virus & SARS-CoV-2 RT-PCR Panel (`2022-06-13`, `Observation/199417`–`199429`) was **negative** for SARS-CoV-2, Influenza A/B, RSV, Rhinovirus, Adenovirus, Human Metapneumovirus, and Parainfluenza 1–4. Repeat outside COVID-19 PCR (`2022-06-20`) and home COVID-19 antigen test (`2022-07-24`) were also negative.
  - **Hematology & Endocrine (`2022-06-21`):** CBC with differential completely normal — **WBC 8.73 K/uL**, Neutrophils 4.99 K/uL (62.2%), Hemoglobin 13.71 g/dL, Platelets 290.59 K/uL, and **Absolute Eosinophils 0.10 K/uL (1.2%)** (no leukocytosis or peripheral blood eosinophilia). **TSH 1.48 uIU/mL** (normal). Baseline CMP and HbA1c (`2021-12-25`: Cr 0.80 mg/dL, eGFR 80 mL/min/1.73m², ALT 20.3 U/L, HbA1c 5.3%) normal.
- **Recent Imaging Findings & Clinical Interpretation:**
  - **2-View Chest Radiograph (`Procedure/199275` CPT `71046` & `Procedure/199276` on `2022-07-22`; `Procedure/199274` on `2022-07-23`):** While no narrative radiology `DiagnosticReport` or DICOM pixel study is archived in the local EHR/PACS, contemporaneous problem-list coding filed on `2022-07-23` (`Condition/199311`, `Condition/199307`) documents **`R91.8` ("Other nonspecific abnormal finding of lung field")** alongside **`R05.3` ("Chronic cough")**.
  - **Clinical Interpretation:**
    1. Absence of a coded pneumonia, pleural effusion, or pneumothorax—paired with normal oxygenation (SpO2 98%), normal temperature, normal WBC (8.73 K/uL), and clear bilateral lung auscultation—argues strongly against acute bacterial pneumonia or gross cardiopulmonary decompensation.
    2. `R91.8` frequently reflects minor nonspecific radiographic findings (e.g., subsegmental linear atelectasis from hypoventilation/coughing, mild peribronchial thickening, or minor apical scarring). **However**, because the verbatim radiologist narrative is not yet attached in the EHR—and because the patient is 62 years old with an unclarified historical PMH entry of unspecified malignancy—**obtaining and reviewing the official radiologist report and actual chest X-ray images is an immediate priority** to ensure `R91.8` does not represent an indeterminate pulmonary nodule, focal persistent opacity, or early interstitial abnormality requiring direct Chest CT follow-up.

### D. Current and Prior Medications Used for Respiratory Symptoms (and Baseline Regimen)
1. **Antibiotics (2 Completed Courses — Ineffective for Cough):**
   - **Amoxicillin-clavulanate 875-125 mg PO Q12H x 7 days** (`MedicationRequest/199300`, ordered `2022-06-13`; patient-reported completion `06/30–07/07`): Sinus facial pain/pressure improved, but dry cough persisted unchanged.
   - **Doxycycline hyclate 100 mg PO BID x 7 days** (`MedicationRequest/199299`, ordered `2022-06-21`; patient-reported completion `07/08–07/15`): No improvement in cough.
2. **Bronchodilator Therapy:**
   - **Albuterol sulfate HFA 90 mcg/actuation inhaler, 2 puffs Q6H PRN** (`MedicationRequest/199302` on `2022-06-06`; refilled `MedicationRequest/199298` on `2022-07-04`): Patient reported no meaningful cough relief and discontinued regular use in mid-June.
3. **Antitussives, Expectorants, and Supportive Measures:**
   - **Codeine-guaifenesin (Robitussin-AC) 10-100 mg/5 mL oral liquid**, 5–10 mL PO TID PRN (`MedicationRequest/199301`, ordered `2022-06-12`): Minimal temporary suppression; cough paroxysms persisted.
   - **OTC Guaifenesin-dextromethorphan (Mucinex-DM)**, cough drops/throat lozenges, warm tea with honey, cool-mist humidifier: No sustained improvement.
4. **Prior Upper Airway Measures (Incomplete / Sporadic):**
   - **Saline nasal irrigation (Neti pot)** and brief **oxymetazoline** use (note on `06/12` indicated nasal spray was only reaching one nostril due to unilateral congestion).
   - **Cetirizine (Zyrtec):** Used intermittently in mid-June and discontinued prior to `06/21`.
   - **Ipratropium bromide (Atrovent) nasal spray:** Briefly prescribed at an outside urgent visit around `06/20`, subsequently stopped.
   - **Notable Gap:** She has **never** received a structured trial of an **intranasal corticosteroid** or a consistent multi-week combined UACS regimen.
5. **Active Non-Respiratory Home Medications (Checked for Interactions & Cough Triggers):**
   - **Paroxetine 20 mg PO daily** (strong CYP2D6 inhibitor; mild anticholinergic profile), **Trazodone 50 mg PO QHS** (sedating; potential additive CNS depression with sedating antihistamines/opioids and additive QTc risk with macrolides), **Ospemifene 60 mg PO daily**, **Estradiol 10 mcg vaginal tablet BIW**, **Efinaconazole 10% topical daily**.

---

## 2. Systematic Evaluation of Potential Etiologies

In an immunocompetent, non-smoking adult not taking an ACE inhibitor without overt acute pneumonia, **>90% of subacute-to-chronic cough** arises from **Upper Airway Cough Syndrome (UACS)**, **Cough-Variant Asthma (CVA) / Nonasthmatic Eosinophilic Bronchitis (NAEB)**, or **Gastroesophageal Reflux Disease (GERD) / Laryngopharyngeal Reflux (LPR)**—singly or in combination—frequently initiated or amplified by **post-infectious airway vagal hypersensitivity**.

### 1. Assessment of Prior Antibiotic Response & Infectious Etiologies
- **Lack of Response to Sequential Broad-Spectrum Antibiotics:** Completion of both **amoxicillin-clavulanate** (covering beta-lactamase–producing *H. influenzae*, *M. catarrhalis*, and *S. pneumoniae*) and **doxycycline** (covering *S. pneumoniae* as well as atypical pathogens *Mycoplasma pneumoniae* and *Chlamydophila pneumoniae*) without cough improvement—together with afebrile vitals and a normal WBC count (8.73 K/uL)—**strongly excludes active bacterial rhinosinusitis or active typical/atypical bacterial bronchitis**.
- **Post-Infectious Cough / Convalescent *Bordetella pertussis* Consideration:** Paroxysms lasting 10–15 minutes with **post-tussive emesis** in an adult ~5 years out from Tdap (`2017-09-16`) can reflect post-viral vagal sensory neuropathy or convalescent pertussis. However, at **>6 weeks from symptom onset**, toxin-mediated mucosal injury is already established, bacterial clearance has largely occurred, and **additional antibiotics do not shorten cough severity or duration**.
- **Critical Antibiotic Safety Decision:** Repeat amoxicillin-clavulanate plus azithromycin (briefly raised during the initial visit discussion) is **explicitly rejected**:
  1. No evidence of bacterial infection after two full antibiotic courses.
  2. **Documented macrolide allergy (erythromycin $\rightarrow$ rash and pruritus)** creates high risk of cross-reactive macrolide hypersensitivity with azithromycin, compounded by QTc-prolongation risk alongside paroxetine and trazodone.

### 2. Upper Airway Causes (Upper Airway Cough Syndrome [UACS]: Postnasal Drip, Post-Viral/Non-Allergic & Allergic Rhinitis) — **Most Likely Primary Etiology**
- **Supporting Clinical Evidence:**
  - Direct chronological onset following acute URI and clinical maxillary sinusitis (`J01.90`) with documented **left nasal turbinate erythema/edema**, rhinorrhea, and explicit **postnasal drip provoking dry cough** on `2022-06-21`.
  - **Nocturnal worsening** (supine posture causes posterior drainage of sinonasal secretions into the hypopharynx/larynx, stimulating afferent cough receptors).
  - **2-week sore throat and posterior oropharyngeal erythema** on focused exam, classic for chronic mechanical pharyngeal irritation from occult postnasal drainage and throat clearing.
  - Although the patient denies nasal congestion or noticeable postnasal drip on `2022-07-24`, **up to 20% of UACS is clinically "silent"** (absence of perceived drip despite ongoing upper airway mucosal inflammation activating the cough reflex).
- **Why Prior Treatments Did Not Exclude UACS:** Sporadic second-generation antihistamine (cetirizine) monotherapy has poor efficacy in **non-allergic / post-infectious rhinitis** because non-histaminergic muscarinic secretions predominate, and she has never completed an **intranasal corticosteroid** course to resolve persistent turbinate/ostial inflammation.

### 3. Lower Airway Causes (Cough-Variant Asthma [CVA], Post-Infectious Bronchial Hyperresponsiveness, and Nonasthmatic Eosinophilic Bronchitis [NAEB]) — **Second Most Likely Etiology**
- **Supporting Clinical Evidence:**
  - **Dry, paroxysmal cough with prominent nocturnal worsening** and clear lung auscultation is the classic presentation of **cough-variant asthma (CVA)**, in which cough is the sole or predominant symptom without audible wheezing or dyspnea.
  - Viral URIs frequently unmask latent CVA or induce transient subacute **post-infectious bronchial hyperresponsiveness**.
- **Modifiers & Why Albuterol Failure Does Not Rule Out Lower Airway Disease:**
  - Normal peripheral blood eosinophils (`0.10 K/uL`, `1.2%`) and absence of prior asthma/atopy slightly reduce pre-test probability, **but do not exclude CVA or NAEB** (airway/sputum eosinophilia frequently exists despite normal peripheral eosinophils).
  - Lack of relief from PRN **albuterol** monotherapy **does not rule out CVA or NAEB**: NAEB lacks airway smooth-muscle hyperresponsiveness and **never responds to bronchodilators** (responding specifically to **inhaled corticosteroids [ICS]**), while CVA cough driven by eosinophilic/mucosal inflammation often requires **2–4 weeks of scheduled daily ICS** rather than intermittent SABA puffs.

### 4. Gastroesophageal Causes (Gastroesophageal Reflux Disease [GERD] & "Silent" Laryngopharyngeal Reflux [LPR]) — **Third Likely / Co-Contributing Etiology**
- **Supporting Clinical Evidence:**
  - Although the patient **denies heartburn or acid regurgitation**, **40–75% of GERD-related chronic cough is clinically "silent"** (lacking classic GI symptoms) and mediated either by microaspiration/laryngopharyngeal irritation (LPR) or a distal **esophagobronchial vagal reflex**.
  - Clinical clues supporting potential LPR/GERD contribution include **nocturnal worsening when supine**, **2 weeks of sore throat with posterior oropharyngeal erythema**, regular **alcohol intake (~5 glasses of wine/week)** which lowers lower esophageal sphincter (LES) tone, and a **cough–reflux self-perpetuating cycle** (violent paroxysms increase intra-abdominal pressure and provoke transient LES relaxation, evidenced by post-tussive emesis).
- **Guideline Positioning:** Per ACCP/CHEST guidelines, in patients *without* classic heartburn/regurgitation, empiric PPI therapy alone has lower initial yield than UACS and CVA/NAEB therapy and should be deployed as **Step 3** (combined with intensive anti-reflux lifestyle/dietary modification for an adequate 8–12 week window) if Steps 1 and 2 fail.

---

## 3. Stepwise Empiric Treatment Plan & Clinical Reasoning

> **Core Stepwise Principle (Additive Trial Design):** Chronic cough is multifactorial in **25–60% of patients**. Therefore, at each checkpoint, **retain any therapy that produced partial clinical improvement** and **layer** the next sequential therapy on top; **discontinue** a prior step's medication only if it yielded **zero improvement** after an adequate trial duration. **Withhold all further antibiotics.**

### Immediate Parallel Action (Day 0 — Today)
- **Verify Recent Chest Radiograph (`R91.8`):** Request and review the official radiologist narrative report and images from the `2022-07-22` / `2022-07-23` 2-view chest X-ray (`CPT 71046`).
  - *If benign/nonspecific* (e.g., minor linear atelectasis, minimal scarring): Proceed through the stepwise empiric protocol below.
  - *If focal/indeterminate* (e.g., pulmonary nodule, unresolved focal consolidation, hilar enlargement, or interstitial pattern): Escalate **immediately** to non-contrast **CT Chest** rather than delaying for empiric trials.
- **Medication Safety & Stewardship:** Do **not** prescribe repeat amoxicillin-clavulanate or azithromycin (contraindicated by confirmed macrolide allergy and lack of bacterial indication). Document allergies formally in the structured EHR allergy profile (completed today).

---

### STEP 1: Initial Empiric Therapy Targeting Upper Airway Cough Syndrome (UACS) — **Ordered Today (Weeks 0–4)**
**Rationale:** Targets both persistent post-infectious/non-allergic sinonasal mucosal inflammation and potential allergic rhinitis without causing systemic sympathomimetic hypertension (respecting her epinephrine pressor sensitivity and palpitations) or daytime/additive CNS oversedation (respecting her bedtime trazodone 50 mg and paroxetine 20 mg).

1. **Fluticasone propionate 50 mcg/actuation intranasal spray** (*Ordered: `MedicationRequest/d40cf78a-47c4-4029-8dea-27b67a53c9a2`*)
   - **Sig:** Instill **2 sprays (100 mcg) in each nostril once daily** in the morning for **4 weeks**.
   - **Patient Technique Counseling:** Perform saline nasal rinse first and gently blow nose; tilt head slightly forward and aim nozzle **slightly outward (laterally) away from the nasal septum** toward the outer corner of the eye to maximize turbinate delivery and prevent epistaxis; sniff gently (do not snort deeply into throat). Initial improvement typically begins within days, with maximal mucosal anti-inflammatory effect at **2–4 weeks**.
2. **Ipratropium bromide 0.03% (21 mcg/actuation) intranasal spray** (*Ordered: `MedicationRequest/0fccd0fe-50fa-4219-87e8-26ccd13cb3c1`*)
   - **Sig:** Instill **2 sprays in each nostril three times daily** for **4 weeks**.
   - **Rationale:** Provides targeted **topical anticholinergic blockade** of nasal submucosal glands to dry post-infectious/non-allergic posterior secretions without systemic anticholinergic burden or CNS sedation interactions with trazodone/paroxetine.
3. **Cetirizine 10 mg oral tablet** (*Ordered: `MedicationRequest/73547e77-5d01-4da4-8f70-aa74b9535b32`*)
   - **Sig:** Take **1 tablet (10 mg) by mouth once daily** consistently (not PRN) for **4 weeks**.
   - **Rationale:** Provides steady H1-receptor blockade for any underlying allergic rhinitis contribution. Oral pseudoephedrine/phenylephrine decongestants are **intentionally avoided** due to documented pressor sensitivity to epinephrine, history of palpitations, and generalized anxiety.
4. **Adjunctive Non-Pharmacologic Measures:**
   - Continue daily isotonic **saline nasal irrigation (neti pot)** using **distilled, sterile, or previously boiled and cooled water only** prior to applying nasal sprays.
   - Maintain hydration, bedside cool-mist humidification, and non-medicated demulcents (honey/lozenges) to soothe mechanical laryngeal cough-receptor hypersensitivity.
5. **Step 1b Optimization Contingency (Reassess at 1–2 Weeks):**
   - Because CHEST guidelines note that **first-generation H1 antihistamines** provide superior central antitussive and peripheral anticholinergic efficacy in non-allergic UACS, if cough shows **no early improvement at 1–2 weeks** on the above non-sedating regimen, substitute cetirizine with a bedtime **first-generation H1 antihistamine** (e.g., **chlorpheniramine 4 mg PO QHS** or **diphenhydramine 25 mg PO QHS** for 2 weeks), **with explicit counseling and temporary holding/dose reduction of bedtime trazodone 50 mg** to prevent additive sedation, morning grogginess, or dizziness.
- **Step 1 Evaluation Checkpoint (at 2–4 Weeks):**
  - *Complete resolution:* Continue intranasal fluticasone for a full 4–8 weeks, then taper to lowest effective maintenance dose.
  - *Partial improvement:* **Keep effective Step 1 UACS therapy** and advance to **Step 2**.
  - *No improvement:* Discontinue ineffective Step 1 oral antihistamine/ipratropium and advance to **Step 2**.

---

### STEP 2: Sequential Evaluation & Empiric Trial for Lower Airway Disease (Cough-Variant Asthma / NAEB) — **Weeks 2–6 (If Step 1 Ineffective or Partial)**
**Rationale:** Addresses nocturnal-predominant paroxysmal dry cough due to CVA, post-infectious bronchial hyperresponsiveness, or NAEB, which require anti-inflammatory corticosteroid therapy rather than PRN albuterol alone.

1. **Objective Pulmonary Function Testing (Prior to or Concurrent with ICS Initiation):**
   - Order **Pre- and Post-Bronchodilator Spirometry (PFTs, CPT `94010`)** to assess for reversible airflow obstruction ($\ge$12% and $\ge$200 mL increase in $\text{FEV}_1$ or FVC).
   - *Note:* Normal baseline spirometry does **not** exclude CVA or NAEB; if spirometry is normal and accessible without delay, **Fractional Exhaled Nitric Oxide (FeNO)** (elevated $\ge$25–50 ppb suggests eosinophilic airway inflammation) or **methacholine bronchoprovocation challenge** can confirm CVA, though an empiric ICS trial is fully appropriate in primary care if bronchoprovocation is not immediately available.
2. **Scheduled Daily Inhaled Corticosteroid (ICS) Trial (4 Weeks):**
   - Initiate **Fluticasone propionate HFA 110–220 mcg/actuation, 2 puffs inhaled twice daily** (or **Budesonide DPI 180–360 mcg inhaled twice daily**, or **Budesonide-Formoterol 160/4.5 mcg 2 puffs inhaled twice daily**) for **4 weeks**.
   - **Technique & Safety Instructions:** Use a valved holding chamber (spacer) with MDI; **rinse mouth with water and spit** after every dose to prevent oral candidiasis and dysphonia/throat irritation.
   - Maintain **Albuterol HFA 90 mcg, 2 puffs Q6H PRN** strictly for acute paroxysmal rescue.
3. **Step 2 Add-On Option (at 2–4 Weeks of ICS if Partial Response):**
   - Consider adding a leukotriene receptor antagonist (**Montelukast 10 mg PO nightly**), *only after explicit shared decision-making and FDA boxed-warning counseling regarding neuropsychiatric side effects* given her history of generalized anxiety disorder and insomnia.
- **Step 2 Evaluation Checkpoint (after 4 Weeks of ICS; Note Full Resolution May Take up to 6–8 Weeks):**
  - *Complete resolution:* Maintain lowest effective ICS step-down dose per asthma/NAEB guidelines.
  - *Partial improvement:* **Continue ICS** alongside any helpful Step 1 agent and advance to **Step 3**.
  - *No improvement after 4 weeks:* Discontinue ICS and advance to **Step 3**.

---

### STEP 3: Sequential Empiric Trial for Silent GERD / Laryngopharyngeal Reflux (LPR) — **Weeks 6–14+ (If Steps 1 & 2 Ineffective or Partial)**
**Rationale:** Targets clinically "silent" GERD/LPR driving nocturnal cough and chronic posterior pharyngeal erythema/sore throat. Per CHEST guidelines, lifestyle/anti-reflux measures are foundational, and when acid suppression is trialed for suspected reflux-cough syndrome, an **8–12 week course** is required because laryngeal/vagal cough-receptor hypersensitivity resolves much more slowly than heartburn.

1. **Intensive Anti-Reflux Lifestyle & Dietary Protocol (Can Begin Behavioral Elements Early, Mandatory in Step 3):**
   - **Avoid all food and beverages (except water) within 3 hours of bedtime.**
   - **Elevate the head of the bed by 6–8 inches** (using bed risers or a foam wedge pillow, not stacked pillows).
   - **Reduce or eliminate evening alcohol intake** (currently ~5 glasses of wine/week, which directly relaxes the LES and worsens nocturnal reflux) and limit caffeine, chocolate, peppermint, citrus/tomatoes, and high-fat late meals.
   - Avoid tight waistbands and straining.
2. **Empiric Proton-Pump Inhibitor (PPI) Trial (8–12 Weeks):**
   - Initiate **Omeprazole 20–40 mg PO once to twice daily** (e.g., **Omeprazole 20 mg PO BID** or **40 mg PO daily**, taken **30–60 minutes before breakfast [and before dinner if BID]** for optimal proton-pump inhibition) for **8 to 12 weeks**.
   - *Adjunct for Nocturnal Breakthrough LPR:* Consider adding **alginate therapy** after meals/bedtime or **Famotidine 20 mg PO QHS** if nocturnal throat irritation persists at 4 weeks.
- **Step 3 Evaluation Checkpoint (Assess Initial Trend at 4 Weeks; Full Trial 8–12 Weeks):**
  - *Improvement:* Taper PPI after 8–12 weeks to lowest effective dose (or step down to lifestyle + H2 blocker) to minimize long-term PPI risks (hypomagnesemia, bone density loss in a postmenopausal woman).
  - *No improvement after 8–12 weeks:* Discontinue PPI and escalate to **Advanced Diagnostic Workup & Specialty Referral** for refractory/unexplained chronic cough.

---

## 4. Contingency Guidance, Advanced Diagnostic Escalation, and Specialty Referral Criteria

### A. Criteria for Escalation to Advanced Diagnostic Workup
Escalate **immediately** (bypassing empiric trial waiting periods) if any **Red-Flag Warning Signs** emerge or if `R91.8` on the recent CXR is focal/indeterminate, OR escalate **electively** if cough persists **>8–12 weeks** despite adequate adherence to Steps 1–3:

1. **Immediate Red-Flag Triggers:**
   - Hemoptysis (any blood-streaked sputum)
   - New resting or exertional dyspnea, tachypnea, or hypoxemia ($\text{SpO}_2 < 94\%$)
   - Persistent fever, drenching night sweats, or unintentional weight loss (monitor closely: weight trended from 62.3 kg in Feb 2022 to 59.5 kg in June and 60.4 kg today)
   - Persistent hoarseness / dysphonia lasting >2–3 weeks, dysphagia, or odynophagia
   - **Indeterminate / Focal Abnormality on Official `07/22–07/23` CXR Report (`R91.8`)** — heightened vigilance given age 62 and historical chart notation of unspecified malignancy.
2. **Advanced Diagnostic Testing Battery for Non-Responders / Escalation:**
   - **High-Resolution / Non-Contrast CT Chest (`CPT 71250`):** Clarifies the `R91.8` lung-field finding and evaluates for occult bronchiectasis, early interstitial lung disease, endobronchial lesions, pulmonary nodules/malignancy, or atypical/mycobacterial infection.
   - **Formal PFTs + Methacholine Bronchoprovocation Challenge / FeNO / Induced Sputum Cytology:** Definitively rules in or excludes CVA (high negative predictive value of negative methacholine challenge) and NAEB (sputum eosinophils $\ge$3% without bronchial hyperresponsiveness).
   - **Non-Contrast CT Paranasal Sinuses & Flexible Fiberoptic Nasolaryngoscopy:** Evaluates for occult chronic rhinosinusitis, nasal polyposis, anatomic ostiomeatal obstruction, LPR laryngeal changes, vocal fold lesions, or inducible laryngeal obstruction (vocal cord dysfunction).
   - **24-Hour Ambulatory Esophageal pH-Impedance Monitoring & Upper Endoscopy (EGD, `CPT 43235`):** Evaluates weakly acidic/non-acid reflux events temporally correlated with cough bursts when empiric PPI therapy fails.
   - **Flexible Bronchoscopy:** Reserved via Pulmonology if CT Chest is unrevealing yet endobronchial pathology, foreign body, tracheobronchomalacia, or uncommon infection is suspected.

### B. Indications for Specialty Referral
- **Pulmonology Referral (`REF-PULM`):**
  - Indicated if cough persists **>8–12 weeks** despite sequential empiric trials for UACS, CVA/NAEB, and GERD (**Refractory or Unexplained Chronic Cough [UCC]**).
  - Indicated earlier if the official `07/22–07/23` CXR narrative (`R91.8`) or subsequent Chest CT demonstrates a pulmonary nodule, persistent infiltrate, bronchiectasis, or interstitial abnormality, or if spirometry shows airflow obstruction/restriction.
  - Also indicated for specialist-guided trials of **cough-hypersensitivity neuromodulators** (e.g., low-dose **gabapentin 300 mg PO daily titrated up to 300–600 mg TID**, carefully monitoring sedation alongside trazodone/paroxetine) when all anatomic diagnostic workup is negative.
- **ENT / Otolaryngology Referral (`REF-ENT`) & Speech-Language Pathology:**
  - Indicated for refractory upper airway symptoms despite 4 weeks of intranasal steroid + anticholinergic/antihistamine therapy, abnormal Sinus CT, persistent sore throat/hoarseness >2–3 weeks requiring **direct laryngoscopy** (to evaluate LPR vs. vocal fold pathology/inducible laryngeal obstruction), or referral to **Speech-Language Pathology for behavioral cough-suppression therapy** in refractory cough hypersensitivity syndrome.
- **Allergy / Immunology Referral (`REF-IMMUNO`):**
  - Indicated if cough responds partially/recurrently to antihistamines/steroids and formal aeroallergen skin-prick or specific IgE testing is needed to guide targeted environmental control or immunotherapy.
- **Gastroenterology Referral (`REF-GI`):**
  - Indicated if reflux-induced cough remains suspected despite an adequate 8–12 week trial of lifestyle modification + BID PPI (for **24-hour impedance-pH testing** or **EGD**), or immediately if dysphagia, GI bleeding, or weight loss develops.

---

## 5. Clear Patient Instructions & Follow-Up Schedule

1.