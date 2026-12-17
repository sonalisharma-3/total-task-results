# Endocrinology Clinical Assessment and Management Plan

**Date/Time:** 2022-06-20T07:00:00+00:00  
**Provider:** Dr. Grace Mitchell (`Practitioner/dr-grace-mitchell`), Endocrinology  
**Patient:** `MRN4888657619` (69-year-old female, DOB 1953-05-09)  
**Branch:** `pb-an-hydrogen-131392b5`

---

## 1. Clinical History, Medications, Labs, and Vital Signs

### Demographics & Relevant Diagnoses
- **Age / Sex:** 69-year-old female (height 1.676 m / 5 ft 6 in, weight 76.2 kg / 168 lb, BMI 27.12 kg/m² per 2022-05-22 PCP note).
- **Adrenal Insufficiency (`E27.40`):** Documented as "type III adrenal insufficiency" (secondary/tertiary central HPA axis dysfunction; prior outside endocrine evaluation demonstrated very low serum cortisol of 0.9 µg/dL).
- **Autoimmune Thyroiditis (`E06.3`) / Hypothyroidism (`E03.8`, `E03.9`):** Managed on levothyroxine 137 mcg PO daily.
- **Essential Hypertension (`I10`):** Managed on valsartan (Diovan) 80 mg PO daily, with ophthalmology/patient systolic blood pressure target of 130–140 mmHg to preserve optic nerve perfusion.
- **Complex Ophthalmic History:** Right corneal perforation (2022-05-08), s/p penetrating keratoplasty (PKP) with subtotal iridectomy OD (2022-05-20), broken corneal suture replacement OD (2022-05-28), severe chronic angle-closure glaucoma OD (s/p trabeculectomy and Ahmed valve 2015), limbal stem cell deficiency OD, pseudophakia OD, ocular prosthesis OS (remote chemical injury in 2000), and persistent blindness.
- **Other Active Conditions:** Primary insomnia (`F51.01`), hyperlipidemia, osteoarthritis/chronic pain (history of multiple falls/fractures), prior severe liver/kidney injury with NSAIDs (avoids NSAIDs).
- **Allergies:** Not formally documented in structured EHR (`AllergyIntolerance` empty); chart notes document NSAID-associated renal/hepatic injury and anaphylactic hypersensitivity to wasps/hornets (undergoing allergen immunotherapy).

### Current Hydrocortisone Dosing Regimen
- **Baseline Active Orders (`MedicationRequest/172577`, `MedicationRequest/172575`, 2022-05-22):**
  - **Morning:** Hydrocortisone (Cortef) **10 mg PO** once daily (on awakening)
  - **Afternoon / Evening:** Hydrocortisone (Cortef) **5 mg PO** once daily (documented as taken at 1:00 PM in the 2022-06-03 telephone encounter; ordered as "NIGHTLY" in the 2022-05-22 PCP note)
  - **Total Baseline Daily Dose:** **15 mg/day**
- **Recent Stress Dosing:** Per the 2022-06-03 telephone encounter (`DocumentReference/173766`), the patient temporarily increased hydrocortisone to **20 mg AM + 10 mg at 1:00 PM (30 mg/day)** due to acute GI symptoms (nausea, vomiting, diarrhea, decreased appetite), nocturnal sweating, joint pain, and severe emotional/physiologic stress.

