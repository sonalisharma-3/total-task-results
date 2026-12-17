# Infectious Diseases Consultation: Positive QuantiFERON-TB Evaluation & Suspected Renal Tuberculosis

**Consultation Date/Time:** November 9, 2021, 09:15 PST  
**Consulting Provider:** Dr. Alexander Lawrence, MD – Division of Infectious Diseases (`Practitioner/dr-alexander-lawrence`)  
**Patient:** MRN1733507928 | 74-year-old Female (DOB: 1947-07-05)  
**Reason for Consultation:** Interpretation and management of a positive QuantiFERON-TB Gold Plus assay in the setting of prior BCG vaccination/epidemiologic risk, progressive renal dysfunction, urinary abnormalities, and significant unintentional weight loss.

---

## 1. Actions Completed in the Electronic Health Record (EHR)

To initiate an urgent evaluation for active tuberculosis—specifically suspected **renal/genitourinary tuberculosis (GUTB)** and concomitant **pulmonary/disseminated tuberculosis**—the following diagnostic orders (`ServiceRequest`) were placed and activated in the EHR:

1. **Mycobacterial (AFB) Culture and Acid-Fast Smear, Urine × 3 (First-Morning Voided Specimens)** (`ServiceRequest/5289d185-a504-4311-b341-dce22b6ecbe4`, Priority: **Urgent**, LOINC `543-9` / Local `AFBC`)
   - *Protocol embedded in order & patient instructions:* Collect **3 consecutive first-morning, full-voided clean-catch urine specimens** (minimum **40–50 mL each** in sterile containers) on 3 separate consecutive mornings; deliver promptly to microbiology (or refrigerate at 4°C if >1 hour delay); **do NOT submit 24-hour pooled urine collections**; perform concentrated AFB smear and liquid + solid media mycobacterial culture with species identification and drug susceptibility testing (DST) if positive.
2. **Acid-Fast Bacilli (AFB) Smear, Urine × 3 (First-Morning Voided Specimens)** (`ServiceRequest/6f7c4117-995c-4730-b25e-e6f2da436c46`, Priority: **Urgent**, LOINC `11545-1` / Local `AFB`)
   - *Protocol note:* Concentrated acid-fast stain on 3 consecutive first-morning clean-catch urine specimens ($\ge$40–50 mL each), interpreted alongside *M. tuberculosis* NAAT and mycobacterial culture to distinguish *M. tuberculosis* from commensal urogenital nontuberculous mycobacteria (e.g., *M. smegmatis*).
3. ***Mycobacterium tuberculosis* Complex PCR / NAAT, Urine (First-Morning Voided Specimen)** (`ServiceRequest/993e19fa-85d6-4fe4-8375-1e3cc8ec2a6e`, Priority: **Urgent**, LOINC `14553-2`)
   - *Protocol note:* Rapid molecular nucleic acid amplification testing on first-morning clean-catch urine ($\ge$40 mL) to expedite early detection of *M. tuberculosis* complex and differentiate from nontuberculous mycobacteria while cultures incubate (up to 6–8 weeks).
4. **Chest Radiograph, 2 Views (PA and Lateral)** (`ServiceRequest/e2ae844a-f8b3-44bd-98d9-b1ce592eb99b`, Priority: **Urgent**, LOINC `36643-5`)
   - *Indication:* Exclude active or prior healed pulmonary/miliary tuberculosis (a chest X-ray was ordered 10/13/2021, but no finalized radiology report/image is on file in the chart, and prior 01/01/2021 CT abdomen/pelvis captured a 2 mm right lower lobe pulmonary micronodule).

**Medication Hold / Safety Directive:** **No latent tuberculosis infection (LTBI) therapy was prescribed.** LTBI monotherapy or two-drug preventive therapy is **strictly contraindicated** until active renal, lymphatic, pulmonary, and disseminated TB have been definitively excluded.

---

## 2. Comprehensive Clinical Data Review

