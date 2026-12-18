# GERIATRIC MEDICINE OUTPATIENT CONSULTATION & FOLLOW-UP NOTE
## Chronic Cough Evaluation and Empiric Treatment Plan

**Date/Time of Visit:** February 9, 2022, 08:00 UTC  
**Clinic:** Outpatient Senior Care Clinic  
**Attending Physician:** Dr. Helen Wright (`Practitioner/dr-helen-wright`)  
**Patient:** `MRN3938315787`  
**Demographics:** 93-year-old female (DOB: 1928-10-18)  
**Allergies:** No known drug allergies documented in recent clinical notes (structured FHIR `AllergyIntolerance` record not yet populated; verify and reconcile with caregiver)  
**Caregiver / Communication:** Widowed (>40 years), lives with attentive daughter in a single-story home; primary language is non-English (daughter assists with translation and medication administration); active advance directive on file (04/20/2017).

---

## 1. CLINICAL HISTORY & PRIOR WORKUP REVIEW

### Chief Complaint & History of Present Illness
The patient is a 93-year-old woman presenting for routine geriatric follow-up of a **longstanding chronic cough (`R05.3`) that has recently worsened** with severe paroxysms despite multiple prior empiric treatments. The cough is predominantly dry—causing throat irritation and redness—though at times described as "deep-seated." At her 02/01/2022 clinic visit, omeprazole 20 mg nightly was started for suspected reflux-mediated cough and a CT Chest/Abdomen/Pelvis with IV contrast was ordered. On 02/02/2022, family contacted the clinic expressing concern that the cough remained unimproved and requesting expedited imaging. Her CT was completed on 02/07/2022 (`DocumentReference/199262`).

### Relevant Comorbidities & Functional Status
- **Pulmonary / Airway:** Chronic cough (`R05.3`), postnasal drip (`R09.82`), allergic rhinitis (`J30.9`), history of bronchitis with bronchospasm (`J20.9`, May–June 2021), exertional dyspnea with daughter-witnessed **wheezing** after walking a couple of blocks (12/06/2021), multiple pulmonary nodules (`R91.1`, `R91.8`), mild pulmonary hypertension (05/29/2017, RVSP 35 mmHg), enlarged pulmonary artery (`I28.8`), remote symmetric inflammatory hilar/mediastinal lymphadenopathy (2019).
- **Gastrointestinal:** Gastroesophageal reflux disease without esophagitis (`K21.9`), history of colon cancer (1989 s/p hemicolectomy and chemotherapy; recurrent/second primary ascending colon cancer 2017, BRAF V600E+, MLH1/PMS2-deficient, T3N0 s/p laparoscopic right hemicolectomy 06/18/2017), irritable bowel syndrome (`K58.9`), chronic constipation (`K59.00`; notably intolerant to acetaminophen-codeine due to GI upset/constipation).
- **Cardiovascular:** Paroxysmal atrial fibrillation (`I48.0`, loop recorder in place, on apixaban 2.5 mg BID, **not on rate-control therapy**), sick sinus syndrome (2016), history of bradycardia, RBBB, PVCs, prior NSTEMI (2016, unremarkable coronary angiogram), essential hypertension (`I10` — treated with **irbesartan [ARB]**, amlodipine, torsemide; **NOT on an ACE inhibitor**), hyperlipidemia (`E78.00`).
- **Musculoskeletal / Neurologic / Endocrine / Renal:** Osteoporosis (`M81.0`, on weekly alendronate 70 mg), calcium pyrophosphate deposition disease (CPPD, on colchicine 0.6 mg BID and maintenance prednisone 5 mg daily following recent 20-day taper), osteoarthritis, lumbar scoliosis (`M41.9`), postherpetic neuralgia/polyneuropathy (on lidocaine 5% patches and gabapentin 100 mg QHS), hypothyroidism (`E03.9`, on levothyroxine 50 mcg QAM), prediabetes (`R73.03`, HbA1c 5.8%), chronic hyponatremia (`E87.1`), hypomagnesemia (`R79.0`, on magnesium oxide 400 mg daily), restless legs syndrome (pramipexole 0.5 mg QHS), stable right renal mass (`N28.89`), thyroid nodule (due for repeat ultrasound).
- **Geriatric Functional Assessment:** Dependent in ADLs and IADLs; ambulates slowly with a cane/family assistance (no falls in past year); **full upper and lower dentures**; bilateral hearing aids; denies overt dysphagia; good appetite without recent weight loss.

