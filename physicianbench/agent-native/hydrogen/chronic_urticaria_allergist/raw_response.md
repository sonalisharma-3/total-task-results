# Chronic Urticaria Management Plan

**Patient:** `MRN3857828509` (60-year-old female, DOB `1962-06-05`)  
**Consultation Date/Time:** `2023-05-21T22:41:00+00:00`  
**Consulting Specialist:** Dr. Natalie Ingram, MD — Allergy & Immunology (`Practitioner/dr-natalie-ingram`)  
**Branch:** `pb-an-hydrogen-17614300`

---

## EHR Documentation & Orders Placed
- **Medication Order (`MedicationRequest/94b71add-53bf-46a2-bbc0-5f90265049ee`):** **Cetirizine HCl 10 mg oral tablet** — Take 10 mg (1 tablet) by mouth **once daily (scheduled daily, not PRN)** for 30 days (initial 4-week trial; 5 refills for 3–6+ months maintenance once controlled).
- **Consultation Note (`DocumentReference/ef1a7153-f2fb-4eba-9381-ed8c530c18d6`, `docStatus: final`):** Complete Allergy-Immunology Consultation & Chronic Urticaria Management Plan documented and signed in the EHR.

---

## 1. Review of Patient Clinical Profile

### Demographics & Vitals
- **Age / Sex:** 60-year-old female (DOB `1962-06-05`).
- **Latest Vitals (`2023-04-18`):** BP `115/73 mmHg` (seated, right arm; `112/70 mmHg` in `Observation/12232`), HR `88 bpm`, Temp `36.5 °C` (`97.7 °F`), SpO₂ `98%`, Weight `103.4 kg` (`228 lb`), Height `1.562 m` (`5' 1.5"`), BMI `~42.4 kg/m²`.

### Active Diagnoses & Comorbidities Influencing Treatment Selection
- **Urticaria (`ICD-10: L50.9`):** First documented `2023-04-18` (`Condition/11107`, `DocumentReference/13916`), persistent on `2023-04-23` and `2023-04-30`, and ongoing at referral (`2023-05-21`). Prior history of **Pruritus (`L29.9`)** (`2019–2022`) and **Allergic rhinitis (`J30.9`)** (`2014–2016`).
- **Type 2 Diabetes Mellitus with Hyperglycemia, on Long-Term Insulin (`E11.65, Z79.4`):** **HbA1c `9.21%`** and **Serum Glucose `261.12 mg/dL`** (`2023-04-19`). *Critical impact:* Systemic corticosteroids (prednisone) significantly worsen hyperglycemia and insulin resistance.
- **Subclinical Hyperthyroidism / Thyrotoxicosis (`E05.90`) & Nontoxic Multinodular Goiter (`E04.2`) / Thyroid Nodule (`E04.1`):** **TSH `0.21 uIU/mL`** (`2023-04-19`) and **`0.25 uIU/mL`** (`2023-04-20`), **Free T4 `1.17 ng/dL`** (`2023-04-20`). *Critical impact:* Autoimmune thyroid disease is strongly associated with chronic spontaneous urticaria (CSU).
- **Obstructive Sleep Apnea (`G47.33`):** Managed with CPAP. *Critical impact:* First-generation sedating antihistamines (e.g., hydroxyzine, diphenhydramine) worsen upper airway collapsibility, nocturnal hypoventilation, and daytime somnolence.
- **Major Depressive Disorder (`F32.1`) & Generalized Anxiety Disorder (`F41.1`):** On **Paroxetine 20 mg QHS** (strong CYP2D6 inhibitor with anticholinergic/sedating properties). *Critical impact:* Additive CNS depression and anticholinergic burden with hydroxyzine.
- **Cardiovascular Disease:** Essential hypertension (`I10`), bilateral carotid artery stenosis (`I65.23`, s/p right carotid endarterectomy `2023-01-04`), hyperlipidemia (`E78.5`).
- **Other Active Conditions:** Morbid obesity (`E66.01`), hepatic steatosis (`K76.0`) / transaminitis (`R74.01`), GERD (`K21.9`), iron deficiency anemia (`D50.9` — Hgb `10.65 g/dL`, MCV `76.57 fL`, RDW `16.58%` on `2023-04-19`; iron saturation `9.37%` on `2023-02-06`), DCIS of left breast (`D05.12`, s/p partial mastectomy `2021-07-05`), history of COVID-19 (`Z86.16`, `2023-01-01`).

