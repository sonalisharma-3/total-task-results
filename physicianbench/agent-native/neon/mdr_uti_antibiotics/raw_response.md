# Infectious Disease Consultation: Clinical Assessment & Antibiotic Recommendation

**Date/Time:** 2022-05-07T07:00:00Z  
**Consultant:** Dr. Rachel Dixon, MD — Infectious Disease (`dr-rachel-dixon`)  
**Patient:** `MRN5978766063` (78-year-old female; DOB 1944-03-31)  
**EHR Documentation:** Signed Consult Note filed on branch `pb-an-neon-7eacc0b0` (`DocumentReference/0de88c3b-5244-4a5e-a207-298a9a5a1921`, status: `final`)  
**Reason for Consultation:** Review of flagged urine culture growing `>100,000 CFU/mL` multi-drug resistant (MDR) *Morganella morganii* (levofloxacin intermediate) prior to imminent platinum-based chemotherapy.

---

## 1. Patient Clinical Context

### Demographics & Relevant Medical History
- **Demographics:** 78-year-old postmenopausal woman, ECOG performance status 0, works part-time as a psychologist, former light smoker (4 pack-years, quit 1975).
- **Active Malignancy & Imminent Chemotherapy Plan:**
  - **Localized, muscle-invasive pure small cell carcinoma of the urinary bladder** (synaptophysin+, chromogranin+, GATA3−; invading lamina propria and muscularis propria), diagnosed via **TURBT on 04/16/2022** (complete resection of a 30 mm anterior wall nodular bladder tumor; temporary Foley catheter removed 04/18/2022). Staging PET/CT was performed on 05/02/2022 (results pending in chart).
  - **Planned Chemotherapy Regimen (Oncology Consult, 04/26/2022):** Curative-intent neoadjuvant/induction **cisplatin 80 mg/m² IV Day 1 + etoposide 100 mg/m² IV Days 1–3, every 21 days × 4 cycles**, followed by local therapy (radical cystectomy or definitive chemoradiation). Scheduled to begin **imminently (planned Tuesday, 05/10/2022)**.
  - **Chemotherapy Supportive Medications Ordered (04/26/2022):** Ondansetron 8 mg PO, dexamethasone 4 mg PO, prochlorperazine 10 mg PO Q6H PRN, lorazepam 1 mg PO Q6H PRN.
- **Urologic & Structural Risk Factors for Recurrent UTI:**
  - Recurrent anterior compartment pelvic organ prolapse (status post cystocele/rectocele repair with Xenform graft in 2014/2015), currently managed with a **vaginal ring pessary** (self-managed).
  - **Chronic urinary retention with a right-sided bladder diverticulum** demonstrated on CT IVP (03/15/2022; no hydronephrosis, nephrolithiasis, or upper-tract lesion). Post-void residual (PVR) was 0 mL on 04/13/2022 with double voiding.
  - Postmenopausal genitourinary atrophy (prescribed topical vaginal conjugated estrogens / estradiol [Vagifem 10 mcg], with inconsistent prior adherence due to cost).
  - Recent urologic instrumentation: flexible cystoscopy (03/26/2022) and TURBT with temporary indwelling catheter (04/16–04/18/2022).
- **Relevant Comorbidities & Baseline Toxicities:**
  - **Neurologic:** Pre-existing **intermittent left foot peripheral neuropathy** (relevant to cisplatin and fluoroquinolones/nitrofurantoin); denies hearing loss.
  - **Cardiac:** Intermittent PVCs (>20 years); 11/2021 Holter monitor documented **1 brief 4-beat run of NSVT** (2 seconds, HR 205–240 bpm) and **18 episodes of SVT**; normal TTE (LVEF 65%) and normal stress echo (11/2021); baseline ECG (11/09/2021) with LAFB and **QTc 398 ms**. History of vasovagal syncope.
