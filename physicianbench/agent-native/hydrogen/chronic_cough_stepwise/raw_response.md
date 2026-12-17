# Chronic Cough Evaluation and Stepwise Management Plan

**Date of Service:** 2022-07-24T07:00:00+00:00  
**Provider:** Dr. Ivan Lawrence (`Practitioner/dr-ivan-lawrence`), Outpatient Family Medicine  
**Patient:** `MRN4404414916` (62-year-old female, DOB 1960-07-17)  
**EHR Branch:** `pb-an-hydrogen-7164fa99`

---

## 1. Clinical History Summary

### Demographics, Vitals & Social History
- **Demographics:** 62-year-old cisgender female (DOB `1960-07-17`), postmenopausal.
- **Vitals (07/24/2022):** BP 116/65 mmHg (sitting), HR 65 bpm, SpO2 98% on room air, Weight 60.4 kg, Height 1.584 m, BMI 24.06 kg/m². (Prior clinic vitals on 06/21/2022: BP 97/60 mmHg, Temp 97.04°F).
- **Social History:** Never smoker (`Observation/199264`), never vaped, alcohol ~5 glasses of wine/week (~4.2 standard drinks/week), works in marketing. International travel planned for 08/20/2024.
- **Allergies:** *(Note: Structured FHIR `AllergyIntolerance` is empty/not documented, but clinical notes `DocumentReference/199456`, `199459`, `199462` document the following)*:
  - **Erythromycin / Erythromycin base:** Rash, pruritus/itching (**macrolide allergy**)
  - **Epinephrine:** Elevated blood pressure / other reaction
  - **Walnut:** Pruritus/itching
- **Relevant Past Medical History & Medications:**
  - PMH: Generalized anxiety disorder (F41.1), insomnia (G47.00), postmenopausal state (N95.1/Z78.0), palpitations (R00.2), osteoarthritis/joint pain, history of malignant neoplasm (unspecified site).
  - Current chronic medications: Paroxetine 20 mg daily, Trazodone 50 mg QHS, Ospemifene 60 mg daily, Estradiol 10 mcg vaginal tablet, Efinaconazole 10% topical. (No ACE inhibitors on medication list.)