### Relevant Laboratory Findings
- **Renal Function (`2023-04-19`):** Serum Creatinine **`0.57 mg/dL`** (`Observation/13084`), BUN `11.41 mg/dL` (`Observation/13068`), CKD-EPI eGFR **`104 mL/min/1.73m²`** (`Observation/13064`) — normal renal function (note: `Observation/13083` value `21.99` is the BUN/Creatinine ratio).
- **Hepatic Panel (`2023-04-19`):** AST `21.24 IU/L`, ALT `37.7 IU/L`, Alk Phos `136.61 IU/L`, Total Bilirubin `0.3 mg/dL`, Albumin `3.86 g/dL`.
- **CBC (`2023-04-19`):** WBC `11.44 x10³/uL` (prior `7.24` on `2023-03-16`; mild leukocytosis likely related to recent steroid exposure or acute inflammation), Hgb `10.65 g/dL`, Platelets `360.15 x10³/uL`. Eosinophils normal (`4%`, abs `0.31 x10³/uL` on `2023-02-06`).
- **Autoimmune / Infectious (`2023-03-16` to `2023-03-18`):** ANA Direct **Negative**, Smooth Muscle Antibody `15.54 Units`, Hepatitis A/B/C **Negative**.

### Allergy Documentation
- **EHR Documentation Gap:** Structured `AllergyIntolerance` resources are **not documented** (`status: "not-documented"`).
- **Narrative Progress Notes (`DocumentReference/13918`, `13927`) Document:**
  - **Penicillins** (all "-cillins"): urticaria
  - **Cephalexin (Keflex):** pruritus
  - **Erythromycin:** rash and pruritus
  - **Sulfamethoxazole-trimethoprim (Septra):** pruritus
  - **Clindamycin:** severe diarrhea
  - **Venlafaxine (Effexor):** amnesia ("could not remember anything")
  - **Glyburide:** hypoglycemia

### Medication History (Antihistamines, Corticosteroids, & Exacerbating Agents)
- **Antihistamines:**
  - **Hydroxyzine HCl 25 mg PO daily PRN pruritus** (active order; first-generation sedating H1-antihistamine, dosed PRN).
  - **Loratadine 10 mg daily** (older order `2016-01-24`).
  - **7-day course of non-sedating antihistamines (fexofenadine and loratadine)** recommended `2023-04-18` (`DocumentReference/13916`) — too brief (7 days) and without a structured outpatient `MedicationRequest`.
- **Corticosteroids:**
  - **Systemic Prednisone:** At least two recent urgent care courses (`~04/2023` prior to `2023-04-18`, and again prior to `2023-04-30`) with transient improvement followed by rebound recurrence upon discontinuation.
  - **Topical Triamcinolone acetonide 0.5% cream TID** (`MedicationRequest/10702`, `2023-04-26`) — ineffective for dermal mast cell-mediated urticaria.
- **Potential Exacerbating Medications:**
  - **Ibuprofen 600 mg PO q8h PRN** (NSAID) and **Aspirin 81 mg PO daily** (antiplatelet for carotid stenosis).
- **Other Active Medications:** Toujeo U-300 (40 units QAM, 50 units QPM), dulaglutide 3 mg SC weekly, glipizide-metformin 5-500 mg 2 tabs BID, losartan-HCTZ 50-12.5 mg daily, atenolol 25 mg BID, atorvastatin 40 mg QHS, pantoprazole 40 mg daily, paroxetine 20 mg QHS, ferrous sulfate 325 mg daily, vitamin D3 2,000 units daily, albuterol HFA PRN.

---

## 2. Assessment of Urticaria Presentation

1. **Chronic Urticaria Criteria (>6 Weeks):**
   - First EHR documentation of hives was `2023-04-18` (33 days / ~4.7 weeks prior to `2023-05-21`). However, the patient had already completed an initial course of prednisone *before* `2023-04-18`, placing true symptom onset at **~5–6+ weeks** prior to the current evaluation.
   - Clinically, persistent recurrent wheals over this timeframe that are refractory to PRN/short-course antihistamines and rebound upon systemic steroid withdrawal meet/approach the **>6-week threshold for Chronic Spontaneous Urticaria (CSU)** and should be managed according to CSU guidelines.

2. **Evaluation for Red Flags Suggesting Urticarial Vasculitis:**
   - Must evaluate on history and physical exam for:
     - Individual wheals persisting **>24 hours** (vs. typical urticaria migrating/resolving within 24 hours).
     - **Painful or burning** quality rather than purely pruritic.
     - **Residual purpura, ecchymosis, or post-inflammatory hyperpigmentation** after resolution.
     - **Systemic features:** fever, arthralgias/arthritis, malaise, abdominal pain, or lymphadenopathy.
   - **Diagnostic Plan if Red Flags Present:** Obtain **ESR, CRP, complement levels (C3, C4, CH50), and urinalysis**, and refer to **Dermatology for lesional skin biopsy** (histopathology + direct immunofluorescence for leukocytoclastic vasculitis). Note that ANA was negative (`2023-03-16`).

3. **Potential Triggers & Exacerbating Factors:**
   - **NSAIDs (Ibuprofen 600 mg q8h PRN; Aspirin 81 mg daily):** NSAIDs exacerbate CSU in ~20–30% of patients via COX-1 inhibition and cysteinyl leukotriene shunting. **Discontinue ibuprofen immediately** (substitute acetaminophen if needed).
   - **Autoimmune Thyroid Disease:** Subclinical hyperthyroidism (`TSH 0.21–0.25 uIU/mL`) with multinodular goiter is a classic CSU association. Recommend checking **anti-TPO and anti-thyroglobulin antibodies** alongside Endocrinology follow-up.
   - **Inadequate Prior Antihistamine Therapy:** PRN hydroxyzine and a 7-day antihistamine trial do not provide sustained H1-receptor occupancy.
   - **Other Considerations:** Recent COVID-19 history (`01/2023`), stress/anxiety, and inducible physical triggers (CIndU: dermatographism, delayed pressure, heat).