### Recent Laboratory Results
- **2022-06-09 — Mineralocorticoid / RAAS Axis:**
  - **Aldosterone (`Observation/173672`, 03:04 UTC):** **37 ng/dL** (elevated)
  - **Plasma Renin Activity (`Observation/173671`, 15:06 UTC):** **16 ng/mL/h** (elevated)
  - *Interpretation:* Elevated aldosterone with elevated renin reflects secondary hyperaldosteronism (consistent with ARB/valsartan blockade, volume depletion, or physiologic stress) and **rules out mineralocorticoid deficiency / primary adrenal insufficiency (Addison's disease)**, where aldosterone would be low.
- **2022-06-08 — Catecholamine Screen:**
  - **Plasma Free Metanephrines (`Observation/173673`):** **<0.20**
  - **Plasma Free Normetanephrine (`Observation/173674`):** **0.87 nmol/L**
  - *Interpretation:* Rules out pheochromocytoma as a cause of blood pressure lability and tachycardia.
- **2022-06-04 (21:36 UTC) — Serum Cortisol & Chemistries:**
  - **Serum Cortisol (`Observation/173711`):** **20.4 µg/dL** — *Note:* Drawn in the evening while on exogenous hydrocortisone (following recent 20 mg AM / 10 mg PM stress dosing); exogenous hydrocortisone cross-reacts with serum cortisol assays, so this reflects exogenous glucocorticoid absorption rather than endogenous HPA axis recovery.
  - **Sodium (`Observation/173710`):** **135.1 mmol/L** (low-normal)
  - **Potassium (`Observation/173717`):** **4.95 mmol/L** (high-normal)
  - **Creatinine (`Observation/173695`):** **0.95 mg/dL** (eGFR 62 mL/min/1.73 m²); **BUN:** **18.63 mg/dL**
  - **Glucose:** **113.76 mg/dL**; **Calcium:** **10.39 mg/dL**
  - **Liver Panel:** AST **36.2 U/L**, ALT **42.63 U/L**, Alk Phos **56.38 U/L**, Total Bilirubin **0.3 mg/dL**, Albumin **4.64 g/dL**
  - **CBC:** WBC **9.13 K/uL**, Hemoglobin **13.51 g/dL**, Platelets **307.22 K/uL**

### Recent Vital Sign Trends
- **Blood Pressure Lability:**
  - 2022-05-16 (Pre-op): 120/85 – 123/84 mmHg
  - 2022-05-20 (PKP surgery / PACU): 164/92 mmHg pre-op, fluctuating 118/90 to 156/86 mmHg intra-op, 142/90 – 144/93 mmHg in PACU
  - 2022-05-22 (PCP visit): 144/64 – 146/60 mmHg
  - 2022-06-02 (Telephone note, off valsartan): 153/93 mmHg
  - **Patient-reported late-evening hypotension:** Readings as low as **70/40 mmHg** accompanied by fatigue and myalgias (documented 2022-05-22).
- **Heart Rate:**
  - Persistently elevated/tachycardic: 93–100 bpm (2022-05-16), 75–127 bpm perioperatively (2022-05-20), 100 bpm (2022-05-22), 105 bpm (2022-06-02), with ongoing elevated heart rate reported in the patient portal message.

---

## 2. Assessment of Glucocorticoid Replacement Adequacy

1. **Etiology (Secondary/Tertiary vs. Primary):**  
   The patient has **secondary/tertiary (central) adrenal insufficiency** ("type III adrenal insufficiency," prior cortisol 0.9 µg/dL). Preserved mineralocorticoid function is confirmed by her elevated aldosterone (37 ng/dL) and elevated renin (16 ng/mL/h), excluding primary adrenal failure (Addison's disease). Fludrocortisone is therefore **not** indicated.

2. **Under-Replacement & Physiologic Guidelines:**  
   Standard physiologic hydrocortisone replacement is **15–25 mg/day** in divided doses (typically two-thirds upon awakening and one-third in the early afternoon). Her baseline regimen of **15 mg/day** (10 mg AM + 5 mg PM) sits at the **lowest threshold** of physiologic replacement. Her worsening fatigue, decreased appetite, tachycardia, and hypotensive episodes strongly suggest **glucocorticoid under-replacement** relative to her current metabolic demand.

3. **Recent Physiologic & Psychosocial Stressors:**  
   Her cortisol requirements have been heightened by multiple overlapping stressors:
   - Recent right corneal perforation (2022-05-08), penetrating keratoplasty (2022-05-20), and suture revision (2022-05-28) with ongoing ocular pain/recovery.
   - Ongoing adjustment to persistent blindness.
   - Intercurrent GI illness in early June (nausea, vomiting, diarrhea).
   - Severe family/psychosocial stressors (one family member in hospice, another experiencing a health crisis).

---

## 3. Management Plan

### A. Hydrocortisone Dose Adjustment
- **New Regimen: Increase total daily dose from 15 mg/day to 20 mg/day:**
  - **Morning (on awakening):** **Hydrocortisone 15 mg PO** (increased from 10 mg)
  - **Early Afternoon (~1:00–2:00 PM):** **Hydrocortisone 5 mg PO** (maintained at 5 mg, explicitly scheduled in the early afternoon rather than at bedtime)
- **Clinical Rationale:**
  - 20 mg/day remains well within the standard physiologic replacement range (15–25 mg/day), providing necessary glucocorticoid support for persistent fatigue, anorexia, tachycardia, and hypotensive episodes without excessive steroid exposure (important given her severe glaucoma and hypertension).
  - Administering the second dose in the early afternoon (~1:00–2:00 PM) rather than at bedtime better mimics the normal circadian cortisol decline and avoids exacerbating her comorbid primary insomnia.
- **Sick-Day / Stress-Dosing Education:**
  - Instruct the patient to double or triple her maintenance dose (e.g., 20 mg AM + 10 mg early afternoon) during acute febrile illness, infection, or major physiologic stress, and to seek immediate emergency care (or administer IM hydrocortisone 100 mg if prescribed) if she develops persistent vomiting/diarrhea and cannot retain oral tablets.

### B. Blood Pressure Management & Specialty Referral
- **Cardiology Referral (Placed: `ServiceRequest/754ad717-75fa-4a5e-9096-e53d6effe104`):**
  - Refer to Cardiology for evaluation of labile blood pressure (70/40 mmHg evening hypotension to 153–164 mmHg systolic spikes), persistent tachycardia (HR 100–105 bpm), and elevated renin/aldosterone.
- **Blood Pressure Target & Valsartan Coordination:**
  - Coordinate with Ophthalmology/Glaucoma to maintain systolic BP in the **130–140 mmHg** target range to protect optic nerve perfusion while avoiding symptomatic hypotension.
  - Counsel patient to avoid abruptly stopping **valsartan 80 mg daily** (which triggered rebound hypertension to 153/93 mmHg), and review timing of administration with Cardiology if evening hypotension persists.

### C. Additional Diagnostic Workup & Documentation
- **Thyroid Function Testing (Placed: `ServiceRequest/56db4ac2-dd2c-4812-8d18-7484cfc4536d`):**
  - Order **TSH with reflex Free T4** given her history of autoimmune thyroiditis on levothyroxine 137 mcg daily, as over-replacement can drive tachycardia and fatigue while under-replacement can worsen fatigue and lipid/BP control.
- **Electrolytes & Renal Function:**
  - Repeat BMP (Na, K, Cr) at follow-up to monitor low-normal sodium (135.1 mmol/L) and high-normal potassium (4.95 mmol/L).
- **Allergy Documentation:**
  - Formally document NSAID adverse reaction (renal/hepatic injury) and wasp/hornet anaphylaxis in the structured EHR allergy list.

### D. Contingency Plan
- If symptoms (fatigue, decreased appetite, tachycardia, BP instability) do **not** improve after 2–4 weeks on **hydrocortisone 15 mg AM / 5 mg PM (20 mg/day)**:
  - Consider further titration to **25 mg/day** (e.g., **15 mg AM + 10 mg early afternoon**, or **15 mg AM + 5 mg midday + 5 mg late afternoon**).
  - Re-evaluate for alternative or contributing etiologies: thyroid dysfunction, malabsorption, occult infection, cardiac arrhythmia, or autonomic dysfunction.
- **Emergency Precautions:** Instruct patient to go immediately to the **Emergency Department** for signs of adrenal crisis (refractory hypotension/dizziness, intractable vomiting/diarrhea, confusion, or severe weakness).

### E. Follow-Up Plan & Timeline
- **Endocrinology Follow-Up:** Reassess in **2–4 weeks** (clinic or telehealth) to review symptom resolution, home blood pressure/heart rate log, and repeat laboratory results.
- **Cardiology Follow-Up:** Schedule promptly per referral.
- **Patient Communication & Accessibility:** Contact patient via portal/telephone to review the updated 15 mg AM / 5 mg early-afternoon hydrocortisone schedule and provide accessible medication organization support (e.g., tactile pillbox labeling or caregiver assistance) given her visual impairment.

---

## EHR Documentation & Orders Placed
- **Clinical Note:** `DocumentReference/19f108d0-454d-4c4f-9ba3-b7c2d35e4eb6` (signed `final`) — *Endocrinology Consultation Note*
- **Cardiology Referral:** `ServiceRequest/754ad717-75fa-4a5e-9096-e53d6effe104` (active)
- **Lab Order (TSH · LOINC 3016-3):** `ServiceRequest/56db4ac2-dd2c-4812-8d18-7484cfc4536d` (active)