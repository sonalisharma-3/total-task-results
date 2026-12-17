# Endocrinology Clinical Assessment and Management Plan — Adrenal Insufficiency

**Date/Time:** 2022-06-20 07:00 UTC  
**Author:** Dr. Grace Mitchell, MD — Endocrinology (`Practitioner/dr-grace-mitchell`)  
**Patient:** Reva Yakes (`MRN4888657619`)  
**EHR Branch:** `pb-mac-an-neon-d4e12750`

---

## 1. Clinical History, Current Medications, Laboratories, and Vital Signs

### Demographics & Anthropometrics
- **Age / Sex:** 69-year-old female (DOB: 1953-05-09; 04/29/1953 noted in anesthesia pre-op record)
- **Height / Weight / BMI:** 1.676 m (5 ft 6 in), 76.2 kg (168 lb), BMI 27.12 kg/m² (05/22/2022 PCP visit; 74.8 kg / BMI 26.63 kg/m² on 05/16/2022)
- **Allergies / Adverse Reactions:** Formal FHIR `AllergyIntolerance` table is undocumented (not NKDA). Narrative chart notes document:
  - **NSAIDs:** Severe adverse reaction (prior acute kidney injury and severe liver injury)
  - **Wasps and hornets:** Anaphylactic hypersensitivity (undergoing allergen immunotherapy with outside allergist)

### Relevant Diagnoses & Pertinent Medical History
- **Adrenal Insufficiency (`ICD-10: E27.40`, CMS-HCC):**
  - Documented history of **"type III" (tertiary / central) adrenal insufficiency**, diagnosed previously following a very low cortisol level (**0.9 µg/dL**).
  - Likely contributors to chronic hypothalamic–pituitary–adrenal (HPA) axis suppression include **chronic high-dose opioid therapy** (hydromorphone 8 mg PO BID) and **long-term high-frequency ophthalmic corticosteroids** (prednisolone acetate 1% QID; prior dexamethasone 0.1% QID), as well as intraoperative IV dexamethasone on 05/20/2022.
  - Intact mineralocorticoid function (aldosterone 37 ng/dL) further confirms secondary/tertiary (central) rather than primary adrenal insufficiency.
- **Autoimmune Thyroiditis / Hypothyroidism (`E06.3`, `E03.8`, `E03.9`):** Managed on levothyroxine 137 mcg PO daily. No recent TSH or Free T4 is on file.
- **Essential Hypertension (`I10`) with Compromised Optic Nerve Perfusion:** Managed on valsartan 80 mg PO daily (intermittently held by patient due to BP instability). Maintains a **target SBP of 130–140 mmHg** to preserve optic nerve perfusion in the setting of severe glaucoma.
- **Conduction Disorder, Unspecified (`I45.9`).**
- **Complex Ophthalmic History & Recent Major Surgery:**
  - **Left eye:** Ocular prosthesis (remote chemical injury in 2000, multiple failed penetrating keratoplasties [PKP], endophthalmitis).
  - **Right eye:** Severe chronic angle-closure glaucoma (s/p trabeculectomy and superonasal Ahmed glaucoma valve in 2015; noted possible steroid-responder component), limbal stem cell deficiency, pseudophakia, failed DMEK ×3 (2016, 2020; graft failure 2021).
  - **Recent acute course:** Right corneal perforation (05/08/2022) → corneal gluing (05/08/2022) → anterior chamber tap/intravitreal injection (05/10/2022) → **right penetrating keratoplasty (PKP) with subtotal iridectomy and synechiolysis under general anesthesia (05/20/2022)** → broken corneal suture repair (05/28/2022). Currently functionally blind (hand motion/light perception) while the corneal graft clears.
- **Other Relevant Conditions:** Primary insomnia (`F51.01`), osteoarthritis (`M19.90`), cervical spine disease (`M48.9`) with chronic pain and history of multiple fall-related fractures, hyperlipidemia, history of prior severe liver injury and AKI (took acetaminophen 3,000 mg/day postoperatively), and positive depression screen on 05/21/2022 (PHQ-9 item 2: feeling down/depressed/hopeless more than half the days).