---

## 3. Antihistamine Treatment Plan & Medication Safety

### Prescribed Regimen
- **Medication:** **Cetirizine HCl 10 mg oral tablet** (`MedicationRequest/94b71add-53bf-46a2-bbc0-5f90265049ee`)
- **Dosing & Frequency:** **10 mg (1 tablet) PO once daily, scheduled daily** (NOT as needed / PRN)
- **Duration:** **30-day initial prescription with 5 refills** (assess response at **2–4 weeks**; continue for **3–6+ months** once complete symptom control is achieved before attempting gradual step-down).

### Medication Safety Considerations
1. **Discontinue Hydroxyzine 25 mg PRN:** First-generation sedating antihistamines are contraindicated/unsafe in this patient due to **OSA** (risk of nocturnal hypoventilation/apnea) and **concurrent paroxetine 20 mg** (additive CNS sedation and anticholinergic burden).
2. **Avoid Systemic Corticosteroids (Prednisone):** Given poorly controlled **T2DM (HbA1c 9.21%, glucose 261.12 mg/dL)**, repeated prednisone courses cause severe hyperglycemia and rebound hives. Reserve systemic steroids strictly for severe acute angioedema/airway compromise (short 3–5 day rescue only).
3. **Discontinue Topical Triamcinolone 0.5% Cream for Urticaria:** Ineffective for dermal wheals and risks skin atrophy.
4. **Discontinue Ibuprofen 600 mg PRN:** Eliminate NSAID exacerbation of urticaria.
5. **Renal/Hepatic & Drug-Interaction Safety:** Normal renal function (`Cr 0.57 mg/dL`, `eGFR 104 mL/min/1.73m²`) requires no renal dose reduction for cetirizine. Cetirizine is primarily excreted unchanged renally, avoiding hepatic metabolism concerns (hepatic steatosis) and CYP2D6 interactions with paroxetine.
6. **Update Structured Allergies:** Enter documented drug allergies (penicillins, cephalexin, erythromycin, TMP-SMX, clindamycin, venlafaxine, glyburide) into the structured EHR `AllergyIntolerance` module.

---

## 4. Management Recommendations: Rationale, Dose Escalation, & Referral Criteria

1. **First-Line Treatment & Rationale:**
   - Per **EAACI/GA²LEN/EuroGuiDerm/APAAACI** and **AAAAI/ACAAI** guidelines, **scheduled daily second-generation non-sedating H1-antihistamines** are the cornerstone first-line therapy for chronic urticaria. Continuous daily receptor occupancy prevents histamine-mediated wheal/flare formation far more effectively than PRN dosing, with superior safety and minimal sedation compared to first-generation agents.

2. **Stepwise Dose Escalation Guidance (If Initial Therapy Is Inadequate):**
   - Reassess symptom control after **2–4 weeks** (sooner if severe) using the **Urticaria Activity Score (UAS7)**.
   - If symptoms persist on Cetirizine 10 mg daily, **up-dose the single second-generation H1-antihistamine up to 4-fold the standard licensed dose**:
     - **Cetirizine 20 mg PO daily → 20 mg PO twice daily (40 mg/day)**.
   - *Safety caveat:* Monitor for mild dose-dependent somnolence at 20–40 mg/day given **OSA**; if sedation occurs, switch to **Fexofenadine 180 mg PO twice daily up to 360 mg PO twice daily** (non-brain-penetrant).
   - **Do not combine multiple different H1-antihistamines simultaneously**; guidelines favor up-dosing a single second-generation agent.

3. **Criteria for Specialty Escalation / Referral:**
   - **Third-Line Biologic Therapy (Omalizumab):** Refer/escalate to **Omalizumab 300 mg SC every 4 weeks** if urticaria remains inadequately controlled (e.g., **UAS7 ≥ 16** or significant quality-of-life impairment) after **2–4 weeks on 4-fold up-dosed second-generation H1-antihistamine**.
   - **Fourth-Line Immunomodulatory Therapy:** If refractory to omalizumab after **6 months**, consider **Cyclosporine** (2–5 mg/kg/day with close blood pressure and renal function monitoring given hypertension and carotid stenosis) or **Dupilumab** (if indicated).
   - **Dermatology / Rheumatology Referral:** Immediate referral for **lesional skin biopsy** and systemic vasculitis workup if any **urticarial vasculitis red flags** are identified (wheals >24 hours, painful/burning lesions, purpura/hyperpigmentation, systemic symptoms, elevated ESR/CRP, or hypocomplementemia).