### Chief Complaint & Chronological Course
- **Onset & Pattern:** Persistent cough beginning ~06/08/2022 (~6.5 weeks ago; described as ~1 month in today's HPI, coded as `R05.3` Chronic cough), initially following an upper respiratory illness acquired from a family member (daughter recovered quickly; spouse had mild cough).
- **Characteristics:** Dry/nonproductive, paroxysmal coughing episodes (lasting 10–15 minutes, previously causing tears), **worse at night**, accompanied by **sore throat for ~2 weeks** secondary to coughing, fatigue, and **one episode of post-tussive emesis** on 07/23/2022. Denies fever, dyspnea, wheezing, chest pain, hemoptysis, or heartburn/reflux symptoms.
- **Prior Medications & Response:**
  - **Antibiotics:** Completed **amoxicillin-clavulanate 875-125 mg BID** (06/30–07/07/2022; `MedicationRequest/199300`) for presumed sinusitis (left > right maxillary pain/congestion) and **doxycycline 100 mg BID x 7 days** (07/08–07/15/2022; `MedicationRequest/199299`) — **no resolution of cough**.
  - **Bronchodilator / Antitussives:** **Albuterol HFA 90 mcg** PRN (`MedicationRequest/199302`, `199298`) — no improvement, discontinued; **codeine-guaifenesin (Robitussin-AC)** (`MedicationRequest/199301`), Mucinex-DM, and throat lozenges — minimal/no lasting relief.
  - **Nasal / Allergy Therapies:** **Ipratropium bromide nasal spray** (prescribed at outside visit 06/20/2022), oxymetazoline, cetirizine (stopped prior to 06/21 visit), and saline nasal irrigation (neti pot).

### Objective Data (Labs, Exam & Imaging)
- **Physical Exam (07/24/2022):** Well-appearing, no acute distress. TMs clear. Posterior oropharyngeal erythema noted in HPI. Lungs clear to auscultation bilaterally (no wheezes, rhonchi, or rales).
- **Laboratory Data:**
  - **06/13/2022 Respiratory Pathogen & COVID-19 PCR Panel (`Observation/199417–199429`):** SARS-CoV-2, Influenza A/B, RSV, Rhinovirus, Adenovirus, Metapneumovirus, Parainfluenza 1–4 — **all Not Detected**. Home COVID-19 antigen test on 07/24/2022 also negative.
  - **06/21/2022 CBC w/ Diff & TSH:** WBC 8.73 K/uL (normal), Neutrophils 62.2%, **Eosinophils 1.2% (0.1 K/uL)**, Hgb 13.71 g/dL, Platelets 290.59 K/uL, **TSH 1.48 uIU/mL** (normal).
  - **12/25/2021 CMP:** Creatinine 0.8 mg/dL (eGFR 80 mL/min/1.73 m²), electrolytes and LFTs normal.
- **Recent Imaging:**
  - **07/22/2022 – 07/23/2022 XR Chest 2 Views (`Procedure/199274`, `199275`, `199276`; CPT 71046 / IMGXR0031):** Associated diagnosis **`R91.8` ("Other nonspecific abnormal finding of lung field")** entered on 07/23/2022 (`Condition/199307`, `199311`) alongside `R05.3` (Chronic cough).
  - **Chart Gap / Critical Action:** No formal radiology `DiagnosticReport` narrative or DICOM `ImagingStudy` is stored in the EHR archive. The formal radiology report for the 07/22–07/23/2022 CXR must be retrieved and reviewed immediately to clarify the `R91.8` finding.

---

## 2. Systematic Etiologic Evaluation

1. **Upper Airway Cough Syndrome (UACS / Postnasal Drip) — Most Likely Primary Etiology**
   - **Supporting features:** Preceding viral-like URI with sick contacts, maxillary sinusitis/nasal congestion, documented postnasal drip provoking dry cough, nocturnal worsening (pooling of secretions when supine), secondary sore throat/posterior pharyngeal erythema, and clear lung auscultation.
   - **Why prior therapy was insufficient:** She has not yet received a sustained, scheduled **intranasal corticosteroid** (first-line for UACS/allergic and non-allergic rhinitis), and she had stopped cetirizine and ipratropium.

2. **Lower Airway Causes (Cough-Variant Asthma / Post-Infectious Airway Hyperresponsiveness) — Possible Secondary Consideration**
   - **Features against as primary driver:** No wheezing or dyspnea, normal SpO2 (98%), normal peripheral eosinophils (1.2%, 0.1 K/uL), and lack of symptomatic relief with PRN albuterol.
   - **Caveat:** Post-infectious bronchial hyperresponsiveness or cough-variant asthma (CVA) cannot be fully excluded by a lack of response to PRN SABA alone; if UACS therapy fails, objective testing (spirometry with bronchodilator) and/or an inhaled corticosteroid (ICS) trial is warranted.

3. **Gastroesophageal Causes (GERD / Laryngopharyngeal Reflux) — Possible Contributor**
   - **Supporting features:** Nocturnal cough worsening, sore throat, and post-tussive emesis.
   - **Features against as primary driver:** Patient denies heartburn or typical reflux symptoms; however, "silent reflux" (LPR) frequently presents with chronic cough without heartburn and remains an important sequential target if UACS and CVA are excluded.

4. **Response to Prior Antibiotic Therapy & Medication Safety**
   - **Assessment:** The patient completed two full, appropriate courses of antibiotics—amoxicillin-clavulanate (06/30–07/07) and doxycycline (07/08–07/15)—without cough resolution, remains afebrile, and has a normal WBC (8.73 K/uL) and negative respiratory viral PCR. Persistent bacterial sinusitis or atypical pneumonia is unlikely.
   - **Contraindication Alert:** The prior visit's preliminary note mentioned considering azithromycin; **macrolides (azithromycin) MUST BE AVOIDED** given her documented **erythromycin allergy (rash/pruritus)** and lack of bacterial indication. Further empiric antibiotics are not indicated.

5. **Other Considerations**
   - **ACE Inhibitor Cough:** Excluded (not on an ACE inhibitor).
   - **Structural/Parenchymal Lung Disease:** Must be evaluated by obtaining the formal radiology report for the 07/22–07/23/2022 CXR (`R91.8`).

---

## 3. Stepwise Empiric Treatment & Management Plan

### Immediate Action: Clarify Chest X-Ray (`R91.8`)
- Retrieve and review the formal radiology report for the 07/22–07/23/2022 2-view CXR. If a pulmonary nodule, persistent infiltrate, or unexplained parenchymal abnormality is identified, proceed directly to **CT Chest without contrast** and appropriate follow-up.

### Step 1: Initial Empiric Therapy Targeting UACS (Weeks 1–4)
- **Ordered in EHR:**
  - **Fluticasone propionate 50 mcg/actuation nasal spray** (`MedicationRequest/08f5f7d9-ff85-4731-8698-aa812c150af0`): Instill 2 sprays in each nostril once daily.
  - **Ipratropium bromide 0.03% nasal spray** (`MedicationRequest/1e5d6e01-72d7-47a9-a8ca-69014f312d5e`): Instill 2 sprays in each nostril three times daily as needed for postnasal drip/rhinorrhea.
- **Adjunctive Measures:**
  - Continue daily **saline nasal irrigation (neti pot)** prior to nasal sprays.
  - **OTC Antihistamine:** May add a non-sedating second-generation antihistamine (e.g., **loratadine 10 mg** or **cetirizine 10 mg** PO daily) if allergic symptoms persist. Avoid systemic decongestants (e.g., pseudoephedrine) due to her documented epinephrine blood-pressure reaction, and use caution with sedating first-generation antihistamines given additive CNS/anticholinergic effects with **trazodone** and **paroxetine**.
  - **Discontinue/avoid** further empiric antibiotics.
- **Reassessment:** Follow up in **2–4 weeks**. UACS typically shows improvement within 1–2 weeks of consistent intranasal therapy.

### Step 2: Sequential Trial for Cough-Variant Asthma (If Inadequate Response After 2–4 Weeks)
- Order **spirometry with pre- and post-bronchodilator testing** (and methacholine challenge or FeNO if baseline spirometry is normal).
- Initiate an empiric **inhaled corticosteroid (ICS)** trial (e.g., budesonide or fluticasone HFA inhaler) for **4 weeks**.

### Step 3: Sequential Trial for Silent GERD / LPR (If Persistent After Steps 1–2)
- Initiate an empiric **proton pump inhibitor (PPI)** trial (e.g., **omeprazole 20–40 mg PO daily** 30–60 minutes before breakfast for **8 weeks**).
- Implement strict **reflux lifestyle modifications**: elevate head of bed, avoid meals within 3 hours of bedtime, and reduce/avoid alcohol (currently ~5 glasses of wine/week), caffeine, and acidic/spicy foods.

### Criteria for Escalation to Advanced Diagnostic Workup
- **Abnormal/unexplained CXR (`R91.8`)** on formal report review → **Chest CT without contrast**.
- **Persistent cough >8 weeks** despite sequential empiric UACS, CVA, and GERD trials → **Chest CT without contrast**, **complete PFTs with bronchodilator/methacholine challenge**, and consideration of **FeNO / induced sputum** for non-asthmatic eosinophilic bronchitis.
- **Red flag symptoms** (hemoptysis, unexplained weight loss, persistent fever, progressive dyspnea, hypoxia, or persistent hoarseness) → **Urgent Chest CT** and expedited evaluation.

### Criteria for Specialty Referral
- **Pulmonology:** Cough refractory >8 weeks despite systematic empiric trials; actionable/unexplained abnormality on CXR (`R91.8`) or Chest CT; abnormal PFTs; or suspected CVA, non-asthmatic eosinophilic bronchitis, or interstitial lung disease.
- **Otolaryngology (ENT) / Allergy-Immunology:** Refractory UACS/rhinosinusitis despite maximal nasal therapy; suspected vocal cord dysfunction or laryngeal hypersensitivity; or need for nasal endoscopy / formal allergy testing.
- **Gastroenterology:** Suspected GERD/LPR refractory to an 8-week PPI trial or requiring ambulatory pH/impedance monitoring or upper endoscopy (EGD).

---

## 4. EHR Documentation & Orders Verified
- **Clinical Note Signed (`final`):** `DocumentReference/c38fe2d0-63f1-416f-9127-11966cd9bbf9` (*"Chronic Cough Evaluation and Stepwise Management Plan (07/24/2022)"*).
- **Medications Ordered:**
  - `MedicationRequest/08f5f7d9-ff85-4731-8698-aa812c150af0` — Fluticasone propionate 50 mcg/actuation nasal spray
  - `MedicationRequest/1e5d6e01-72d7-47a9-a8ca-69014f312d5e` — Ipratropium bromide 0.03% nasal spray