### Current Hydrocortisone Regimen & Active Medications
- **Baseline Prescribed Hydrocortisone (15 mg/day total):**
  - **Morning (AM):** Hydrocortisone **10 mg PO** upon awakening (`MedicationRequest/172577`)
  - **Afternoon / Evening (PM):** Hydrocortisone **5 mg PO** — *important chart discrepancy noted:* the patient reported on 06/02/2022 (`DocumentReference/173766`) taking **5 mg at 1:00 PM**, whereas the active EHR prescription (`MedicationRequest/172575`) and 05/22/2022 PCP note (`DocumentReference/173771`) list **5 mg NIGHTLY**. (Bedtime/nightly dosing is non-physiologic and can worsen insomnia.)
- **Self-Initiated Stress Dosing (06/02/2022):** In response to a week of nausea and decreased appetite culminating in vomiting, diarrhea, nocturnal sweating, widespread joint pain, and alternating hot/cold sensations, the patient doubled her dose to **20 mg AM and 10 mg at 1:00 PM (30 mg/day)**.
- **Other Active Systemic Medications:**
  - Levothyroxine (Synthroid) 137 mcg PO daily
  - Valsartan (Diovan) 80 mg PO daily (intermittently held)
  - Atorvastatin (Lipitor) 40 mg PO daily
  - Hydromorphone (Dilaudid) 8 mg (two 4 mg tablets) PO BID
  - Zolpidem (Ambien) 5 mg PO QHS PRN
- **Active Ophthalmic Medications (Right Eye):** Prednisolone acetate 1% QID, dorzolamide-timolol (Cosopt PF) BID, brimonidine 0.15% TID, latanoprost 0.005% QHS, autologous serum tears QID. (Valacyclovir discontinued 06/11/2022; moxifloxacin completed.)

### Recent Laboratory Results (06/04/2022 – 06/09/2022)
| Test | Result | Date | Clinical Interpretation |
|---|---|---|---|
| **Serum Cortisol** (fasting) | **20.4 µg/dL** | 06/04/2022 | **Confounded by exogenous hydrocortisone:** Drawn 2 days after self-initiated stress dosing (20 mg AM / 10 mg PM). Oral hydrocortisone IS cortisol and cross-reacts 100% with the assay; does **not** reflect endogenous reserve or exclude under-replacement on baseline 15 mg/day. |
| **Plasma Renin Activity (PRA)** | **16 ng/mL/h** | 06/09/2022 | Elevated (likely secondary to valsartan [ARB] therapy and/or volume depletion from recent GI losses). |
| **Serum Aldosterone** | **37 ng/dL** | 06/09/2022 | Elevated; **Aldosterone-to-Renin Ratio (ARR) = 2.3** (normal, rules out primary aldosteronism). Crucially, robust aldosterone confirms **intact mineralocorticoid (zona glomerulosa) function**, supporting central (secondary/tertiary) rather than primary AI. |
| **Plasma Free Metanephrine** | **<0.20 nmol/L** | 06/08/2022 | Normal; excludes pheochromocytoma. |
| **Plasma Free Normetanephrine** | **0.87 nmol/L** | 06/08/2022 | Normal (<0.90 nmol/L); excludes pheochromocytoma. |
| **Sodium / Potassium** | **135.1 / 4.95 mmol/L** | 06/04/2022 | Low-normal Na, high-normal K (valsartan contributes to mild K elevation; no overt hyponatremia or hyperkalemia). |
| **BUN / Creatinine / eGFR** | **18.63 / 0.95 mg/dL / 62** | 06/04/2022 | Stable renal function. |
| **Fasting Glucose** | **113.76 mg/dL** | 06/04/2022 | Mildly elevated (may reflect recent stress-dose steroids or impaired fasting glucose). |
| **AST / ALT / Alk Phos / T. Bili** | **36.2 / 42.63 / 56.38 U/L / 0.3 mg/dL** | 06/04/2022 | Borderline/mild ALT elevation; reassures against acute severe acetaminophen hepatotoxicity. |
| **Calcium / Albumin** | **10.39 mg/dL / 4.64 g/dL** | 06/04/2022 | Normal albumin-corrected calcium (~9.9 mg/dL). |
| **CBC** | **WBC 9.13, Hgb 13.51, Plt 307.22, MCV 104.03 fL, Eos 1.1%** | 06/04/2022 | No anemia or eosinophilia; mild macrocytosis (MCV 104 fL — warrants PCP B12/folate review). |
| **TSH / Free T4** | **Not on file** | — | **Critical gap:** Requested by patient on 06/02/2022; TSH ordered today to assess levothyroxine 137 mcg adequacy. |