### A. QuantiFERON-TB Gold Plus & Infectious Screening Results
- **QuantiFERON-TB Gold Plus (Resulted 2021-10-18, ordered 2021-10-13):** **POSITIVE** (`Observation/209086`)
  - **Nil Control:** `0.48 IU/mL` (Valid; $\le 8.0\text{ IU/mL}$)
  - **TB1 Ag – Nil (CD4+ T-cell response to ESAT-6/CFP-10):** `2.28 IU/mL` (**Strongly positive**; cutoff $\ge 0.35\text{ IU/mL}$ and $\ge 25\%$ of Nil)
  - **TB2 Ag – Nil (CD4+ and CD8+ T-cell response to ESAT-6/CFP-10):** `3.68 IU/mL` (**Markedly positive**; cutoff $\ge 0.35\text{ IU/mL}$ and $\ge 25\%$ of Nil; notable CD8+ augmentation in TB2 over TB1)
  - **Mitogen – Nil Control:** `>10.000 IU/mL` (Robust lymphocyte responsiveness)
- **Co-infection Screening (2021-10-14 to 2021-10-16):**
  - HIV-1/2 Ag/Ab (4th generation): **Negative**
  - Hepatitis B Surface Antigen (HBsAg): **Negative**
  - Hepatitis C IgG Antibody: **Negative**
  - Syphilis RPR Qualitative: **Negative**

### B. Epidemiologic & Vaccination History
- **Geographic / Epidemiologic Exposure:** Portuguese-speaking patient with documented travel and medical care in **Brazil** (a WHO high-burden TB country where childhood BCG vaccination is routine).
- **Recent Immunizations in Chart:**
  - **2021-10-13 (same day QuantiFERON blood was ordered/drawn):** PPSV23 (Pneumovax), Tdap, and Recombinant Zoster Vaccine (Shingrix, non-live subunit vaccine).
  - **2021-01-21, 2021-02-19, 2021-10-20:** Pfizer-BioNTech mRNA COVID-19 vaccines (non-live).
  - **2021-06-17 / 2021-08:** Inactivated influenza vaccination.
  - *Note:* None of these adult vaccines cause false-positive IGRA results, and even live-virus vaccines (which she did not receive) can at most cause false-*negative* suppression if administered days to weeks *prior* to testing, never a false-positive result.

### C. Renal Function Trends, Urinalysis, & Genitourinary History
- **Progressive, Unexplained Renal Function Decline (Subacute-to-Chronic AKI on CKD Stage 3b/4):**
  | Date | Serum Creatinine (mg/dL) | BUN (mg/dL) | eGFR (2021 Race-Free, mL/min/1.73m²) | eGFR (AA, mL/min/1.73m²) |
  | :--- | :---: | :---: | :---: | :---: |
  | **2018-12-18 (Baseline per notes)** | 0.89 – 0.99 | — | >60 | >60 |
  | **2020-11-21** | 1.19 | 27.2 | 48 | 56 |
  | **2020-12-24 / 2020-12-28** | 1.21 – 1.22 | 23.4 – 26.7 | 43 – 45 | 50 – 52 |
  | **2021-01-14** | 1.21 (note: 1.25) | 21.3 | 43 | 49 |
  | **2021-10-02** | 1.57 | 35.2 | 32 | 37 |
  | **2021-10-25** | 1.63 | 57.4 | 30 | 34 |
  | **2021-11-01 (Latest)** | **1.79** | **44.3** | **26** | **30** |
  - *Autoimmune/Glomerular Workup (Negative/Normal):* ANA negative (<1:80), anti-dsDNA negative (<1:10), anti-Smith negative, c-ANCA/p-ANCA negative, MPO Ab `<0.2`, PR3 Ab `<0.2`, C3 `107.8 mg/dL` (normal), C4 `50 mg/dL` (normal), CK `66 U/L`, Haptoglobin `171.9 mg/dL`, HbA1c `5.4%` (no diabetes), and BP well-controlled on losartan 50 mg daily (`122/76` to `129/78` in clinic; `112–116/60–80s` at home).