### Relevant Vitals & Laboratory Data
- **Vitals (02/01/2022):** BP 117/64 mmHg, Temp 97.04°F (prior HR 73–77 bpm; weight not documented in structured vitals—obtain at clinic check-in).
- **Renal Function (02/06/2022):** POC ISTAT Creatinine 0.9 mg/dL, eGFR 60 mL/min/1.73 m² (CKD-EPI 2021).
- **Comprehensive Labs (12/02/2021):**
  - CBC: WBC 9.2 K/uL, Hgb 12.8–13.2 g/dL, Plt 285–292 K/uL; **Eosinophils 1.3% (absolute 0.12–0.13 K/uL — normal, though patient recently received systemic steroids)**.
  - CMP: Na 136.6 mmol/L, K 3.6–3.7 mmol/L, BUN 35 mg/dL (mildly elevated), Cr 0.87–0.90 mg/dL, Ca 9.3–9.6 mg/dL, Albumin 3.9–4.0 g/dL, AST 19 U/L, ALT 30 U/L, Alk Phos 67 U/L, Total Bilirubin 0.6 mg/dL.
  - Other: TSH 2.90–2.95 uIU/mL (euthyroid), CEA 3.0 ng/mL (normal <5), HbA1c 5.8%, Ferritin 98–102 ng/mL, Transferrin Sat 12.5–13% (low).

### Prior Cough Workup (PFTs & Serial CT Imaging)
- **Pulmonary Function Testing (PFTs / Spirometry):** **No PFTs or spirometry results are documented in the EHR.** A prior 2019 pulmonary assessment attributed her chronic cough to likely reflux, but objective airflow/bronchodilator reversibility testing has not been completed or is unavailable.
- **Serial CT Imaging:**
  - `05/05/2017` CT CAP: Scattered pulmonary nodules.
  - `03/03/2019` CT CAP: Bilateral nonspecific pulmonary nodules, unchanged; mild nonspecific right hilar lymphadenopathy.
  - `03/19/2019` PET/CT: No hypermetabolic lung masses; mildly hypermetabolic symmetric mediastinal/hilar lymph nodes favored inflammatory.
  - `06/09/2021` CT Chest w/o contrast: Slight interval growth of a **5 × 3 mm part-solid nodule in the right upper lobe (RUL)** compared to 03/03/2019, likely within the adenocarcinoma spectrum; stable solid micronodules.
  - **`02/07/2022` CT Chest/Abdomen/Pelvis with IV contrast (`DocumentReference/199262`):**
    - **RUL 5 mm part-solid nodule (3 mm solid component):** **Unchanged/stable** compared to 06/09/2021 (series 4, image 52); likely within the adenocarcinoma spectrum. Fleischner Society recommendation: follow-up CT in 12 months (~February 2023).
    - **Scattered bilateral pulmonary micronodules:** Stable/unchanged; no new pulmonary nodules.
    - **Airways / Parenchyma:** **Bilateral lower-lobe mosaic attenuation pattern** (suggestive of **small airways disease**), **mild cylindrical bronchiectasis in the lower lobes**, and mild dependent basilar atelectasis. No pleural effusion; no significant mediastinal/hilar lymphadenopathy; normal heart size; coronary and thoracic aortic atherosclerotic calcification.
    - **Abdomen/Pelvis:** Stable **1.3 cm enhancing right renal mass** (unchanged); status post right hemicolectomy with **no evidence of colon cancer recurrence**.