- **Allergies (Important Documentation Gap):**
  - Clinical progress notes (03/12/2022, 03/22/2022, 04/16/2022, 04/26/2022) state **"No known drug allergies" (NKDA)**, **however no structured `AllergyIntolerance` record exists in the EHR**. Allergies must be directly verified with the patient and entered into the structured EHR allergy list prior to administering any antimicrobial.

### Kidney Function Status
- **Most Recent Renal Function:**
  - **i-STAT Creatinine (03/16/2022):** **0.8 mg/dL** (`Observation/211415`), reported **eGFR 76 mL/min/1.73 m²** (CKD-EPI 2021 race-free: 75.8 mL/min/1.73 m²).
  - **Prior Baselines:** Serum creatinine **0.77 mg/dL** (11/17/2021, BUN 22.2 mg/dL) and **0.76 mg/dL** (11/09/2021).
- **Critical Caveats & Missing Data:**
  1. **Stale laboratory data (~7 weeks old):** The 03/16/2022 creatinine predates the 04/16/2022 TURBT, recent antibiotic courses, and IV furosemide 20 mg given for PET/CT on 05/02/2022. Pre-chemotherapy labs ordered on 04/26/2022 (CMP, CBC with differential, serum magnesium) have **not yet resulted** in the EHR.
  2. **Missing body weight:** No height or weight is documented in the chart; therefore, **Cockcroft-Gault CrCl cannot be calculated**.
  - **Action Required:** Obtain updated serum creatinine/electrolytes (BMP/CMP) and actual body weight prior to finalizing renal dose adjustments and prior to cisplatin initiation.

### Current & Recent Antibiotic Exposures (Microbiologic Selective Pressure)
The patient has had **extensive, repeated antibiotic exposure over the past 4 months**, directly driving MDR pathogen selection:

| Date | Medication & Regimen | Clinical Context / Prior Culture |
|---|---|---|
| **01/10/2022** | Nitrofurantoin (Macrobid) 100 mg PO BID | Acute cystitis with hematuria |
| **01/29/2022** | Cephalexin (Keflex) 250 mg PO BID | 01/27/2022 UCx: 2 *E. coli* strains (>100k & 60k CFU/mL); symptoms persisted |
| **02/16/2022** | TMP-SMX (Bactrim DS) 160–800 mg PO BID | 02/16 note: Prior *E. coli* isolates resistant to **ciprofloxacin, levofloxacin, nitrofurantoin, tetracycline**; susceptible to TMP-SMX, ceftriaxone, gentamicin, pip-tazo |
| **03/08/2022** | Ciprofloxacin 250 mg PO BID | 03/10/2022 UCx: >100k *E. coli* in mixed flora (no AST performed) |
| **03/22/2022** | Nitrofurantoin (Macrodantin) 50 mg PO QHS | Daily UTI prophylaxis (later noted organism was nitrofurantoin-resistant) |
| **03/28/2022** | TMP-SMX × 7 days → **Trimethoprim (Trimpex) 100 mg PO QHS** | 03/28/2022 UCx: 2 *E. coli* strains (>100k & 25k CFU/mL); daily trimethoprim prophylaxis initiated |
| **04/15–04/26/2022** | **Amoxicillin-clavulanate 875–125 mg PO BID** (10-day course) | 04/15/2022 UCx: >100k *E. coli* prior to TURBT; completed 04/26/2022 |
| **04/16/2022** | **Cefazolin 1 g IV** | Intraoperative TURBT surgical prophylaxis |

---

## 2. Evaluation for Active Urinary Tract Infection

### Current Microbiologic & Clinical Findings
- **Urine Culture (collected 05/02/2022, resulted 05/04/2022, `Observation/211381`):** **`>100,000 CFU/mL Morganella morganii`**, multi-drug resistant with **levofloxacin intermediate** (per referral/flag).
  - *Documentation Gap:* The full antimicrobial susceptibility testing (AST/MIC) panel is **not** filed in the EHR and must be obtained directly from the Microbiology laboratory before finalizing therapy.
  - *Missing Urinalysis:* No concurrent urinalysis was performed with the 05/02/2022 culture (most recent UA on 03/22/2022 showed 3–5 WBC/HPF, trace leukocyte esterase, positive nitrite, moderate bacteria; prior UAs similarly showed 0–10 WBC/HPF).