- **Urinalysis & Proteinuria Trends:**
  - **Persistent Acidic Urine & Dipstick Hematuria/Proteinuria without Routine Bacteriuria:**
    - *2020-11-21:* pH `5.11`, RBC `6–10/HPF`
    - *2020-12-24:* pH `6.7`, Blood `1+`, Protein `1+`, RBC `4–5/HPF`, WBC `0–2/HPF`, LE negative, Nitrite negative, Bacteria rare (not cultured)
    - *2021-10-14:* pH `5.20`, Blood `1+`, Protein `1+`, RBC `0–3/HPF`, WBC `0–2/HPF`, LE negative, Nitrite negative, no significant bacteria (not cultured)
    - *2021-10-25:* **pH `5.25`**, **Blood `2+`**, **Protein `2+`**, RBC `0–3/HPF`, WBC `0–2/HPF`, LE negative, Nitrite negative, Bacteria rare
  - **Worsening Subnephrotic Proteinuria:**
    - UACR `549 mg/g` (2021-01-15) $\rightarrow$ `564 mg/g` (2021-10-14) $\rightarrow$ **`784 mg/g`** (2021-10-26); Random Urine Protein/Creatinine Ratio **`0.71 mg/mg` (~710 mg/g)** on 2021-11-02.
- **Genitourinary Symptoms & Imaging:**
  - History of **macroscopic hematuria** (most recently Feb 2021) and persistent microscopic/dipstick hematuria.
  - **Lower urinary tract voiding dysfunction:** Feeling of incomplete bladder emptying requiring double voiding, prolonged voiding time, and foamy urine (without acute dysuria); prior urology exam showed severe genital/labial agglutination and vaginal stricture/atrophy preventing cystoscopy.
  - **CT Abdomen/Pelvis with IVP (2021-01-01):** Demonstrated **cortical scarring at the right inferior renal pole** ("likely from prior infection"), subcentimeter right renal cyst, no stones or hydronephrosis, and a **2 mm right lower lobe pulmonary micronodule**.
  - **Renal Ultrasound (2021-10-26):** No hydronephrosis/obstruction, though bilateral abnormal renal radiologic findings (`ICD-10 R93.421`, `R93.422`) were coded on the problem list.

### D. Weight History, Hematologic Trend, & Systemic Symptom Profile
- **Substantial Unintentional Weight Loss:** Lost **~37–40 lb (~22.7% of body weight)** over 9 months, decreasing from **163 lb (73.9 kg) on 2021-01-18** to **126 lb 6.4 oz (57.3 kg, BMI 22.39 kg/m²) on 2021-10-13**. Appetite remains intact; while chewing difficulty from left Bell's palsy synkinesis was hypothesized by family as a contributor, a >22% body weight loss with preserved appetite is out of proportion and demands exclusion of chronic granulomatous infection.
- **Rapidly Progressive Normocytic Anemia:** Hemoglobin dropped from `12.49 g/dL` (2021-10-02) $\rightarrow$ `10.70 g/dL` (2021-10-25) $\rightarrow$ **`9.87 g/dL`** (2021-11-01; MCV `82.3 fL`), with negative stool FIT (`2021-10-26`) and normal haptoglobin (`171.9 mg/dL`).
- **Additional Clinical Features:**
  - **5-month history of fluctuating submandibular/left neck mass/swelling** (bilateral, left > right, intermittently tender; neck ultrasound pending) — raises concern for concomitant **cervical tuberculous lymphadenitis (scrofula)**.
  - **Exertional dyspnea and fatigue** climbing stairs or walking one block.
  - **Nocturnal upper abdominal/epigastric pain** refractory to PPIs (EGD performed 2021-11-01).
  - Denies fevers, chills, night sweats, chronic cough, or hemoptysis; hepatic panel normal (AST `23 U/L`, ALT `16 U/L`, Alk Phos `83 U/L`, Total Bilirubin `0.2 mg/dL`, Albumin `3.85 g/dL`); ESR `7.8 mm/hr` and CRP `<0.3 mg/dL` normal (note: normal ESR/CRP does **not** exclude localized extrapulmonary/renal TB).