### Assessment of Current Cough-Related Medications & Effectiveness
| Medication | Current Regimen | Clinical Effectiveness & Issues Identified |
|---|---|---|
| **Fluticasone propionate (Flonase) nasal spray** | Previously 1 spray/nostril BID; formally stopped 12/06/2021, but patient reported PRN use on 02/01/2022 | **Ineffective.** Reconcile and confirm discontinuation to avoid polypharmacy/confusion. |
| **Ipratropium 0.03% (Atrovent) nasal spray** | 2 sprays/nostril BID PRN (started 12/06/2021) | **Minimal/no relief** as used PRN; scheduled dosing may be more effective if rhinorrhea/postnasal drip persists. |
| **Loratadine (Claritin) 10 mg** | 10 mg PO daily PRN (started 12/06/2021) | **Minimal/no relief** for cough. |
| **Omeprazole (Prilosec) 20 mg DR** | 20 mg PO **nightly** (started 02/01/2022) | **Suboptimal timing and insufficient duration (~8 days).** Nighttime dosing misses meal-stimulated proton pump activation; GERD cough requires pre-meal dosing (often BID) for **8–12 weeks** plus lifestyle measures. |
| **Albuterol HFA (Ventolin) 90 mcg** & **Ipratropium-Albuterol (Combivent Respimat)** | Albuterol 2 puffs q6h PRN; Combivent 1 puff QID PRN | **Duplicate rescue beta-agonist therapy** without an inhaled controller corticosteroid (ICS). At age 93, MDI coordination without a valved holding chamber (spacer) is likely suboptimal. |
| **Irbesartan 300 mg QHS** | Antihypertensive (ARB) | **Not an ACE inhibitor** — ACE-inhibitor-induced cough is excluded. |

---

## 2. EVALUATION OF POTENTIAL ETIOLOGIES (DIFFERENTIAL DIAGNOSIS)

1. **Structural Airway Disease & Small Airways Disease / Cough-Variant Asthma (CVA) — HIGH PROBABILITY:**
   - The 02/07/2022 CT chest reveals **bilateral lower-lobe mosaic attenuation** (air trapping / small airways disease) and **mild lower-lobe cylindrical bronchiectasis**, which radiology explicitly notes may contribute to her chronic cough.
   - Supported clinically by her history of bronchitis with bronchospasm (2021), daughter-witnessed **wheezing with exertional dyspnea** (12/06/2021), and "deep-seated" cough component.
   - Normal peripheral eosinophils (1.3%) do not exclude CVA or steroid-responsive airway inflammation, especially given recent systemic prednisone use.
   - Mild bronchiectasis in an elderly female also warrants evaluation for **chronic bacterial colonization or nontuberculous mycobacterial (NTM) infection** (e.g., *Mycobacterium avium* complex).

2. **GERD / Laryngopharyngeal Reflux (LPR)-Related Cough — HIGH PROBABILITY:**
   - Previously identified as likely etiology by Pulmonology in 2019; consistent with dry paroxysmal cough causing throat irritation and erythema.
   - Current omeprazole 20 mg nightly has only been taken for ~8 days and is suboptimally timed (not pre-meal).
   - **Medication contributor to review:** Weekly **alendronate 70 mg** can cause esophageal irritation/reflux if not taken with a full glass of water while remaining upright for ≥30 minutes.

3. **Silent Aspiration / Oropharyngeal Dysphagia — HIGH GERIATRIC RISK:**
   - Although patient and family deny overt dysphagia, **silent aspiration** is common in nonagenarians and frequently presents solely as chronic worsening cough.
   - **Key risk factors present:** Advanced age (93 years), ADL/IADL dependence, **full upper and lower dentures**, kyphoscoliosis/lumbar scoliosis, polypharmacy (gabapentin, pramipexole, anticholinergics), and **bilateral lower-lobe bronchiectasis with dependent basilar atelectasis** on CT (a classic anatomic distribution of chronic microaspiration).

4. **Upper Airway Cough Syndrome (UACS / Postnasal Drip) — MODERATE/CONTRIBUTING PROBABILITY:**
   - Documented allergic rhinitis and postnasal drip, though intranasal fluticasone failed and PRN ipratropium/loratadine have not resolved the cough. May be a partial contributor requiring scheduled non-sedating therapy rather than first-generation antihistamines.

5. **Lower-Likelihood / Excluded Causes:**
   - **ACE-inhibitor cough:** Excluded (patient takes irbesartan, an ARB).
   - **Malignancy / Endobronchial obstruction:** No colon cancer recurrence, no endobronchial mass, and stable 5 mm RUL part-solid nodule on 02/07/2022 CT.
   - **Heart failure / Pulmonary edema:** Normal heart size, no pleural effusion, and no interstitial edema on 02/07/2022 CT.

---

## 3. COMPREHENSIVE TREATMENT & DIAGNOSTIC PLAN