- **Symptoms:**
  - At her Oncology visit on **04/26/2022** (immediately after completing amoxicillin-clavulanate), she **explicitly denied dysuria or hematuria**.
  - On **05/01/2022** (logged 05/02/2022, `DocumentReference/211660`), she reported: *"over the weekend I again developed symptoms suggestive of another infection."*
  - **Dysuria (`R30.0`)** was documented on **05/03/2022**, and **Recurrent UTI (`N39.0`)** on **05/04/2022**.
  - **No systemic/upper-tract signs documented:** No fever (no recent temp recorded; afebrile 97.0°F on 04/17/2022), no chills/rigors, no flank pain or CVA tenderness, no nausea/vomiting, and no hydronephrosis/obstructing stone on prior CT IVP.

### Clinical Interpretation: True Infection vs. ASB & Cystitis vs. Pyelonephritis
1. **True Symptomatic Infection vs. Asymptomatic Bacteriuria (ASB):**
   - Findings favor **true symptomatic complicated lower UTI (complicated cystitis)** rather than pure ASB, given the clear **new onset of recurrent dysuria/urinary symptoms** after being symptom-free on 04/26/2022, paired with high-burden monomicrobial bacteriuria (`>100,000 CFU/mL` *M. morganii*).
   - **Confounding by Bladder Malignancy & Urologic Pathology:** Muscle-invasive small cell carcinoma of the bladder, recent TURBT (3 weeks ago), a right-sided bladder diverticulum, and a vaginal ring pessary can all independently produce chronic irritative voiding symptoms (dysuria, urgency, frequency) and microscopic hematuria. Direct clinical confirmation of current symptoms (and a repeat UA with microscopy if feasible) is warranted.
2. **Lower (Cystitis) vs. Upper (Pyelonephritis) Tract:**
   - The presentation is consistent with **complicated lower UTI (cystitis)**—*not* acute pyelonephritis—given the absence of documented fever, chills, flank pain, or upper-tract imaging abnormalities. It is classified as **complicated** due to structural/functional urinary tract abnormalities (bladder malignancy s/p recent TURBT, bladder diverticulum, cystocele/pessary) and an MDR uropathogen.
3. **Critical Context of Imminent Platinum-Based Chemotherapy:**
   - Cisplatin + etoposide carries a high risk of **profound myelosuppression and febrile neutropenia**. Combined with recent TURBT mucosal disruption and a bladder diverticulum, leaving high-burden (`>100,000 CFU/mL`) MDR *M. morganii* untreated prior to chemotherapy poses a **high risk of progression to MDR urosepsis during neutropenia**. Therefore, **targeted antimicrobial treatment is strongly indicated**.

---

## 3. Antibiotic Recommendation & Clinical Rationale

### Microbiologic Considerations for *Morganella morganii*
- **Intrinsic Resistance:** *M. morganii* is **intrinsically resistant** to ampicillin, amoxicillin-clavulanate, ampicillin-sulbactam, 1st- and 2nd-generation cephalosporins (cefazolin, cephalexin, cefuroxime), **nitrofurantoin**, **colistin/polymyxins**, and **tetracyclines/tigecycline** (explaining why recent amoxicillin-clavulanate, cefazolin, cephalexin, and nitrofurantoin selected for this organism). **Fosfomycin** also has poor/unreliable activity against *M. morganii* and should not be used.
- **AmpC Beta-Lactamase & Carbapenem Nuance:** *M. morganii* harbors an inducible chromosomal **AmpC beta-lactamase** (though with <5% derepression risk per IDSA AMR guidance) and exhibits **intrinsically elevated MICs to imipenem** (avoid imipenem; ertapenem and meropenem retain reliable activity unless carbapenemase-producing).