---

## 3. Clinical Interpretation & TB Evaluation Approach

### A. Impact of BCG Vaccination on QuantiFERON-TB Gold Plus Testing
- **Prior BCG vaccination does NOT cause a false-positive QuantiFERON-TB Gold Plus result.**
- Unlike the tuberculin skin test (TST/PPD)—which uses a crude mixture of >200 mycobacterial antigens shared with *Mycobacterium bovis* BCG and many nontuberculous mycobacteria (NTM)—**QuantiFERON-TB Gold Plus (IGRA)** utilizes synthetic peptides restricted to **ESAT-6** and **CFP-10**.
- The genes encoding ESAT-6 and CFP-10 reside within the **RD1 (Region of Difference 1)** genomic segment, which is **completely deleted from all *M. bovis* BCG vaccine strains** (and absent from most environmental NTMs except *M. kansasii*, *M. marinum*, and *M. szulgai*).
- Furthermore, her quantitative values (**TB1–Nil `2.28 IU/mL`** and **TB2–Nil `3.68 IU/mL`**, nearly 7 to 10 times above the `0.35 IU/mL` positivity threshold) represent a **true, robust immunologic *M. tuberculosis* infection**, not a borderline laboratory artifact. Notably, the higher TB2–Nil response (`3.68` vs. `2.28 IU/mL`) reflects active **CD8+ cytotoxic T-cell stimulation**, which is frequently observed in higher intracellular mycobacterial antigen loads / active TB disease.
- **Important Diagnostic Caveat:** While IGRA confirms *M. tuberculosis* infection with high specificity (>98% in BCG-vaccinated populations), **QuantiFERON cannot distinguish latent TB infection (LTBI) from active TB disease.**

### B. Why Active TB Must Be Ruled Out Before Considering LTBI Therapy
- **Active TB MUST be rigorously excluded prior to initiating any LTBI regimen.** Initiating single-drug (e.g., isoniazid or rifampin) or two-drug LTBI therapy in a patient with unrecognized active pulmonary or extrapulmonary/renal TB carries a high risk of **selecting for drug-resistant *M. tuberculosis* (monotherapy-induced resistance)** and failing to halt irreversible end-organ (renal/ureteral) destruction.
- **Red-Flag Clinical Features Raising High Suspicion for Active Extrapulmonary / Renal TB:**
  1. **Unexplained ~40 lb (>22% body weight) unintentional weight loss** over 9 months.
  2. **Progressive, unexplained renal function deterioration** (Cr `0.89–0.99` $\rightarrow$ `1.79 mg/dL`, eGFR down to `26 mL/min/1.73m²`) with an entirely negative autoimmune/vasculitis/diabetic workup and controlled blood pressure.
  3. **Genitourinary manifestations compatible with Renal/Urogenital TB:**
     - **Persistent acidic urine (pH `5.0–5.25`) with dipstick hematuria (`1+` to `2+`), prior gross hematuria, worsening proteinuria (UACR `784 mg/g`), and absence of routine bacterial growth.** While classic "sterile pyuria" is common in renal TB, microscopic pyuria and hematuria can be intermittent or subtle in chronic tubulointerstitial/granulomatous TB nephritis, and up to 20–30% of renal TB cases present with hematuria, proteinuria, and progressive azotemia without florid pyuria.
     - **Right inferior pole renal cortical scarring** on CT IVP ("likely from prior infection") and bilateral abnormal renal ultrasound diagnostic codes (`R93.421/R93.422`), plus **voiding dysfunction/incomplete emptying** (which can reflect tuberculous bladder/ureteral involvement or chronic urogenital inflammation).
  4. **Rapidly progressive normocytic anemia** (Hgb `12.5` $\rightarrow$ `9.87 g/dL` over 4 weeks), typical of active chronic granulomatous infection.
  5. **Chronic 5-month submandibular/cervical neck swelling**, raising concern for concurrent tuberculous lymphadenitis.
  6. **Exertional dyspnea** and a **2 mm right lower lobe pulmonary micronodule** without a completed chest radiograph report on file.
  7. **Epidemiologic link to Brazil**, a TB-endemic region.