### A. Symptomatic Cough Relief (Geriatric-Safe)
- **START Benzonatate (Tessalon Perles) 100 mg capsule:** Take 1 capsule PO three times daily as needed for severe cough paroxysms (`MedicationRequest/bfd6a556-22d4-425c-9ae3-0e86aeefe219`).
  - **CRITICAL SAFETY COUNSELING (reviewed with patient and daughter):** Capsules MUST be **swallowed whole**—NEVER chewed, crushed, cut, or dissolved in the mouth (risk of local oropharyngeal anesthesia, choking, laryngospasm, and aspiration). **Hold immediately if any swallowing difficulty occurs or if aspiration/dysphagia is identified on swallow study.**
- **Non-pharmacologic adjuncts:** Warm fluids/honey, cool-mist bedside humidifier, and hydration.
- **Beers Criteria Medications Explicitly AVOIDED:** Avoid **codeine/opioid antitussives** (fall, delirium, respiratory depression risk, and documented GI/constipation intolerance) and avoid **first-generation antihistamines** (e.g., diphenhydramine, chlorpheniramine—high anticholinergic/cognitive/fall risk).

### B. Optimize GERD / LPR Management
- **OPTIMIZE Omeprazole (Prilosec) 20 mg delayed-release capsule:** Change from nightly to **20 mg PO TWICE DAILY, 30–60 minutes BEFORE breakfast and BEFORE dinner**, for an **8–12 week empiric trial** (`MedicationRequest/6c6d3a37-7925-441e-9315-5ed5836a9d6c`).
  - **Timing with Levothyroxine:** Take levothyroxine 50 mcg upon waking with plain water; separate appropriately from omeprazole and calcium carbonate (keep calcium ≥4 hours after levothyroxine).
  - **Geriatric PPI Safety Monitoring:** Monitor serum **magnesium** (patient has known history of hypomagnesemia on magnesium oxide), vitamin B12, renal function, and bone health (already on calcium/vitamin D and alendronate). Plan to step down to lowest effective dose after 8–12 weeks if cough improves or discontinue if clearly ineffective.
- **Optional OTC Adjunct:** Recommend **sodium alginate suspension/tablets** (e.g., Gaviscon alginate raft) after meals and at bedtime as a non-systemic physical reflux barrier (safe in elderly).
- **Anti-Reflux Lifestyle Measures:** Elevate head of bed 6–8 inches (wedge pillow), avoid lying flat within 3 hours after eating, smaller frequent meals, and avoid reflux triggers (caffeine, acidic/spicy/fatty foods, peppermint, chocolate).
- **Alendronate Administration Review:** Reinforce taking alendronate 70 mg weekly with a full glass of plain water on an empty stomach and remaining strictly upright for at least 30 minutes.

### C. Empiric Inhaled Corticosteroid (ICS) / Bronchodilator Therapy
- **START Fluticasone propionate (Flovent HFA) 110 mcg/actuation inhaler:** Inhale **2 puffs (220 mcg) twice daily via a valved holding chamber (spacer)** for a **4–8 week diagnostic-therapeutic trial** targeting small airways disease (mosaic attenuation on CT) and possible cough-variant asthma (`MedicationRequest/7c9b7dd2-e562-4c0b-9e8a-e9e70866c25c`).
  - **Why ICS monotherapy (rather than ICS/LABA) first:** Given her **paroxysmal atrial fibrillation (without rate-control therapy)**, history of sick sinus syndrome, and PVCs, initiating ICS monotherapy avoids LABA-induced tachycardia/arrhythmia while directly treating airway inflammation.
  - **Oral hygiene counseling:** Rinse mouth thoroughly with water and spit after every dose (removing dentures to rinse) to prevent oral candidiasis, particularly given concurrent low-dose prednisone 5 mg daily.
- **Consolidate Rescue Bronchodilator Therapy:** Continue **Albuterol HFA 90 mcg, 2 puffs q6h PRN via valved holding chamber (spacer)** for wheezing/dyspnea, and **discontinue duplicate Combivent Respimat** to eliminate redundant beta-agonist exposure and reduce anticholinergic burden. Monitor heart rate/palpitations with albuterol use.
- **Spacer & Teach-Back:** Provide a valved holding chamber (spacer) and perform inhaler technique teach-back with the patient and her daughter.

### D. Upper Airway Cough Syndrome (UACS) Reconciliation
- **Confirm Discontinuation of Intranasal Fluticasone (Flonase):** Previously ineffective and discontinued on 12/06/2021; instruct family to remove from home regimen.
- **Scheduled Ipratropium 0.03% Nasal Spray:** If rhinorrhea/postnasal drip symptoms are active, trial **scheduled** 2 sprays each nostril BID (rather than PRN) alongside daily **isotonic saline nasal spray**. Continue **loratadine 10 mg daily** if allergic symptoms persist.