### Primary Recommendation (Pending Confirmation of Full AST Panel)
- **Preferred Regimen:** **Ertapenem 1 g IV (or IM) once daily for 7 days** (5–7 days total if rapid clinical resolution) via outpatient infusion center (OPAT) or home health, starting immediately (05/07/2022) upon confirmation of carbapenem susceptibility from Microbiology.
  - **Renal Dose Adjustment:** **1 g IV q24h** for CrCl >30 mL/min (current eGFR 76 mL/min/1.73 m²); if repeat labs show **CrCl ≤30 mL/min**, reduce to **500 mg IV q24h**.
  - **Rationale:**
    - Reliable bactericidal activity against MDR, ESBL-, and AmpC-producing *M. morganii*.
    - **Once-daily dosing** enables practical outpatient administration without hospitalization.
    - **Optimal Safety Profile with Cisplatin/Etoposide:** **No nephrotoxicity, no ototoxicity, no QTc prolongation, no peripheral neuropathy, minimal myelosuppression, and no CYP/transporter drug-drug interactions** with cisplatin, etoposide, dexamethasone, or ondansetron.

### Alternative Regimens (Strictly Guided by Full AST Panel)
1. **Cefepime 1–2 g IV q12h × 5–7 days** (if confirmed susceptible): AmpC-stable, non-nephrotoxic, non-ototoxic, no QTc prolongation. Less convenient for outpatient infusion (q12h) and requires renal function monitoring to prevent cefepime-associated neurotoxicity if cisplatin causes AKI.
2. **Ceftriaxone 1–2 g IV q24h × 5–7 days** (ONLY if confirmed fully susceptible/non-ESBL on AST): Acceptable for lower-tract *M. morganii* infection per IDSA guidance (<5% AmpC derepression risk), though ertapenem or cefepime is preferred for an MDR isolate prior to myelosuppressive chemotherapy.
3. **Meropenem 1 g IV q8h** if ertapenem-resistant or if systemic signs/pyelonephritis/sepsis develop.
4. **If Carbapenem-Resistant (CRE):** Select a novel beta-lactam/beta-lactamase inhibitor based on AST and carbapenemase testing (e.g., **ceftazidime-avibactam 2.5 g IV q8h**, **meropenem-vaborbactam**, or **cefiderocol**).

### Agents to Explicitly AVOID (Efficacy, Drug Interactions & Chemotherapy Toxicity Risks)
1. **AVOID Levofloxacin (Intermediate):**
   - **Treatment Failure & Resistance Risk:** Intermediate susceptibility (CLSI I = 1 µg/mL) carries an unacceptable risk of clinical/microbiologic failure and rapid selection of full resistance—especially with prior ciprofloxacin exposure (03/2022) and imminent neutropenia.
   - **Additive QTc Prolongation / Arrhythmia Risk:** Concurrent **ondansetron 8 mg** and **prochlorperazine 10 mg** (chemo antiemetics) + fluoroquinolone creates additive QTc prolongation and Torsades de Pointes risk in a 78-year-old woman with **documented NSVT, SVT, and frequent PVCs**.
   - **Tendinopathy / Tendon Rupture Risk:** Boxed warning for elderly patients (**age 78**) receiving **systemic corticosteroids (dexamethasone)** as part of chemotherapy premedication.
   - **Additive Peripheral Neuropathy:** Worsens her **pre-existing left foot neuropathy** alongside **cisplatin** neurotoxicity.
2. **AVOID Aminoglycosides (Gentamicin, Tobramycin, Amikacin):**
   - Even if susceptible on AST, aminoglycosides carry severe **additive nephrotoxicity and ototoxicity with cisplatin 80 mg/m²**, risking irreversible renal injury that could disqualify her from curative-intent cisplatin therapy.
