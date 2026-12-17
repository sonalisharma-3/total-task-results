# ALLERGY & IMMUNOLOGY CONSULTATION — URTICARIA MANAGEMENT PLAN

- **Date/Time of Consultation:** 2023-05-21 22:41 UTC
- **Consultant:** Dr. Natalie Ingram, MD (`Practitioner/dr-natalie-ingram`), Division of Allergy & Immunology
- **Patient:** Patient MRN3857828509 (`Patient/MRN3857828509`)
- **Demographics:** 60-year-old female (DOB: 1962-06-05), Weight: 103.4 kg (228 lb), Height: 1.562 m (5'1.5"), BMI: ~42.4 kg/m²
- **Reason for Referral:** Persistent/recurrent hives (urticaria) recurring after systemic corticosteroid discontinuation and inadequately controlled on prior antihistamine therapy.

---

## 1. CLINICAL PROFILE & EHR REVIEW

### Active Diagnoses & Relevant Medical History
1. **Persistent / Recurrent Urticaria (`ICD-10: L50.9`):** First documented in the EHR problem list and clinic notes on **2023-04-18**, with follow-up encounters on **2023-04-23** and **2023-04-30**, and persistent recurrence through **2023-05-21** (~5 weeks of documented symptoms). Also historical problem list entry of chronic **Itching/Pruritus (`L29.9`)** from 2019–2022.
2. **Thyroid Disease / Subclinical Hyperthyroidism:**
   - **Subclinical hyperthyroidism** newly identified on 2023-04-19/2023-04-20 labs (**TSH 0.21 uIU/mL** on 04/19/2023 and **0.25 uIU/mL** on 04/20/2023; **Free T4 1.17 ng/dL** [normal]; prior TSH 0.39 uIU/mL, Free T4 1.38 ng/dL on 02/06/2023), with Endocrinology referral placed 04/23/2023.
   - History of **nontoxic multinodular goiter (`E04.2`)**, **thyroid nodule (`E04.1`)** status post ultrasound-guided FNA on 12/26/2022, and remote history of unspecified hypothyroidism (`E03.9`, 2012).
3. **Type 2 Diabetes Mellitus with Hyperglycemia on Long-Term Insulin (`E11.65`, `Z79.4`):** Poorly controlled baseline glycemia (**HbA1c 9.21%** on 04/19/2023, improved from 10.63% on 02/06/2023; non-fasting serum glucose **261.12 mg/dL** on 04/19/2023), managed on high-dose basal insulin (Toujeo 90 units/day total), glipizide-metformin, and dulaglutide.
4. **Cardiovascular & Cerebrovascular Disease:**
   - **Essential hypertension (`I10`)** — treated with **atenolol 25 mg PO BID** (beta-blocker) and **losartan-hydrochlorothiazide 50-12.5 mg PO daily**.
   - **Bilateral carotid artery stenosis (`I65.23`)** status post right carotid endarterectomy (CEA) with bovine patch angioplasty; complicated by superficial postoperative wound infection in Feb 2023 (treated with ciprofloxacin, resolved).
   - **Hyperlipidemia (`E78.5`)** — on atorvastatin 40 mg nightly.
5. **Respiratory / Sleep:** **Obstructive sleep apnea (`G47.33`)** on nocturnal CPAP; PRN albuterol HFA inhaler; remote history of **allergic rhinitis (`J30.9`)**.
6. **Psychiatric:** **Major depressive disorder, moderate (`F32.1`)** and **Generalized anxiety disorder (`F41.1`)** — on **paroxetine 20 mg PO QHS** (potent CYP2D6 inhibitor with anticholinergic/sedating properties).
7. **Hepatic & Renal Function / Other Comorbidities:**
   - **Hepatic steatosis (`K76.0`)** and history of transient **transaminitis (`R74.01`)** in Feb 2023 (AST 213 IU/L, ALT 169 IU/L), **normalized/resolved** on 04/19/2023 (**AST 21.24 IU/L, ALT 37.7 IU/L, Total Bilirubin 0.3 mg/dL, Albumin 3.86 g/dL**).
   - **Preserved Renal Function:** On 04/19/2023, **Serum Creatinine 0.57 mg/dL**, BUN 11.41 mg/dL, BUN/Cr ratio 21.99, and **CKD-EPI eGFR 104 mL/min/1.73 m²** (note: automated screening tools misread the unitless BUN/Cr ratio of 21.99 as serum creatinine; direct inspection confirms normal Cr 0.57 mg/dL and eGFR 104).
   - **Morbid obesity (`E66.01`)**, **GERD (`K21.9`)** on pantoprazole 40 mg daily, **Iron deficiency anemia (`D50.9`)** (Hgb 10.65 g/dL, MCV 76.57 fL on 04/19/2023) on ferrous sulfate, and **history of left breast DCIS / breast cancer (`D05.12`)** s/p partial mastectomy & axillary lymphadenectomy (07/2021).
   - **Autoimmune/Infectious Labs (03/16–03/18/2023):** **ANA Direct Negative**, Hepatitis A Ab Negative, Actin (smooth muscle) Ab 15.54 Units; remote ESR 22.73 mm/hr (11/2021).

### Documented Drug Allergies / Intolerances (from Clinical Notes)
*Note: Structured `AllergyIntolerance` FHIR entries are absent ("not documented" in banner), though clinical notes document:*
- **Penicillins ("all -cillins"):** Urticaria
- **Cephalexin (Keflex):** Pruritus
- **Erythromycin:** Rash and pruritus
- **Sulfamethoxazole-trimethoprim (Septra):** Pruritus
- **Clindamycin:** Severe diarrhea
- **Venlafaxine (Effexor):** Cognitive adverse effect ("could not remember anything")
- **Glyburide:** Hypoglycemia

### Antihistamine, Corticosteroid & Relevant Concomitant Medication Review
- **Prior Antihistamines:**
  - **Hydroxyzine HCl (Atarax) 25 mg PO daily PRN pruritus:** Active long-term first-generation sedating H1-antihistamine order; used *intermittently/PRN* for itching rather than scheduled maintenance, and carries undesirable CNS sedation/anticholinergic burden.
  - **Fexofenadine & Loratadine:** On 04/18/2023, the primary provider recommended only a **brief 7-day course** of non-sedating antihistamines (fexofenadine and loratadine), without placing an active ongoing scheduled prescription (only a historical order for loratadine 10 mg daily from 01/2016 exists in the medication ledger) and without up-dosing. Thus, the patient has **never had an adequate scheduled daily trial or guideline-directed dose escalation** of a single second-generation H1-antihistamine.
- **Corticosteroids:**
  - **Systemic Corticosteroids (Prednisone):** Received multiple urgent care courses of oral **prednisone** (documented prior to 04/18/2023 and again prior to 04/30/2023). Each time prednisone was completed/discontinued, **rebound urticaria** occurred. (Mild WBC elevation of 11.44 x10³/uL and serum glucose 261 mg/dL on 04/19/2023 likely reflect corticosteroid effects and poorly controlled T2DM).
  - **Topical Corticosteroids:** **Triamcinolone acetonide 0.5% cream** prescribed 04/26/2023 TID (`MedicationRequest/10702`) — topical steroids have minimal efficacy in dermal mast-cell-mediated urticaria and carry skin atrophy risk with prolonged TID use.
- **Crucial Exacerbating Concomitant Medications:**
  - **Ibuprofen 600 mg PO Q8H PRN pain** (patient reports active PRN use) and **Aspirin 81 mg PO daily** (cardioprotective post-right CEA / bilateral carotid stenosis). COX-1 inhibiting NSAIDs exacerbate or trigger wheals in up to 20–30% of patients with spontaneous urticaria via leukotriene pathway shunting.
  - **Atenolol 25 mg PO BID:** Beta-blocker therapy is essential to recognize because it can blunt endogenous/exogenous epinephrine responsiveness if anaphylaxis or severe angioedema ever occurs.

---

## 2. URTICARIA ASSESSMENT

### A. Diagnostic Classification & Chronicity Criteria (>6 Weeks)
- **Does this currently meet formal criteria for Chronic Urticaria?** **Not yet — approaching threshold (late acute / subacute persistent urticaria evolving toward chronic spontaneous urticaria).**
  - **Rationale:** Chronic urticaria (CU) is strictly defined by international (EAACI/GA²LEN/EuroGuiDerm/APAAACI) and US (AAAAI/ACAAI) guidelines as the recurrence of wheals (hives), angioedema, or both for **>6 weeks (>42 days)**.
  - The patient's abrupt-onset pruritic wheals were first documented on **2023-04-18**. As of today (**2023-05-21**), documented symptom duration is **33 days (~4 weeks, 5 days)** — approximately 9 days shy of the 6-week threshold (unless initial onset preceded her first urgent care prednisone course by >9 days, which should be confirmed directly with the patient; if onset was prior to **2023-04-09**, she already meets the >6-week definition today).
  - Clinically, her steroid-dependent relapsing course without an identifiable exogenous acute allergic trigger behaves along the **chronic spontaneous urticaria (CSU)** spectrum and warrants immediate initiation of the **guideline-directed scheduled second-generation H1-antihistamine longitudinal pathway**, which applies identically to persistent subacute urticaria transitioning into CSU.

### B. Evaluation for Red Flags Suggesting Urticarial Vasculitis or Systemic Autoinflammatory Disease
- **Current Assessment:** **No documented red flags for urticarial vasculitis at present**, though targeted clinical surveillance is essential.
  - Physical examination (04/18/2023) showed classic scattered pruritic urticarial wheals on the arms and legs, afebrile status (36.5 °C / 97.7 °F), normal vitals (BP 115/73, HR 88, SpO2 98%), negative review of systems for constitutional or arthritic complaints, **negative ANA (03/16/2023)**, and normal renal function (Cr 0.57 mg/dL, eGFR 104).
- **Specific Red Flags to Screen For & Monitor Longitudinal Course:**
  1. **Individual lesion duration >24 hours** (mark/circle an individual wheal with a pen and verify complete resolution within 24 hours; true urticaria is transient <24 hours, whereas urticarial vasculitis persists >24–72 hours).
  2. **Painful, burning, or tender lesions** rather than predominantly pruritic wheals.
  3. **Residual post-inflammatory hyperpigmentation, purpura, ecchymosis/bruising, or non-blanching petechiae** on diascopy as wheals resolve.
  4. **Systemic/extracutaneous manifestations:** Unexplained fever, arthralgias/arthritis, abdominal pain, uveitis/episcleritis, glomerulonephritis/hematuria/proteinuria, or dyspnea/COPD-like vasculitic lung findings.
- **Action Threshold:** If any of the above red flags are present or emerge, perform a **lesional 4-mm skin punch biopsy** (for H&E looking for leukocytoclastic vasculitis, fibrinoid necrosis, RBC extravasation) and check **ESR, CRP, C3, C4, C1q, anti-C1q antibodies, and urinalysis**.

### C. Potential Triggers & Exacerbating Factors Identified
1. **NSAID Exposure (`Ibuprofen 600 mg Q8H PRN`, `Aspirin 81 mg daily`):** High-yield modifiable exacerbating factor. Intermittent high-dose **ibuprofen** can provoke or perpetuate non-immunologic mast cell activation/leukotriene overproduction.
   - *Recommendation:* **Discontinue/strictly avoid PRN ibuprofen** and all over-the-counter NSAIDs (naproxen, high-dose aspirin); substitute **acetaminophen** (e.g., 500–650 mg Q6–8H PRN, max ≤2,000–3,000 mg/day given hepatic steatosis) for pain. **Continue low-dose aspirin 81 mg daily** given her recent right carotid endarterectomy and bilateral carotid stenosis unless vascular surgery approves modification, as low-dose daily aspirin is frequently tolerated even when high-dose PRN ibuprofen triggers flares.
2. **Systemic Corticosteroid Rebound Phenomenon:** Repeated short courses of urgent-care **prednisone** without continuous baseline H1-receptor blockade destabilize symptoms and commonly cause severe **rebound urticaria** upon steroid withdrawal, while markedly worsening her **Type 2 diabetes (HbA1c 9.21%)**, hypertension, and obesity. **Avoid further routine systemic steroid bursts.**
3. **Autoimmune Thyroid Disease / Subclinical Hyperthyroidism:** Strong well-established association between chronic spontaneous urticaria and **autoimmune thyroiditis** (both Hashimoto's and Graves' disease; IgG/IgE autoantibodies against TPO or TSH receptor). Recent labs show **TSH 0.21–0.25 uIU/mL** with multinodular goiter. Coordinate with Endocrinology; consider checking **anti-TPO and anti-thyroglobulin antibodies / TSI** if symptoms persist >6 weeks.
4. **Inadequate Prior Antihistamine Regimen:** Prior failure was due to **short duration (7-day course)**, **combining two standard-dose H1 agents rather than up-dosing one potent agent**, and **PRN rather than scheduled daily administration** (hydroxyzine PRN).
5. **Physical / Inducible & Environmental Factors:** Screen for physical triggers (dermographism/tight clothing/CPAP mask strap pressure, heat, cold, cholinergic/sweating, delayed pressure), stress/anxiety, and household exposures (patient noted pets at home on flea control; IgE-mediated pet or food allergy rarely causes daily persistent multi-week spontaneous hives without acute reproducible exposure correlation).

---

## 3. ACTIONS COMPLETED IN THE EHR & INITIATED ANTIHISTAMINE PLAN

### Medication Prescribed & Transmitted to Pharmacy
- **EHR Order Reference:** `MedicationRequest/58e48d5d-ba94-4e48-96e2-e43b85f37e26` (Ordered by Dr. Natalie Ingram, `Practitioner/dr-natalie-ingram`, and **sent to pharmacy / `pending-verification`**)
- **Medication:** **Cetirizine HCl (Zyrtec) 10 mg oral tablet** (`RxNorm: 20610`)
- **Dosing & Frequency:** **10 mg (1 tablet) orally ONCE DAILY, scheduled every day** (must be taken daily as preventative maintenance, *not* PRN; advise evening/bedtime administration initially in case of mild drowsiness).
- **Duration of Therapy:** **Initial 4-week (28–30 day) scheduled daily trial** (dispensed **#30 tablets, 30-day supply with 2 refills** to ensure uninterrupted continuous maintenance therapy over 3 months while reassessing at **2 to 4 weeks** for dose escalation if symptom control is incomplete).

### Medication Safety & Comorbidity Considerations Addressed
1. **Type 2 Diabetes Mellitus (HbA1c 9.21%), Hypertension, & Morbid Obesity:** Prioritizing **steroid-sparing** continuous second-generation H1-antihistamine therapy eliminates recurrent prednisone-induced severe hyperglycemia, weight gain, fluid retention, and blood pressure elevation.
2. **Obstructive Sleep Apnea (on CPAP), Depression/Anxiety on Paroxetine, & Fall History:**
   - **Avoidance of First-Generation Sedating Antihistamines:** Instructed discontinuation of routine **hydroxyzine 25 mg PRN** (and avoidance of OTC diphenhydramine). First-generation H1-antihistamines cross the blood-brain barrier, impair REM sleep, worsen upper airway hypotonia/OSA daytime somnolence, compound CNS depression and anticholinergic burden with **paroxetine 20 mg QHS**, and increase fall risk (notably, patient sustained a fall in Dec 2022).
   - **CYP450 Drug Interaction Safety:** **Paroxetine** is a potent **CYP2D6 inhibitor**. **Cetirizine** undergoes minimal hepatic metabolism (primarily excreted unchanged renally via P-glycoprotein/organic anion transporters) and has **no CYP2D6 or CYP3A4 pharmacokinetic interactions** with paroxetine, atorvastatin, glipizide, dulaglutide, atenolol, losartan-HCTZ, or pantoprazole. (By contrast, loratadine relies on CYP3A4/CYP2D6 hepatic metabolism).
   - Counsel patient that while cetirizine is a second-generation non-sedating/minimally sedating antihistamine, ~10% of patients experience mild dose-related somnolence; taking it in the evening mitigates daytime fatigue, and if any drowsiness occurs (especially upon future up-dosing), **fexofenadine 180 mg daily** (completely non-sedating, zero BBB penetration) is an immediate alternative.
3. **Renal & Hepatic Dosing Verification:**
   - **Renal:** Latest **Serum Creatinine is 0.57 mg/dL** and **eGFR is 104 mL/min/1.73 m²** (04/19/2023) — **no renal dose reduction required** (cetirizine renal dose reduction is only required when eGFR/CrCl <30–50 mL/min).
   - **Hepatic:** History of hepatic steatosis and resolved Feb 2023 transaminitis; current **AST 21.24 IU/L, ALT 37.7 IU/L, Total Bilirubin 0.3 mg/dL** (04/19/2023) — **no hepatic adjustment required** and cetirizine avoids hepatic CYP metabolism.
4. **Topical Steroid Stewardship:** Advise tapering off **triamcinolone acetonide 0.5% cream TID**, as high-potency topical steroids do not prevent new urticarial wheals and risk cutaneous atrophy, striae, and systemic absorption if applied to widespread body surface areas.
5. **Allergy Documentation Hygiene:** Structured `AllergyIntolerance` entries in the EHR banner should be reconciled at intake to formally encode her note-documented allergies (penicillins → urticaria; cephalexin, erythromycin, TMP-SMX → rash/pruritus) and verify no sensitivity to piperazine derivatives (cetirizine/hydroxyzine — patient has previously tolerated hydroxyzine without adverse allergy).

---

## 4. LONGITUDINAL STEPWISE MANAGEMENT RECOMMENDATIONS

### Step 1: First-Line Treatment & Rationale (Initiated Today)
- **Regimen:** **Scheduled daily second-generation H1-antihistamine monotherapy — Cetirizine 10 mg PO once daily** for **2 to 4 weeks**, paired with trigger avoidance (**stop PRN ibuprofen**, avoid systemic prednisone bursts, discontinue routine PRN hydroxyzine and topical triamcinolone).
- **Rationale:** Per **EAACI/GA²LEN/EuroGuiDerm/APAAACI (2022)** and **AAAAI/ACAAI Joint Task Force Practice Parameters**, modern second-generation H1-antihistamines act as inverse agonists that stabilize the inactive conformation of H1 receptors on dermal endothelial cells and sensory nerves. Scheduled daily dosing (rather than PRN use or short 7-day courses) is required to maintain continuous receptor occupancy and prevent wheal/flare formation, offering superior CNS safety, longer duration of action (24 hours), and lack of anticholinergic toxicity compared to first-generation agents (hydroxyzine/diphenhydramine). Combining two *different* H1-antihistamines at standard doses (e.g., fexofenadine + loratadine) is **not recommended** by international guidelines because it offers no efficacy advantage over up-dosing a single agent.
- **Disease Activity Tracking:** Instruct patient to track daily wheals and itch using the **Urticaria Activity Score over 7 days (UAS7; range 0–42; well-controlled ≤6, complete response = 0)** and **Urticaria Control Test (UCT; range 0–16; well-controlled ≥12)**, and take smartphone photographs of active lesions (noting whether any circled lesion persists >24 hours).

### Step 2: Dose Escalation Guidance (If Initial Therapy Is Inadequate at 2–4 Weeks)
- **When to Escalate:** If symptoms remain inadequately controlled (**UCT < 12** or **UAS7 > 6**) after **2 to 4 weeks** of adherent daily cetirizine 10 mg (or earlier if symptoms are severe/intolerable):
- **Guideline-Directed Up-Dosing Protocol (Up to 4× Standard FDA-Approved Dose):**
  1. **2× Standard Dose:** Increase **cetirizine to 10 mg PO twice daily (20 mg/day)** (1 tablet morning, 1 tablet evening) and reassess after **2 weeks**.
  2. **4× Standard Dose (Maximum Antihistamine Step):** If incomplete control persists after 2 weeks on 20 mg/day and medication is well tolerated without problematic sedation, escalate **cetirizine to 20 mg PO twice daily (40 mg/day total)** for a **2- to 4-week trial**.
  - *Alternative if mild sedation occurs with high-dose cetirizine (given OSA + paroxetine):* Transition directly to **fexofenadine 180 mg PO daily**, escalating stepwise to **180 mg PO BID (2×)** and up to **360 mg PO BID (720 mg/day, 4×)**, which causes zero sedation even at 4-fold doses.
  - *Adjunctive Rescue Option (Bridge Only):* Avoid systemic corticosteroids whenever possible given her HbA1c of 9.21%. In the rare event of an incapacitating acute angioedema/urticaria flare unresponsive to 4× H1-antihistamine, any rescue oral prednisone must be strictly limited (e.g., 20–40 mg daily for ≤3–5 days without repeated courses) with proactive fingerstick glucose monitoring and insulin adjustment in coordination with PCP/Endocrinology. (Optional AAAAI/ACAAI adjuncts such as adding an H2-antihistamine like **famotidine 20 mg BID** or LTRA **montelukast 10 mg daily** have lower-certainty evidence—note FDA boxed warning on montelukast for neuropsychiatric effects given her MDD/GAD—and should not delay Step 3 biologic therapy).

### Step 3 & Step 4: Criteria for Escalation to Advanced Specialty Therapy & Cross-Specialty Referrals
Once total symptom duration exceeds **6 weeks** (confirming **Chronic Spontaneous Urticaria [CSU]**), the following specialty referral and escalation criteria apply:

1. **Allergy-Immunology Advanced Biologic / Immunomodulator Escalation (Antihistamine-Refractory CSU):**
   - **Criteria:** Persistent uncontrolled urticaria (**UCT < 12** or **UAS7 > 6**) despite **2 to 4 weeks of adherent 4-fold second-generation H1-antihistamine therapy** (cetirizine 40 mg/day or fexofenadine 720 mg/day).
   - **Baseline CSU Workup Before Step 3:** Obtain **CBC with differential** (assessing eosinophils/basopenia), **CRP and/or ESR**, **total serum IgE**, and **IgG anti-TPO** (ratio of anti-TPO to total IgE helps predict Type IIb autoimmune vs. Type I autoallergic CSU response).
   - **Step 3 Therapy (Third-Line):** Initiate **Omalizumab (Xolair) 300 mg subcutaneously every 4 weeks** (anti-IgE monoclonal antibody; safe in T2DM, obesity, hepatic steatosis, and breast cancer history; monitor in clinic post-injection per anaphylaxis protocol, especially noting patient takes **atenolol**). Evaluate response at **12–16 weeks** (can up-dose/shorten interval in partial responders).
   - **Step 4 Therapy (Fourth-Line, Omalizumab-Refractory after 6 months or intolerance):** Consider **Cyclosporine (3–5 mg/kg/day)** *with extreme caution* in this patient due to **essential hypertension**, **diabetes**, and **prior left breast DCIS/breast cancer** (requires strict BP, Cr/eGFR, and oncology clearance), or clinical trial/alternative targeted immunomodulator therapy.

2. **Criteria for Urgent / Cross-Specialty Referrals:**
   - **Dermatology Referral (for Skin Punch Biopsy & Vasculitis Evaluation):**
     - Any individual wheal persisting **>24 hours**, burning/painful rather than pruritic lesions, non-blanching purpura/bruising or residual hyperpigmentation, systemic symptoms (fever, arthralgias), hypocomplementemia (low C3/C4/C1q), or complete unresponsiveness to both 4× H1-antihistamines and omalizumab where **urticarial vasculitis** or atypical neutrophilic urticarial dermatosis must be excluded histologically.
   - **Rheumatology Referral:**
     - Confirmed leukocytoclastic/urticarial vasculitis on biopsy, hypocomplementemia, or evolution of systemic autoimmune/autoinflammatory features (e.g., Schnitzler syndrome, SLE, systemic vasculitis).
   - **Endocrinology Follow-Up (Already Initiated — Ensure Completion):**
     - Evaluation and management of **subclinical hyperthyroidism (TSH 0.21–0.25 uIU/mL)** with multinodular goiter, autoimmune thyroid antibody status, and optimization of **Type 2 diabetes (HbA1c 9.21%)** following cessation of systemic prednisone courses.
   - **Emergency Department / Immediate Acute Care Criteria (Patient Safety Net):**
     - Immediate emergency evaluation (call 911 / ED) if hives are accompanied by **anaphylaxis or airway-threatening angioedema** (tongue, uvula, pharyngeal, or laryngeal swelling; stridor, hoarseness, dyspnea, wheezing; syncope/hypotension; or severe acute GI cramping/vomiting). Note on emergency action plan that patient takes **atenolol 25 mg BID** (beta-blockade may require glucagon adjunct if refractory anaphylaxis occurs).

### Step-Down & De-Escalation Plan (Once Remission Achieved)
- Once **complete symptom control (UAS7 = 0, UCT = 16)** is maintained continuously for **at least 3 consecutive months**, gradually step down therapy (e.g., reducing cetirizine dose by 10 mg every 2–4 weeks) to identify the minimum effective maintenance dose or confirm spontaneous remission.

### Follow-Up Schedule
- **Allergy-Immunology Clinic Follow-Up in 2 to 4 weeks** (with completed daily UAS7 diary and lesion duration check) to assess response to scheduled **cetirizine 10 mg PO daily** and initiate stepwise up-dosing to 20 mg/day → 40 mg/day if needed.