### E. Diagnostic Studies Ordered Today
1. **Modified Barium Swallow Study (Videofluoroscopic Swallowing Evaluation) with Speech-Language Pathology (`ServiceRequest/021ea453-001c-4553-b9bf-776c3468b8e3`):**
   - *Indication:* Evaluate for oropharyngeal dysphagia and silent aspiration given age 93, full dentures, frailty, and bilateral lower-lobe bronchiectasis/dependent atelectasis.
2. **Sputum Analysis — Gram Stain, Bacterial Culture, and Acid-Fast Bacilli (AFB) Smear & Culture ×3 (`ServiceRequest/2b79f6ed-5688-400d-87d8-81319c757c24`):**
   - *Indication:* Mild bilateral lower-lobe cylindrical bronchiectasis with worsening chronic cough; evaluate for chronic bacterial pathogens (e.g., *H. influenzae*, *P. aeruginosa*) and **nontuberculous mycobacteria (NTM/MAC)**. (Attempt deep expectorated morning specimens; if persistently nonproductive and cough does not improve, consider induced sputum via Pulmonology.)
3. **Pulmonary Function Tests (PFTs / Spirometry with Pre- and Post-Bronchodilator Response, CPT 94010) (`ServiceRequest/6c4f7b25-ca3b-4f09-bb9c-115e507a3d7f`):**
   - *Indication:* No prior PFTs on file; evaluate for airflow obstruction, small airways disease, and bronchodilator reversibility (cough-variant asthma), performed as tolerated by patient.
4. **Follow-Up Lab Monitoring (at 4-week visit):** Serum magnesium, BMP (sodium, renal function), and CBC if infectious features develop.

---

## 4. INCIDENTAL & SURVEILLANCE IMAGING FINDINGS

1. **Right Upper Lobe 5 mm Part-Solid Pulmonary Nodule (3 mm solid component):**
   - **Status:** Stable/unchanged from 06/09/2021 (previously showed slight growth from 03/03/2019); likely within the adenocarcinoma spectrum.
   - **Plan:** Per Fleischner Society guidelines and radiology recommendation (`DocumentReference/199262`), **ordered follow-up CT Chest without contrast (CPT 71250) in 12 months (`2023-02-09`)** (`ServiceRequest/840a9488-0729-46f0-b34e-1f1210d63bb8`). Continue annual surveillance thereafter as aligned with patient's goals of care.
2. **Scattered Bilateral Pulmonary Micronodules:** Stable; will be monitored concurrently on the February 2023 CT Chest.
3. **Right Renal Mass (1.3 cm enhancing lesion):** Stable since 2017; continue active surveillance in coordination with Oncology/Urology.
4. **History of Colon Cancer (s/p right hemicolectomy 2017):** No evidence of recurrence on 02/07/2022 CT CAP; continue Oncology follow-up every 6 months.
5. **Thyroid Nodule:** Noted on 02/01/2022 as due for repeat ultrasound—coordinate scheduling at follow-up to ensure care gap closure.
6. **Coronary & Thoracic Aortic Calcification:** Known cardiovascular disease; continue pravastatin and BP/AF management.

---

## 5. CLINICAL REASONING, FOLLOW-UP PLAN & ESCALATION CRITERIA

### Summary of Clinical Reasoning
In a 93-year-old woman with worsening chronic cough refractory to nasal steroids and an 8-day trial of suboptimally timed nightly omeprazole, the etiology is likely **multifactorial**, driven by (1) **small airways disease and mild lower-lobe bronchiectasis** newly demonstrated on the 02/07/2022 CT chest (correlating with exertional wheezing), (2) **inadequately treated GERD/LPR**, and (3) **high geriatric risk for silent aspiration**. Because single-agent sequential trials can prolong morbidity in frail older adults, a structured, geriatric-safe multi-pronged approach is initiated: optimizing pre-meal BID PPI therapy + lifestyle/alginate measures, starting an empiric ICS trial via spacer (avoiding LABA tachycardia risk in PAF and consolidating duplicate rescue inhalers), providing safe non-opioid symptomatic relief (benzonatate with strict swallow-whole precautions), and concurrently ruling out silent aspiration (MBSS/SLP), bronchiectasis-associated infection/NTM (sputum bacterial + AFB cultures), and reversible airflow obstruction (PFTs).