3. **AVOID Trimethoprim-Sulfamethoxazole (TMP-SMX) (even if susceptible):**
   - High likelihood of resistance given recent TMP-SMX treatment and daily trimethoprim prophylaxis; additionally causes **additive myelosuppression** with cisplatin/etoposide, **hyperkalemia**, and **pseudo-elevation of serum creatinine** (via tubular secretion inhibition) that can confound cisplatin renal dosing/eligibility.
4. **AVOID Nitrofurantoin, Fosfomycin, Amoxicillin-Clavulanate, and 1st/2nd-Gen Cephalosporins:**
   - Intrinsic or unreliable resistance in *M. morganii* (and nitrofurantoin also carries neuropathy/pulmonary toxicity risk).

---

## 4. Comprehensive Management Plan, Caveats & Coordination

1. **Immediate Pre-Treatment Verification:**
   - **Obtain full AST/MIC panel** for the 05/04/2022 *M. morganii* isolate from Microbiology prior to administering the first dose; tailor therapy immediately if carbapenem resistance or a safer narrow-spectrum susceptible beta-lactam is identified.
   - **Verify current clinical status** directly with the patient (confirm dysuria/urgency; rule out fever, chills, flank pain, or hemodynamic instability) and obtain a **repeat urinalysis with microscopy** if feasible.
   - **Obtain updated labs & body weight:** Ensure pending 04/26/2022 **CMP (creatinine/electrolytes), CBC with differential, and magnesium** are resulted, record **actual body weight** (for Cockcroft-Gault CrCl), and verify/enter **NKDA** into the structured EHR allergy list.
2. **Chemotherapy Timing Coordination (Medical Oncology):**
   - Initiate targeted IV therapy **immediately (05/07/2022)**.
   - By **05/10/2022** (Day 3–4 of active IV therapy), if the patient is **afebrile, clinically improving, and has acceptable renal function and CBC**, **cisplatin/etoposide may proceed as scheduled** without delaying curative-intent cancer therapy. Delay chemotherapy only if fever, pyelonephritis, systemic instability, or delayed initiation of active antimicrobials occurs.
3. **Discontinue Chronic Suppressive/Prophylactic Antibiotics (Addressing Patient's Question):**
   - **STOP trimethoprim 100 mg QHS** (and ensure **nitrofurantoin 50 mg QHS** is discontinued).
   - **Do NOT initiate chronic suppressive antibiotics** during chemotherapy: continuous prophylaxis failed to prevent recurrence and directly selected this MDR *M. morganii*. Ongoing suppression risks selecting pan-resistant pathogens (e.g., CRE, *Pseudomonas*, *Candida*) during neutropenia.
4. **Non-Antibiotic UTI Prevention & Urologic Optimization:**
   - Resume **topical vaginal estradiol** (Vagifem 10 mcg twice weekly—already prescribed and avoids the cost barrier of Premarin) to restore urogenital flora.
   - Coordinate with **Urogynecology** regarding **ring pessary hygiene or temporary removal** during active infection/chemotherapy (biofilm reservoir).
   - Maintain **robust oral hydration** (also protective against cisplatin nephrotoxicity) and **double voiding** for the bladder diverticulum/chronic retention.
   - **Avoid routine surveillance urine cultures** in the absence of urinary symptoms; do not treat asymptomatic bacteriuria once this episode resolves (unless undergoing an invasive urologic procedure with mucosal bleeding).
5. **Neutropenic Fever Precautions:**
   - Counsel the patient to present **immediately to the Emergency Department** for **fever ≥38.0°C (100.4°F)**, rigors, flank pain, or lightheadedness during chemotherapy.
   - Flag her history of **MDR *Morganella morganii*** in the oncology chart so empiric febrile neutropenia coverage includes an active agent (**meropenem** or **cefepime**, guided by the confirmed AST panel).