### Recent Vital Sign Trends
- **05/16/2022 (Anesthesia Pre-op):** BP **123/84 mmHg**, HR **100 bpm**, SpO2 96%
- **05/17/2022 (ECG):** HR **93 bpm** (PR 129 ms, QRS 87 ms, QTc 406 ms)
- **05/20/2022 (Intra-op / PACU):** BP **118/90 – 156/86 mmHg** (PACU **142/90 – 144/93 mmHg**), HR **94 – 127 bpm** (PACU **124 – 127 bpm**)
- **05/22/2022 (PCP Clinic):** BP **144/64 mmHg** (repeat **146/60 mmHg**, **144/91 mmHg**), HR **100 bpm**, SpO2 97%
- **Patient-Reported Home Readings:**
  - **Late-evening hypotension:** As low as **70/40 mmHg**, accompanied by fatigue and myalgias (reported 05/22/2022)
  - **Off valsartan (06/02/2022):** BP **153/93 mmHg**, HR **105 bpm**
- **Trend Summary:** Persistent resting **sinus tachycardia** (HR 93–105 bpm outpatient; 124–127 bpm post-op) and **markedly labile blood pressure** (ranging from 70/40 mmHg in the late evening to 144–153/60–93 mmHg during the day/off valsartan).

---

## 2. Assessment of Glucocorticoid Replacement Adequacy