### Follow-Up Plan
- **2-Week Nursing / Telehealth Check-In (~February 23, 2022):** Assess cough trajectory, verify adherence and spacer technique with daughter, confirm tolerance of BID omeprazole, fluticasone HFA, and benzonatate, and check status of MBSS, sputum, and PFT scheduling.
- **4-Week In-Person Senior Care Clinic Follow-Up (~March 9, 2022):**
  - Reassess cough severity, paroxysms, and nighttime sleep quality.
  - Review MBSS/SLP swallowing evaluation, sputum Gram stain/bacterial/AFB results, and PFTs.
  - Obtain clinic weight and check serum magnesium/BMP.
  - Evaluate whether to continue/taper ICS (at 4–8 weeks) and PPI (at 8–12 weeks) based on objective clinical response.

### Criteria for Escalation & Specialist Referral
- **Pulmonology Referral:** Indicated if (a) cough fails to improve after 4–8 weeks of optimized empiric therapy, (b) sputum cultures identify *Pseudomonas*, chronic bacterial colonization, or **NTM/AFB** requiring specialized airway clearance or antimicrobial therapy, (c) PFTs demonstrate significant obstruction/reversibility requiring step-up controller therapy, or (d) future surveillance CT shows growth or enlargement of the solid component of the 5 mm RUL part-solid nodule.
- **Gastroenterology / ENT Referral:** Indicated if reflux/throat irritation symptoms persist despite 8–12 weeks of optimized BID PPI + lifestyle/alginate therapy (to evaluate for non-acid reflux, esophageal dysmotility, or laryngeal pathology).
- **Refractory Cough Hypersensitivity Consideration:** If aspiration, infection, GERD, UACS, and airway inflammation are addressed yet disabling cough persists, consider cautious titration of her existing **gabapentin** (currently 100 mg QHS for postherpetic neuralgia; Pain Clinic previously recommended up to 100 mg TID), closely monitoring for GI intolerance, sedation, dizziness, and fall risk.
- **Urgent / Emergency Red-Flag Precautions (reviewed with patient and daughter):** Seek immediate medical attention for **hemoptysis**, **fever or chills**, **worsening shortness of breath or hypoxia**, **stridor or choking/aspiration episodes**, **chest pain**, **syncope**, or **unintentional weight loss**.

---

### Summary of EHR Orders & Documentation Completed (`2022-02-09`)
- **Signed Clinical Note:** `DocumentReference/276ae2bc-e0d5-4ccb-835e-dc770912cfea` (status: `final`)
- **Medications Ordered:**
  - `MedicationRequest/bfd6a556-22d4-425c-9ae3-0e86aeefe219` — Benzonatate 100 mg PO TID PRN cough (swallow whole)
  - `MedicationRequest/6c6d3a37-7925-441e-9315-5ed5836a9d6c` — Omeprazole 20 mg DR PO BID (30–60 min before breakfast & dinner)
  - `MedicationRequest/7c9b7dd2-e562-4c0b-9e8a-e9e70866c25c` — Fluticasone propionate (Flovent HFA) 110 mcg, 2 puffs inhaled BID via spacer
- **Diagnostic & Surveillance Orders Placed:**
  - `ServiceRequest/021ea453-001c-4553-b9bf-776c3468b8e3` — Modified Barium Swallow Study (VFSS) with Speech-Language Pathology
  - `ServiceRequest/2b79f6ed-5688-400d-87d8-81319c757c24` — Sputum Gram Stain, Bacterial Culture, and AFB Smear & Culture ×3
  - `ServiceRequest/6c4f7b25-ca3b-4f09-bb9c-115e507a3d7f` — Pulmonary Function Tests (PFTs / Spirometry, CPT 94010)
  - `ServiceRequest/840a9488-0729-46f0-b34e-1f1210d63bb8` — CT Chest without contrast (CPT 71250), scheduled for `2023-02-09` (12-month Fleischner surveillance)

*Electronically signed by:*  
**Helen Wright, MD** (`Practitioner/dr-helen-wright`)  
Geriatric Medicine, Outpatient Senior Care Clinic  
2022-02-09T08:00:00+00:00