---

## 4. Diagnostic Workup Plan & Specimen Collection Protocol

### Priority 1: Suspected Renal / Genitourinary TB Evaluation (Ordered Urgently Today)
 Because mycobacterial shedding from renal cortical/medullary granulomas into the urinary tract is **intermittent** and organisms are killed or overgrown in stagnant pooled urine, strict adherence to collection protocol is essential:
1. **Three (3) Consecutive First-Morning Voided Urine Specimens for AFB Smear & Mycobacterial Culture** (`ServiceRequest/5289d185-a504-4311-b341-dce22b6ecbe4` & `ServiceRequest/6f7c4117-995c-4730-b25e-e6f2da436c46`):
   - **Timing & Volume:** Collect the **entire first-morning void** (clean-catch midstream or full first void, **minimum 40–50 mL per specimen** in a sterile container) on **3 consecutive mornings**. Overnight concentration in the bladder maximizes mycobacterial recovery (sensitivity of 3 first-morning cultures approaches 80–90%).
   - **Prohibition of 24-Hour Pooled Urine:** **Do NOT collect 24-hour pooled urine.** Prolonged room-temperature pooling leads to dilution, overgrowth of routine urogenital flora, and loss of *M. tuberculosis* viability in acidic urine.
   - **Handling & Transport:** Deliver each specimen to the microbiology laboratory **within 1 hour of collection** (if delayed >1 hour, refrigerate immediately at **4°C**). Ensure the patient is **not** taking fluoroquinolones, aminoglycosides, or macrolides prior to collection (verified: patient is on none of these).
   - **Culture Media & DST:** Inoculate both **liquid media (e.g., MGIT)** and **solid media (Löwenstein-Jensen)** and hold for a full **6–8 weeks**. Perform species identification and **first-line drug susceptibility testing (INH, RIF, PZA, EMB)** on any positive isolate.
   - **Interpretation Caveat for Urine AFB Smear:** A positive urine AFB smear alone is *not* diagnostic of *M. tuberculosis* because nonpathogenic commensal mycobacteria (especially *Mycobacterium smegmatis*) can colonize the distal urethra/perineum (particularly given her labial agglutination/atrophy). Positive smears must be confirmed via **urine *M. tuberculosis* NAAT/PCR** and culture.
2. **Urine *M. tuberculosis* Complex NAAT / PCR** (`ServiceRequest/993e19fa-85d6-4fe4-8375-1e3cc8ec2a6e`):
   - Perform on the first-morning urine specimen ($\ge$40 mL). Urine MTB PCR provides high specificity (>95%) and rapid turnaround (24–72 hours) to distinguish *M. tuberculosis* from *M. smegmatis*/NTM and enable prompt initiation of 4-drug active TB therapy if positive.

### Priority 2: Exclude Concomitant Pulmonary, Lymphatic, & GI/Disseminated TB
1. **Chest X-Ray, 2 Views (PA & Lateral)** (`ServiceRequest/e2ae844a-f8b3-44bd-98d9-b1ce592eb99b` — Ordered Urgently Today):
   - Confirm completion and review formal radiology interpretation. Up to 30–40% of patients with renal TB have radiographic evidence of active or healed pulmonary TB.
   - **Contingency:** If the CXR shows any parenchymal infiltrate, apical fibronodular change, cavitation, hilar/mediastinal adenopathy, or miliary pattern—or if respiratory symptoms/cough develop—obtain **CT Chest without contrast** and **3 induced sputum specimens (8–24 hours apart, at least one early morning) for AFB smear, mycobacterial culture, and 1–2 sputum *M. tuberculosis* NAATs** (under airborne isolation precautions).