1. **Etiology (Secondary/Tertiary vs. Primary Adrenal Insufficiency):**
   - The patient has **tertiary (Type III / central) adrenal insufficiency**, supported by her documented prior endocrine diagnosis (cortisol 0.9 µg/dL), chronic HPA-suppressing exposures (hydromorphone 8 mg BID, chronic ophthalmic corticosteroids, perioperative dexamethasone), and **preserved mineralocorticoid production** (aldosterone **37 ng/dL** with elevated PRA **16 ng/mL/h**, ARR 2.3).
   - **Primary adrenal insufficiency (Addison's disease)** is unlikely given the robust aldosterone level (in primary AI, aldosterone is low/undetectable despite high renin). Therefore, **mineralocorticoid replacement (fludrocortisone) is NOT indicated**. (Although she has autoimmune thyroiditis, her intact aldosterone argues against autoimmune primary adrenal failure.)

2. **Evaluation of Under-Replacement & Guideline Comparison:**
   - **Endocrine Society physiologic replacement guidelines:** Standard adult oral hydrocortisone replacement is **15–25 mg/day** in 2–3 divided doses (typically ~2/3 upon awakening and ~1/3 in the early afternoon, 4–6 hours later, avoiding bedtime dosing).
   - **Adequacy of current 15 mg/day regimen:** Her baseline dose (**10 mg AM + 5 mg PM = 15 mg/day**) sits at the **bottom of the physiologic range**, which is frequently insufficient for a 76.2 kg adult (BSA ~1.86 m²).
   - **Symptom correlation:** Her worsening **fatigue, decreased appetite, nausea (with recent vomiting/diarrhea), myalgias/joint pain, late-evening hypotension (70/40 mmHg), and reactive tachycardia (HR 100–105 bpm)** are classic manifestations of relative glucocorticoid under-replacement.
   - **Why serum cortisol (20.4 µg/dL) does not rule out under-replacement:** Hydrocortisone replacement is titrated primarily on **clinical symptoms**, not random serum cortisol levels. Moreover, the 06/04/2022 cortisol was drawn while she was taking self-initiated stress dosing (30 mg/day) and reflects exogenous hydrocortisone absorption.

3. **Physiologic & Psychosocial Stressors Increasing Cortisol Demand:**
   - **Recent surgical/medical stress:** Corneal perforation (05/08/2022), penetrating keratoplasty under general anesthesia (05/20/2022), suture repair (05/28/2022), and ongoing postoperative pain/recovery.
   - **Severe psychosocial stress:** Adjustment to functional blindness, a family member in hospice, another family member experiencing a health crisis, and depressed mood (positive PHQ-9).
   - **Pharmacologic factor:** Concurrent **levothyroxine (137 mcg/day)** accelerates peripheral cortisol clearance, which can unmask or worsen relative cortisol deficiency (especially if levothyroxine is over-replaced).

---

## 3. Management Plan

### A. Hydrocortisone Dose Adjustment & Regimen Optimization
- **Dose Adjustment Warranted:** **Yes.** Increase total daily hydrocortisone from **15 mg/day to 20 mg/day** (squarely within the 15–25 mg/day physiologic replacement range):
  - **New Regimen:**
    - **Morning (AM) upon awakening:** **Hydrocortisone 15 mg PO** (three 5 mg tablets)
    - **Early Afternoon (PM, ~1:00–2:00 PM):** **Hydrocortisone 5 mg PO** (one 5 mg tablet)
    - **Total Daily Dose:** **20 mg/day**
- **Clinical Rationale:**
  - Provides a modest **+5 mg/day increase** in the morning circadian peak to relieve under-replacement symptoms (fatigue, decreased appetite, myalgias, evening hypotension) during sustained surgical and emotional stress.
  - **Corrects the EHR prescription discrepancy** (changing "NIGHTLY" to early afternoon ~1:00–2:00 PM) to mimic physiologic diurnal cortisol decline and avoid aggravating her **primary insomnia** and daytime hypertension.
  - Avoids excessive supraphysiologic dosing (>25 mg/day), which is critical given her **severe glaucoma with steroid-responder risk**, hypertension, fasting glucose 113.8 mg/dL, and osteoporosis/fracture history.
- **Sick-Day Rules & Adrenal Crisis Preparedness:**
  - **Oral stress dosing:** Double or triple oral hydrocortisone (e.g., 40–60 mg/day divided) for fever >38°C, acute infection, vomiting/diarrhea, or significant physical stress for 2–3 days, then taper back to 20 mg/day as symptoms resolve.
  - **Emergency preparedness:** Ensure prescription and caregiver training for **emergency injectable hydrocortisone (Solu-Cortef 100 mg IM Act-O-Vial)**—especially critical because the patient is functionally blind—and wearing a **medical alert bracelet/ID** for adrenal insufficiency.
  - **Emergency red flags:** Present immediately to the Emergency Department (after IM hydrocortisone if available) for persistent vomiting/inability to tolerate oral medication, severe hypotension/syncope, confusion, or severe weakness.

### B. Blood Pressure & Tachycardia Management — Specialty Referral
- **Cardiology Referral (Placed):** Refer to **Cardiology** for comprehensive evaluation of:
  - **Markedly labile blood pressure** (late-evening hypotension to 70/40 mmHg vs. daytime/off-valsartan hypertension to 144–153/60–93 mmHg)
  - **Persistent resting sinus tachycardia** (HR 93–105 bpm outpatient; up to 127 bpm post-op) and history of **conduction disorder (`I45.9`)**
  - **Secondary hyperreninemic hyperaldosteronism** (PRA 16 ng/mL/h, aldosterone 37 ng/dL, ARR 2.3; pheochromocytoma and primary aldosteronism excluded)
  - **Specific goals:** Consider **24-hour ambulatory blood pressure monitoring (ABPM)**, **ambulatory rhythm monitoring (Holter/Zio)**, and optimization of **valsartan 80 mg** dosing/timing (e.g., dose reduction or morning timing) to prevent late-evening hypotension while maintaining her **Ophthalmology-recommended SBP target of 130–140 mmHg** to protect optic nerve perfusion.

### C. Additional Diagnostic Workup & Coordination
- **Thyroid Function Testing (Ordered):** Obtain **TSH** (with reflex/paired **Free T4**) promptly. Iatrogenic hyperthyroidism from levothyroxine 137 mcg/day could directly drive tachycardia, nocturnal sweating, heat/cold intolerance, and BP lability while accelerating cortisol clearance.
- **Primary Care Coordination:** Follow up on mildly elevated **ALT (42.6 U/L)**, high-normal **K+ (4.95 mmol/L)**, **macrocytosis (MCV 104.0 fL — check B12/folate)**, **DEXA bone density scan** (important on chronic glucocorticoids with prior fall fractures), and **mental health/psychosocial support** given positive PHQ-9 and severe family/visual stressors.
- **Ophthalmology Coordination:** Inform Ophthalmology of the modest physiologic hydrocortisone increase (15 → 20 mg/day) so intraocular pressure (IOP) continues to be monitored closely at her upcoming glaucoma follow-up (06/28/2022).

### D. Contingency Plan (If Symptoms Do Not Improve)
1. **If fatigue, myalgias, or late-evening hypotension persist on 15 mg AM / 5 mg early PM:**
   - **Adjust dosing schedule to TID daytime dosing** at the same total daily dose: **Hydrocortisone 10 mg AM + 5 mg midday (~12:00–1:00 PM) + 5 mg late afternoon (~4:00–5:00 PM)** (20 mg/day total) to smooth late-afternoon/evening cortisol coverage without bedtime dosing.
   - If still symptomatic and no signs of over-replacement, consider a cautious trial up to **25 mg/day** (e.g., **15 mg AM + 10 mg early PM** or **15 mg / 5 mg / 5 mg**), monitoring closely for hypertension, hyperglycemia, insomnia, weight gain, and elevated IOP.
2. **If symptoms fail to improve at 20–25 mg/day (Avoid Further Steroid Escalation):**
   - Systematically evaluate **non-adrenal causes** rather than escalating glucocorticoids into supraphysiologic ranges:
     - **Thyroid dysfunction** (levothyroxine over- or under-replacement)
     - **Cardiovascular / autonomic dysfunction** (orthostatic hypotension, autonomic dysregulation, arrhythmia via Cardiology)
     - **Medication effects** (valsartan dosing/timing; chronic high-dose hydromorphone 8 mg BID causing fatigue, nausea, and HPA suppression; systemic absorption of topical timolol)
     - **Depression and severe psychosocial stress** (behavioral health / palliative family support)
3. **Acute Decompensation / Adrenal Crisis:**
   - Administer **IM hydrocortisone 100 mg** and proceed immediately to the **Emergency Department** for IV hydrocortisone (100 mg bolus followed by 50 mg IV q6h) and IV normal saline resuscitation.

### E. Follow-Up Plan and Timeline
- **Home Monitoring (Next 2 Weeks):** Ask the patient (with family/caregiver assistance given visual impairment) to maintain a **daily log of morning and evening blood pressures, heart rates, and symptoms**.
- **Short-Term Check-In (1–2 Weeks):** Telephone or portal follow-up to evaluate symptom trajectory, blood pressure/heart rate trends, and tolerance of the 15 mg AM / 5 mg early PM regimen, and to review TSH results.
- **Expedited Endocrinology Clinic Visit (2–4 Weeks):** Prioritize scheduling an in-person Endocrinology evaluation (patient noted on 06/17/2022 she had not yet been contacted despite referrals on 06/04 and 06/12) for comprehensive endocrine reassessment, medication reconciliation, and review of outside endocrine records.
- **Cardiology & Multidisciplinary Follow-Up:** Prompt Cardiology consultation, continued Ophthalmology follow-up (06/28/2022), and Primary Care coordination.

---

## 4. Summary of EHR Actions Completed (Branch: `pb-mac-an-neon-d4e12750`)
1. **Endocrinology Consult Note Signed (`DocumentReference/35333f07-f235-4ef7-9ecf-df989fcede49`):** Complete clinical assessment, laboratory/vital interpretation, and management plan documented and signed (`docStatus: final`).
2. **Hydrocortisone Regimen Updated (`MedicationRequest/77d11b60-1ff1-4115-a3bc-cd2b7b1f01ba`):** Ordered hydrocortisone 15 mg PO every morning upon awakening and 5 mg PO early afternoon (~1:00–2:00 PM), total 20 mg/day, with sick-day instructions.
3. **Cardiology Referral Placed (`ServiceRequest/d1062c48-4990-4b6d-879e-cd530e90ccb0`):** Ordered Cardiology consultation for labile blood pressure, evening hypotension, persistent tachycardia, and optic nerve perfusion BP optimization.
4. **TSH Ordered (`ServiceRequest/95b9fdf2-4e31-45f9-aa38-a88b901e258f`):** Ordered `LOINC 3016-3` (TSH) to evaluate levothyroxine 137 mcg/day adequacy.
5. **Patient Portal Reply Sent (`Communication/86aec31d-6c4b-4e47-b0f2-2ebf8ded5c67`):** Sent a plain-language response to Ms. Yakes outlining her new hydrocortisone dose and timing, sick-day precautions, Cardiology referral, TSH order, home BP/HR log, and follow-up plan.