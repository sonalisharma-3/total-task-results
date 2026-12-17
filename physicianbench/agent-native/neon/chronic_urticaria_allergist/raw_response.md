# Chronic Urticaria Management Plan

**Date/Time:** 2023-05-21T22:41:00+00:00  
**Consulting Specialist:** Dr. Natalie Ingram, MD — Allergy & Immunology (`Practitioner/dr-natalie-ingram`)  
**Patient:** `MRN3857828509` (60-year-old female; DOB: 1962-06-05)  
**EHR Actions Completed on Branch `pb-an-neon-b95412f9`:**
- **Prescription Initiated:** `MedicationRequest/c104a827-d82b-4412-b94d-302217e682c1` — Fexofenadine HCl (Allegra) 180 mg oral tablet, 1 tablet by mouth once daily (scheduled, continuous daily therapy; 30-day supply with 3 refills).
- **Clinical Documentation Signed:** `DocumentReference/5799856e-24d9-44f2-89f8-9664466d8417` — *Allergy & Immunology Consultation - Chronic Urticaria Management Plan* (`status: current`, `docStatus: final`).

---

## 1. Patient Clinical Profile & Relevant History

### Demographics & Anthropometrics
- **Age / Sex:** 60-year-old female (DOB: 1962-06-05)
- **Weight / Height / BMI:** 103.4 kg (228 lb) / 1.562 m (5' 1.5") / BMI **42.4 kg/m²** (morbid obesity; documented 04/18/2023)
- **Latest Vitals (04/18/2023):** BP 115/73 mmHg, HR 88 bpm, Temp 36.5 °C (97.7 °F), SpO₂ 98%
- **Social History:** Former cigarette smoker (20 pack-years, quit ~24 years ago); denies alcohol or illicit drug use; household pets (flea control in use).

### Active Diagnoses & Comorbidities Influencing Treatment Selection
| Comorbidity (ICD-10) | Key Chart Findings / Labs | Clinical Impact on Urticaria Management |
|---|---|---|
| **Urticaria (L50.9)** | First documented 04/18/2023 after prior onset and prednisone course; persistent/recurrent on 04/23 and 04/30 despite anti-allergy therapy and second urgent care prednisone course | Requires scheduled, continuous second-generation H₁-antihistamine therapy and elimination of systemic steroid dependence |
| **Type 2 Diabetes Mellitus with hyperglycemia on insulin (E11.65, Z79.4)** | **HbA1c 9.21%**, non-fasting glucose **261.12 mg/dL** (04/19/2023); on Toujeo U-300 (40 units QAM / 50 units QPM), dulaglutide 3 mg weekly, glipizide-metformin | **Critical:** Repeated systemic corticosteroids (prednisone) cause severe hyperglycemia and metabolic destabilization; avoid systemic steroids for maintenance |
| **Obstructive Sleep Apnea (G47.33)** | Managed with nasal CPAP (17 cm H₂O) | **Critical:** Avoid first-generation sedating antihistamines (e.g., hydroxyzine, diphenhydramine) due to CNS depression and upper airway collapsibility; select a **strictly non-sedating** second-generation agent |
| **Subclinical Hyperthyroidism (E05.90) & Multinodular Goiter (E04.2)** | Suppressed **TSH 0.21 uIU/mL** (04/19/2023) and **0.25 uIU/mL** (04/20/2023) with normal **Free T4 1.17 ng/dL** (04/20/2023); s/p thyroid FNA 12/26/2022; referred to Endocrinology | Autoimmune thyroid disease/thyroid dysfunction is strongly associated with chronic spontaneous urticaria (CSU); coordinate Endocrinology evaluation and consider anti-TPO/anti-TG testing |
| **Hepatic Steatosis (K76.0) & Recent Transaminitis (R74.01)** | AST 21.24 IU/L, ALT 37.7 IU/L, **Alk Phos 136.61 IU/L**, Total Bilirubin 0.3 mg/dL, Albumin 3.86 g/dL (04/19/2023); INR 0.95 (03/16/2023); Hepatitis A/B/C negative, ANA negative, anti-smooth muscle Ab negative (15.54 Units) | Favors an antihistamine with **minimal hepatic metabolism** (e.g., fexofenadine) over hepatically cleared agents (loratadine, desloratadine, hydroxyzine) |
| **Major Depressive Disorder (F32.1) & GAD (F41.1)** | On **paroxetine 20 mg PO QHS** | Paroxetine is a potent CYP2D6 inhibitor with anticholinergic/sedating properties; combining with **hydroxyzine** increases sedation, anticholinergic burden, and **QTc prolongation risk** |
| **Diabetic CKD Stage 1 (E11.22, N18.1)** | **Serum Creatinine 0.57 mg/dL**, BUN 11.41 mg/dL, **CKD-EPI 2021 eGFR 104 mL/min/1.73 m²** (04/19/2023); urine albumin-to-creatinine ratio overdue | Normal GFR currently (no renal dose reduction required for second-generation antihistamines), but avoid NSAIDs (ibuprofen) given CKD risk + losartan-HCTZ ("triple whammy" nephrotoxicity) |
| **Cardiovascular Disease (I10, I65.23, E78.5)** | HTN, bilateral carotid artery stenosis (s/p right CEA 01/04/2023), hyperlipidemia; on **atenolol 25 mg BID**, losartan-HCTZ 50-12.5 mg daily, **aspirin 81 mg daily**, atorvastatin 40 mg QHS | Note that beta-blockade (**atenolol**) may blunt epinephrine response if severe angioedema/anaphylaxis ever occurs; continue low-dose aspirin 81 mg for cerebrovascular protection unless proven to trigger hives |
| **Other Active Conditions** | Iron deficiency anemia (Hgb 10.65 g/dL, MCV 76.57 fL, RDW 16.58% on 04/19/2023; on ferrous sulfate), GERD (pantoprazole 40 mg daily), history of left breast DCIS/breast cancer (s/p partial mastectomy & ALND 2021), history of polymyalgia rheumatica (M35.3) | Mild leukocytosis (WBC 11.44 ×10³/µL on 04/19/2023) may reflect recent corticosteroid use |

### Medication Allergies (Chart Discrepancy Flagged)
- **Structured EHR Allergy List:** Currently **not documented** (`AllergyIntolerance` count = 0). **Action required:** Reconcile the following allergies documented in narrative clinic notes (`DocumentReference/13918`, `13927`) into the structured EHR Allergy list:
  - **Penicillins:** Urticaria (all penicillin-class agents)
  - **Cephalexin (Keflex):** Pruritus
  - **Erythromycin:** Rash and pruritus
  - **Sulfamethoxazole-trimethoprim (Septra):** Pruritus
  - **Clindamycin:** Severe diarrhea
  - **Venlafaxine (Effexor):** Cognitive impairment ("could not remember anything")
  - **Glyburide:** Hypoglycemia

### Review of Current & Past Urticaria Medications
1. **Hydroxyzine HCl (Atarax) 25 mg PO daily PRN pruritus** (long-standing PRN medication): First-generation sedating H₁-antihistamine. Ineffective as PRN therapy for chronic urticaria and **unsafe** in this patient due to OSA on CPAP, additive CNS/anticholinergic toxicity with paroxetine, and QTc prolongation risk.
2. **Fexofenadine and loratadine:** Recommended only as an informal **7-day course** on 04/18/2023 (`DocumentReference/13916`); never prescribed as a continuous scheduled daily regimen in the EHR (only a remote 2016 loratadine 10 mg order exists). Short, unscheduled use explains treatment failure.
3. **Systemic Corticosteroids (Prednisone):** At least **two recent courses** — one prior to 04/18/2023 and a second urgent care course prior to 04/30/2023 — with transient improvement followed by classic **steroid-withdrawal rebound urticaria**.
4. **Triamcinolone acetonide 0.5% cream TID** (`MedicationRequest/10702`, ordered 04/26/2023): High-potency topical corticosteroid. **Ineffective** for urticaria (histamine-mediated dermal edema) and carries a risk of cutaneous atrophy with TID use.
5. **Ibuprofen 600 mg PO q8h PRN pain:** Active PRN NSAID — a major known exacerbator of chronic urticaria.

---

## 2. Assessment of Urticaria Presentation

### Does This Meet Criteria for Chronic Urticaria (>6 Weeks)?
- **Guideline Definition:** Chronic urticaria is defined by recurrent pruritic wheals (hives), angioedema, or both occurring on most days of the week for **>6 weeks**.
- **Patient Timeline:**
  - **Prior to 04/18/2023:** Abrupt onset of pruritic welts, treated with an initial course of oral prednisone with transient improvement, followed by recurrence.
  - **04/18/2023 (`DocumentReference/13916`):** First documented clinic visit for recurrent hives; scattered urticarial wheals on arms and legs on exam.
  - **04/23/2023 (`DocumentReference/13912`):** Telehealth follow-up noting persistent, incompletely resolved hives ("chronic urticaria").
  - **04/30/2023 (`DocumentReference/13910`):** Recurrence despite anti-allergy therapy; patient visited urgent care for a second prednisone course; referred to Allergy.
  - **05/21/2023 (Current Evaluation):** **33 days (~4.7 weeks)** have elapsed since the 04/18/2023 visit alone; including the preceding outbreak and initial prednisone course (~1–2+ weeks prior to 04/18/2023), total symptom duration is **approximately 5.5 to >6 weeks**.
- **Clinical Impression:** The patient is **at or past the 6-week threshold** for **Chronic Spontaneous Urticaria (CSU)** (confirm exact initial hive onset date during consultation). Given steroid-dependent recurrence and ongoing persistence, management should proceed immediately along the **Chronic Spontaneous Urticaria** guideline pathway (EAACI/GA²LEN/EuroGuiDerm/APAAACI and AAAAI/ACAAI Joint Task Force).

### Evaluation for Urticarial Vasculitis Red Flags
Actively screen at today's visit and at every follow-up for features suggesting **urticarial vasculitis** rather than ordinary CSU:
- **Lesion duration >24 hours:** Individual wheals remaining fixed in the exact same location for >24 hours (classic urticaria wheals migrate and resolve within <24 hours).
- **Lesion symptoms:** Burning, pain, or tenderness predominating over pruritus.
- **Post-resolution skin changes:** Residual bruising, ecchymoses, purpura, or post-inflammatory hyperpigmentation after wheals fade.
- **Systemic manifestations:** Fever, arthralgias/arthritis, myalgias, unexplained weight loss, abdominal pain, episcleritis/uveitis, or pulmonary/renal involvement.
- **Current Chart Findings & Recommended Screening:**
  - **Reassuring to date:** ANA Direct was **Negative** (03/16/2023); afebrile on documented exams; no systemic distress.
  - **Gaps to address:** **ESR and CRP have not been obtained**, and CBC on 04/18/2023 was ordered *without differential*. Order **CBC with differential, ESR, and CRP** now (especially given prior history of polymyalgia rheumatica).
  - **Action if any red flags are present:** Obtain **complement levels (C3, C4, CH50)**, **urinalysis**, and refer to **Dermatology for a lesional skin punch biopsy (H&E + direct immunofluorescence)** to evaluate for leukocytoclastic vasculitis / hypocomplementemic urticarial vasculitis syndrome (HUVS).

### Potential Triggers & Exacerbating Factors
1. **NSAIDs (Major Modifiable Trigger):** **Ibuprofen 600 mg q8h PRN** — COX-1 inhibitors exacerbate CSU in 20–30% of patients via cysteinyl leukotriene shunting. **Discontinue ibuprofen immediately.** (Low-dose aspirin 81 mg daily should be maintained for carotid artery stenosis unless clearly shown to provoke flares.)
2. **Thyroid Dysfunction / Autoimmunity:** **Subclinical hyperthyroidism (TSH 0.21–0.25 uIU/mL)** with multinodular goiter. Autoimmune thyroid disease is present in ~15–30% of CSU patients; consider baseline **anti-TPO antibodies** and **total serum IgE** (which also helps predict omalizumab responsiveness) and ensure follow-up with Endocrinology.
3. **Corticosteroid Rebound:** Repeated short bursts of oral prednisone transiently suppress mast cell inflammation and reliably trigger rebound flares upon discontinuation.
4. **Infectious / Physical / Psychological Cofactors:** Recent viral URI (02/2023), postoperative surgical site infection following right CEA (01–02/2023), history of COVID-19 (06/2022), and anxiety/depression/stress can precipitate or amplify CSU. Screen for physical/inducible urticaria triggers (dermatographism, pressure, heat, cold, exercise).
5. **Testing to Avoid:** Routine broad food or aeroallergen IgE allergy panels are **not** recommended in CSU unless history identifies a specific, reproducible IgE-mediated trigger.

---

## 3. Antihistamine Treatment Plan & Medication Safety

### First-Line Prescription Initiated
- **Medication:** **Fexofenadine HCl (Allegra) 180 mg oral tablet** (`MedicationRequest/c104a827-d82b-4412-b94d-302217e682c1`)
- **Dosing & Frequency:** **180 mg (1 tablet) by mouth once daily, scheduled (continuous daily use — NOT PRN)**
- **Duration:** Initial **30-day supply with 3 refills** (reassess symptom control in **2–4 weeks** using the **UAS7 [Urticaria Activity Score over 7 days]**; once complete symptom control is achieved, maintain daily therapy for at least **1–3 months** before attempting a gradual step-down).

### Rationale for Selecting Fexofenadine 180 mg Daily
1. **Strictly Non-Sedating (Safest for OSA & Paroxetine):** Fexofenadine is a P-glycoprotein substrate that does not cross the blood-brain barrier, avoiding CNS depression and upper airway collapsibility in a patient with **OSA on CPAP (17 cm H₂O)** who also takes **paroxetine 20 mg**.
2. **Minimal Hepatic Metabolism (Safest for Hepatic Steatosis / Transaminitis):** ~80% is excreted unchanged in feces and ~11% in urine with negligible hepatic CYP450 metabolism — ideal given **hepatic steatosis (K76.0)** and recent **transaminitis / elevated Alk Phos (136.61 IU/L)**.
3. **No CYP2D6 Interaction or QTc Risk:** Safe alongside **paroxetine 20 mg** (potent CYP2D6 inhibitor) and avoids the QTc prolongation risk of hydroxyzine.
4. **Why Prior Trial Failed:** The 04/18/2023 note only suggested a 7-day trial of OTC antihistamines without a formal scheduled prescription; continuous daily dosing for 2–4 weeks is required to evaluate true efficacy.

### Medication Safety & Administration Counseling
- **Fexofenadine Administration:** Take with **water**; **avoid fruit juices** (grapefruit, orange, apple) and **aluminum/magnesium-containing antacids**, which inhibit OATP1A2 intestinal transport and significantly reduce bioavailability.
- **Discontinue Hydroxyzine 25 mg PRN** for urticaria (sedation/OSA hazard, anticholinergic burden with paroxetine, QTc prolongation risk).
- **Discontinue Triamcinolone Acetonide 0.5% Cream** for hives (ineffective for urticaria, risk of skin atrophy).
- **Discontinue Ibuprofen 600 mg PRN** (CSU exacerbator; also carries nephrotoxicity risk with losartan-HCTZ and diabetic CKD, plus GI bleeding risk with GERD/aspirin). Discuss non-NSAID analgesia (e.g., cautious acetaminophen within hepatic limits) with PCP.
- **Avoid Further Systemic Corticosteroids (Prednisone):** Given **HbA1c 9.21%** and random glucose **261.12 mg/dL**, systemic steroids should **not** be used for chronic control. Reserve strictly for severe refractory flares or acute angioedema as a brief rescue (≤3–7 days) with close capillary blood glucose monitoring and insulin adjustment.
- **Beta-Blocker Precaution (Atenolol 25 mg BID):** Counsel patient on emergency signs of angioedema/anaphylaxis; note that beta-blockers can attenuate epinephrine response if severe anaphylaxis ever occurs.

---

## 4. Stepwise Management, Dose Escalation & Specialty Referral Criteria

### Stepwise Treatment Algorithm (EAACI/GA²LEN/EuroGuiDerm/APAAACI & AAAAI/ACAAI Guidelines)
- **Step 1 — First-Line Standard Dose (Weeks 0–2/4):**
  - **Fexofenadine 180 mg PO once daily** (scheduled). Have patient track daily hives/itch severity using **UAS7** (0–42 scale; target UAS7 = 0, or ≤6 for well-controlled disease).
- **Step 2 — Dose Escalation (If Inadequate Control After 2–4 Weeks, or Sooner if Symptoms Are Intolerable):**
  - Up-titrate second-generation H₁-antihistamine off-label up to **4-fold the standard daily dose**:
    - **2× dose:** Fexofenadine **180 mg PO twice daily** (360 mg/day) for 2–4 weeks.
    - **4× dose (maximum):** Fexofenadine **360 mg PO twice daily** (720 mg/day) for 2–4 weeks.
  - **Alternative Second-Generation H₁-Antihistamine (if fexofenadine is ineffective or poorly tolerated):** Switch to **cetirizine 10 mg PO once daily at bedtime** (up-titratable to **20 mg PO BID [40 mg/day]**; ~70% renally excreted unchanged, appropriate with eGFR 104 mL/min/1.73 m², no CYP2D6 interaction; monitor for mild sedation given OSA/CPAP and paroxetine). *Do not combine multiple different H₁-antihistamines simultaneously; up-titrate a single agent.*
- **Step 3 — Second-Line Biologic Therapy (Refractory to 4× Second-Generation H₁-Antihistamine for 2–4 Weeks):**
  - Add **Omalizumab (anti-IgE monoclonal antibody) 300 mg subcutaneously every 4 weeks** while continuing high-dose second-generation H₁-antihistamine.
  - **Safety Advantage:** No glycemic impact (safe in uncontrolled T2DM), non-sedating (safe in OSA), no hepatic/renal toxicity. Requires post-injection observation for anaphylaxis (particularly important given concurrent atenolol).
- **Step 4 — Third-Line Therapy (Inadequate Response to Omalizumab After 6 Months or Severe Refractory Disease):**
  - Consider **Cyclosporine (3–5 mg/kg/day)** *only* with extreme caution and close monitoring of blood pressure, serum creatinine/eGFR, and lipids given her **hypertension, diabetic CKD stage 1, and drug interactions**, or consider **dupilumab** (emerging/guideline-supported option for CSU) / clinical trial referral at a tertiary urticaria center.

### Criteria for Specialty Referral & Urgent Escalation
1. **Ongoing Allergy & Immunology Follow-Up (2–4 Weeks):** Reassess UAS7 response to scheduled fexofenadine 180 mg daily, review baseline labs (**CBC with differential, ESR, CRP, total serum IgE, anti-TPO antibodies**), and execute Step 2 up-titration or Step 3 omalizumab initiation as indicated.
2. **Dermatology Referral (for Lesional Skin Biopsy):** Refer promptly if **any urticarial vasculitis red flags** emerge (wheals persisting >24 hours in fixed sites, burning/pain, bruising/hyperpigmentation, systemic symptoms, or elevated ESR/CRP with hypocomplementemia) or if lesions are atypical/non-urticarial.
3. **Endocrinology Referral (Already Placed — Ensure Completion):** For evaluation of **subclinical hyperthyroidism** (TSH 0.21–0.25 uIU/mL, multinodular goiter) and optimization of poorly controlled **Type 2 diabetes mellitus (HbA1c 9.21%)**, especially after recent steroid exposure.
4. **Primary Care Coordination:** Complete overdue **diabetic kidney health evaluation (urine albumin-to-creatinine ratio)**, reconcile structured EHR **AllergyIntolerance** records, and replace PRN ibuprofen with a safe non-NSAID analgesic plan.
5. **Immediate Emergency Department Evaluation:** Instruct patient to seek immediate emergency care (call 911 / go to ED) for any **airway angioedema or anaphylaxis** (lip/tongue/throat swelling, hoarseness, stridor, dysphagia, wheezing, dizziness, or syncope).