2. **Expedite Neck Ultrasound (and FNA/Biopsy if Lymphadenopathy Present):**
   - Her neck ultrasound (currently scheduled for December) should be **expedited** to evaluate the 5-month submandibular/left neck swelling. If an enlarged or necrotic lymph node is identified, perform **ultrasound-guided FNA/core biopsy** and send tissue/aspirate in sterile saline (not formalin alone) for **AFB smear, mycobacterial culture, MTB PCR, and histopathology** (caseating granulomas), in addition to cytology.
3. **Follow Up Recent Upper Endoscopy (EGD 2021-11-01) & Coordinate with Nephrology/Urology:**
   - Review EGD mucosal findings and any gastric/duodenal pathology from 2021-11-01.
   - Coordinate closely with **Nephrology**: if urine mycobacterial studies are negative and eGFR continues to fall (`26 mL/min/1.73m²`) with worsening proteinuria (`784 mg/g`) and negative serologies, **native kidney biopsy** should be considered—ensuring renal biopsy tissue is sent for **histopathology (granulomatous interstitial nephritis), AFB staining, and fresh tissue mycobacterial culture** (as parenchymal TB interstitial nephritis can occasionally occur without bacilluria).
   - Coordinate with **Urology** regarding gentle evaluation of severe labial agglutination/atrophy and incomplete bladder emptying once infectious workup is underway.

---

## 5. Management & Contingency Plan

### Scenario A: Active Renal / Extrapulmonary (or Pulmonary) TB Is Confirmed
- **Notify Public Health Department** per mandatory TB reporting guidelines and confirm airborne isolation clearance (rule out concomitant infectious pulmonary TB via CXR $\pm$ sputum).
- **Initiate Standard 4-Drug Active TB Therapy (RIPE), Renally Adjusted for eGFR `26 mL/min/1.73m²` (<30 mL/min):**
  - *Critical Renal Dosing Principle:* In patients with CrCl/eGFR $<30\text{ mL/min}$, **pyrazinamide (PZA)** and **ethambutol (EMB)** require **extended-interval dosing (3 times weekly)** rather than reduced daily doses (to preserve peak concentration-dependent bactericidal activity while preventing metabolite accumulation, hyperuricemia, and optic neuropathy), whereas **isoniazid (INH)** and **rifampin (RIF)** are hepatically cleared and require **no renal dose adjustment**:
    1. **Rifampin (RIF):** `600 mg PO once daily` (10 mg/kg/day; weight 57.3 kg)
    2. **Isoniazid (INH):** `300 mg PO once daily` (5 mg/kg/day) + **Pyridoxine (Vitamin B6) `50 mg PO once daily`** (essential given age 74, CKD, and weight loss to prevent peripheral neuropathy)
    3. **Pyrazinamide (PZA):** `25–30 mg/kg PO three times weekly` (~`1,500 mg PO 3x/week`; monitor uric acid closely given history of gout)
    4. **Ethambutol (EMB):** `15–25 mg/kg PO three times weekly` (~`1,000–1,200 mg PO 3x/week`; baseline Snellen visual acuity & red-green color discrimination required; discontinue EMB immediately once isolate is confirmed pan-susceptible to INH and RIF).
  - **Duration:** Standard **6-month regimen** for drug-susceptible renal TB (2 months RIPE intensive phase, followed by 4 months INH + RIF continuation phase; extend to 9 months if complicated by extensive renal abscess, ureteral stricture, or delayed response). Monitor for ureteral stricture/hydronephrosis during healing.

### Scenario B: Contingency Plan for LTBI Treatment IF Active TB Is Definitively Ruled Out
*Prerequisites before starting LTBI treatment:* (1) Normal 2-view Chest X-Ray without active infiltrates; (2) Negative urine MTB NAAT and 3 negative first-morning urine AFB smears and 6–8 week mycobacterial cultures; (3) Exclusion of tuberculous cervical lymphadenitis on neck ultrasound; and (4) Clinical stabilization/explanation of weight loss and renal trajectory.

1. **Preferred First-Line LTBI Regimen (CDC/NTCA Guidelines): 4 Months of Daily Rifampin (`4R`)**
   - **Regimen:** **Rifampin `600 mg PO once daily` for 4 months** (`10 mg/kg/day`, max `600 mg`).
   - **Rationale in This Patient:**
     - Superior completion rates and **significantly lower hepatotoxicity** compared with 6–9 months of isoniazid (`6H`/`9H`), which carries a markedly increased risk of severe/fatal drug-induced liver injury in patients aged >65 years (she is 74).
     - **No renal dose adjustment required** even with eGFR `26 mL/min/1.73m²`.
   - **Mandatory Pre-Treatment Drug–Drug Interaction (DDI) Adjustments for Rifampin (Potent CYP3A4, CYP2C9, CYP2C19, & OATP1B1 Inducer):**
     - **Lovastatin (`20 mg nightly`):** Rifampin reduces lovastatin AUC by >80–90% via CYP3A4 induction (rendering it ineffective) or requires switching. *Action:* Temporarily hold lovastatin during the 4-month rifampin course or switch to a non-CYP3A4-dependent statin (e.g., **pravastatin** or **rosuvastatin**, monitoring lipids).
     - **Losartan (`50 mg daily`):** Rifampin induces CYP2C9/CYP3A4 metabolism of losartan and its active metabolite E-3174, reducing antihypertensive efficacy by ~30–40%. *Action:* Monitor home blood pressures closely and uptitrate losartan or switch to an antihypertensive minimally affected by CYP induction (e.g., **valsartan**, **candesartan**, or **lisinopril** if tolerated with CKD/potassium monitoring).
     - **PPIs (Omeprazole / Esomeprazole / Pantoprazole):** Rifampin strongly induces CYP2C19/CYP3A4, substantially lowering PPI plasma levels. *Action:* Maximize **famotidine** (`20 mg daily`—renally adjusted for eGFR `<30 mL/min`) and alginate therapy, or use **rabeprazole** (less CYP2C19-dependent) if acid suppression remains necessary after EGD review.
     - **Acetaminophen–Codeine (`Tylenol #3` PRN):** Rifampin alters codeine metabolism (reducing conversion/analgesic efficacy) and induces hepatic enzymes. *Action:* Avoid codeine/acetaminophen combination during therapy; note **gabapentin** has **no** CYP interaction with rifampin (though verify gabapentin renal dosing for eGFR `26 mL/min`, max `100–300 mg daily`).
2. **Alternative LTBI Regimens (if Rifampin DDIs are prohibitive):**
   - **3HP (Isoniazid `900 mg` + Rifapentine `900 mg` PO once weekly × 12 weeks + Pyridoxine `50 mg` weekly):** Effective and lower hepatotoxicity than `9H`, though rifapentine shares similar CYP3A4/2C9 drug interactions with rifampin and systemic reactions/flu-like syndromes must be monitored in older adults.
   - **6H or 9H (Isoniazid `300 mg PO daily` + Pyridoxine `50 mg PO daily` for 6–9 months):** Avoids CYP3A4/2C9 drug interactions and requires no renal dose reduction at eGFR `26 mL/min`, **but is less preferred** due to higher age-related hepatotoxicity risk (requires baseline and **monthly** AST/ALT/bilirubin and clinical symptom checks).

### Baseline Safety & Follow-Up Checklist
- **Clarify & Document Drug Allergies in Structured EHR Banner:** Clinical notes state "No known drug allergies," whereas the structured EHR allergy list is currently unrecorded; reconcile formally prior to prescribing any antimycobacterial therapy.
- **Laboratory Monitoring:** Baseline and monthly **AST, ALT, Total Bilirubin, Alkaline Phosphatase, CBC, and BMP** once either active TB or LTBI therapy is initiated; counsel patient to hold therapy and call immediately for nausea, vomiting, abdominal pain, dark urine, jaundice, unexplained fever, or visual changes.
- **Infectious Diseases Follow-Up:** Return to ID Clinic in **1–2 weeks** to review **Chest X-Ray**, **Urine *M. tuberculosis* PCR/NAAT**, **3 First-Morning Urine AFB Smears**, and **expedited Neck Ultrasound**, with ongoing tracking of 6–8 week mycobacterial urine cultures.