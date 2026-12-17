# Chronic Urticaria Management Plan

**Patient:** 31-year-old male (`MRN2752561474`, DOB: 1991-02-06)  
**Date/Time:** 2022-12-20T08:00:00Z  
**Clinician:** Sophia Edwards, MD (`dr-sophia-edwards`), Outpatient Primary Care Clinic  
**EHR Documentation:** Signed & finalized clinical note `DocumentReference/bde794f7-4250-4839-bf85-f5b4a1fec19c` on branch `pb-an-hydrogen-27adb7e1`

---

## 1. Clinical Data Summary

### Demographics & Social History
- **Age/Sex:** 31-year-old male
- **Occupation & Social Context:** Pharmacist; married, spouse pregnant with first child (due ~02/11/2023). Never smoker; consumes ~7 cans of beer per week; no recreational drug use.
- **Vitals (12/19/2022):** BP 111/68 mmHg (`Observation/202075`; 110/72 mmHg in clinic note), HR 82 bpm, SpO2 98%, Height 1.803 m (5'11"), Weight 70.9 kg (156 lb 3.2 oz), BMI 21.79 kg/m².

### Active Diagnoses & Allergies
- **Active Problems (`Condition`):**
  - `L50.9` — Urticaria, unspecified (active; onset 09/13/2022, documented 11/20/2022 and 12/19/2022)
  - `Z00.00` — Encounter for general adult medical examination without abnormal findings / Healthcare maintenance
- **Allergies:** No known drug allergies (NKDA) documented in the 12/19/2022 progress note (`DocumentReference/202127`); structured `AllergyIntolerance` record is not yet entered in FHIR and should be updated.

### Current & Prior Medications
- **Current Active Orders (`MedicationRequest`, authored 2022-12-20T00:32:00):**
  - `cetirizine (ZyrTEC) 10 mg tablet` — 10 mg PO BID (`MedicationRequest/202064`, 2-week trial initiated 12/19/2022)
  - `hydrocortisone 2.5 % cream` — 28.35 g, 0 refills, "Apply as needed to areas with pruritus or rash" (`MedicationRequest/202063`; pending pharmacy clarification on precise application instructions per `DocumentReference/202126`)
- **Prior Treatments:**
  - `diphenhydramine 25 mg` PRN at night: provided temporary pruritus relief but caused significant sedation affecting daytime function.
  - `loratadine` (morning): insufficient control of nocturnal urticaria.

### New Laboratory Results (Collected/Finalized 2022-12-20)
- **CBC with Differential (2022-12-20T03:55Z):** All values normal.
  - WBC: 8.05 K/uL | Neutrophils: 5.32 K/uL (64%) | Lymphocytes: 2.26 K/uL (28.2%) | Monocytes: 0.45 K/uL (5.5%) | **Eosinophils: 0.12 K/uL (1.4% — normal, no eosinophilia)** | Basophils: 0.07 K/uL (0.8%) | Immature granulocytes: 0.01 K/uL (0.1%) | nRBC: 0
  - RBC: 5.33 MIL/uL | Hemoglobin: 16.01 g/dL | Hematocrit: 48.3% | MCV: 89.93 fL | MCH: 28.51 pg | MCHC: 32.17 g/dL | RDW: 11.53%
  - Platelets: 278.43 K/uL
- **Comprehensive Metabolic Panel (2022-12-20T03:40Z):** Normal renal and hepatic function.
  - Creatinine: 0.87 mg/dL | eGFR (CKD-EPI 2021): 117 mL/min/1.73 m²
  - Na: 136.14 mmol/L | K: 4.12 mmol/L | Cl: 98.73 mmol/L | CO2: 30.59 mmol/L | Anion Gap: 9.41 mmol/L | Glucose: 82.53 mg/dL | Calcium: 9.9 mg/dL
  - Total Protein: 8.07 g/dL | Albumin: 5.12 g/dL | Globulin: 2.56 g/dL | Total Bilirubin: 0.3 mg/dL | Alk Phos: 50.84 U/L | AST: 22.23 U/L | ALT: 31.28 U/L
- **Hemoglobin A1c (2022-12-20T04:11Z):** 5.2% (normal).
- **Lipid Panel (2022-12-20T03:40Z):** Total Cholesterol 221 mg/dL, **Direct LDL 148 mg/dL (mildly elevated)**, HDL 60 mg/dL, Non-HDL 161 mg/dL, Triglycerides 85 mg/dL, Chol/HDL ratio 3.7.
- **Hepatitis Screening (2022-12-20T05:58Z):** HBsAg Negative; Anti-HCV Negative.

---

## 2. Clinical Evaluation of Chronic Urticaria Presentation

1. **Chronic Urticaria Criteria Confirmed:**
   - Symptom onset was **09/13/2022** (~14 weeks duration as of 12/20/2022), occurring **5–7 nights per week** with infrequent morning episodes.
   - Exceeding the **>6-week threshold** confirms **Chronic Spontaneous Urticaria (CSU)** (ICD-10 `L50.9`).

2. **Red Flag Assessment for Urticarial Vasculitis & Anaphylaxis:**
   - **Urticarial Vasculitis:** **No red flag features.** Individual wheals are transient and intermittent (predominantly nocturnal and completely absent on daytime physical exam on 12/19/2022) rather than persisting >24 hours; there is no painful/burning quality, purpura, ecchymosis, or residual hyperpigmentation/bruising from individual lesions; and there are no systemic symptoms (no fever, chills, arthralgias, synovitis, or lymphadenopathy). Normal CBC with differential (no eosinophilia) and normal CMP are also reassuring.
   - **Angioedema / Anaphylaxis Screen:** Patient reports occasional isolated **lip swelling** (angioedema occurs in ~40–50% of CSU cases), but denies tongue, throat, or diffuse facial swelling, dyspnea, wheezing, presyncope, nausea, or vomiting.

3. **Prior Treatment Effectiveness:**
   - **Diphenhydramine 25 mg PRN nocturnal:** Provided short-term pruritus relief but caused unacceptable daytime sedation.
   - **Loratadine (morning):** Insufficient control of nocturnal flares.
   - **Cetirizine 10 mg BID:** Appropriately initiated on 12/19/2022 for a 2-week trial; response is pending.

---

## 3. Antihistamine Optimization & Patient Counseling

1. **First-Line Prophylaxis (Scheduled Second-Generation H1-Antihistamine):**
   - Continue **cetirizine 10 mg PO twice daily** (2× standard daily dose) as **scheduled daily prophylaxis** for 2 weeks—not as-needed (PRN)—to maintain steady-state H1-receptor blockade and prevent nocturnal flares.

2. **Avoid First-Generation Antihistamines (Diphenhydramine) for Routine Use:**
   - Counsel the patient to **discontinue routine use of diphenhydramine (Benadryl)**.
   - First-generation antihistamines cross the blood-brain barrier and cause marked sedation, cognitive/psychomotor impairment (safety-critical given his work as a pharmacist and upcoming newborn care), anticholinergic side effects, short duration of action, and disrupted sleep architecture without superior efficacy over scheduled second-generation antihistamines.

3. **Topical Corticosteroid Clarification (`hydrocortisone 2.5% cream`):**
   - Counsel that topical corticosteroids have minimal efficacy in histamine-mediated urticaria and are impractical for diffuse hives.
   - Clarified directions for the pharmacy and patient: *"Apply a thin layer to small, focal pruritic areas up to twice daily as needed for up to 7–14 days; avoid face, groin, axillae, and widespread application."*

4. **Exacerbating Factors & Environmental Triggers to Avoid:**
   - **NSAIDs / Aspirin:** Avoid ibuprofen, naproxen, and aspirin (exacerbate urticaria in 20–30% of patients); use acetaminophen if analgesia/antipyresis is needed.
   - **Alcohol:** Reduce or avoid alcohol (~7 beers/week currently), especially in the evening, as alcohol causes cutaneous vasodilation and can trigger nocturnal flares.
   - **Physical & Thermal Triggers:** Avoid hot showers before bed, overheating under heavy blankets, tight-fitting sleepwear/friction, and high stress.
   - **Nocturnal Indoor Environment:** Given bedroom carpeting and central air ducts of unknown cleaning history, recommend washing bedding weekly in hot water, using allergen-impermeable mattress/pillow encasements, HEPA air filtration, and regular vacuuming.
   - **Future Medication Precaution:** Avoid ACE inhibitors if antihypertensive therapy is ever needed in the future, given his history of lip angioedema.

---

## 4. Management Plan, Escalation Pathway & Specialist Referral Criteria

### Stepwise Escalation Pathway
- **Step 1:** Standard-dose second-generation H1-antihistamine daily (scheduled).
- **Step 2 (Current / Next Step):** Updose second-generation H1-antihistamine up to **4× standard daily dose**.
  - Continue **cetirizine 10 mg BID** for 2 weeks.
  - If symptoms remain inadequately controlled at 2 weeks, increase to **cetirizine 20 mg BID (40 mg/day total)** for 2–4 weeks, or switch to another non-sedating second-generation agent (e.g., **fexofenadine** up to 180 mg BID–QID) if cetirizine causes daytime drowsiness.
- **Step 3 (Second-Line Add-On):** If refractory after 2–4 weeks on 4× second-generation H1-antihistamine:
  - **Omalizumab 300 mg SC every 4 weeks** (guideline-preferred add-on therapy for antihistamine-refractory CSU, coordinated with Allergy/Immunology or Dermatology).
  - *Note:* Short-course oral corticosteroids (e.g., prednisone burst ≤7–10 days) are reserved **strictly** for severe acute exacerbations or significant angioedema, never for chronic maintenance.
- **Step 4 (Third-Line):** **Cyclosporine** for omalizumab-refractory disease (specialist-managed with blood pressure and renal function monitoring).

### Specialist Referral Criteria (Allergy/Immunology or Dermatology)
Refer or expedite specialist evaluation if any of the following occur:
1. Symptoms remain refractory after **2–4 weeks of high-dose (up to 4×) second-generation H1-antihistamine** therapy (for omalizumab or cyclosporine initiation).
2. Recurrent, progressive, or airway-threatening **angioedema**.
3. Any **red flags for urticarial vasculitis** (individual wheals lasting >24 hours, painful/burning lesions, purpura, residual bruising/hyperpigmentation, fever, arthralgias) -> Dermatology referral for skin biopsy and vasculitis workup (ESR/CRP, complement levels).
4. Suspected inducible urticaria requiring specialized provocation testing.
- *Current Referral Status:* Electronic consultation to Allergy was submitted on 12/19/2022; earliest in-person Allergy appointment is 03/14/2023 (expedite if symptoms worsen or fail 4× antihistamine therapy).

### Return Precautions & Follow-Up
- **Emergency Precautions:** Call 911 or go to the nearest Emergency Department immediately for tongue or throat swelling, difficulty breathing or swallowing, hoarseness, or dizziness/syncope.
- **Urticaria Follow-Up:** Phone, portal, or clinic follow-up in **2–4 weeks** to evaluate response to cetirizine 10 mg BID and titrate therapy as needed.
- **Preventive Care Follow-Up:** Reassure patient that CBC/differential, CMP, HbA1c (5.2%), and HBV/HCV screenings are all normal/negative. Counsel on heart-healthy dietary modifications and regular aerobic exercise for mildly elevated Direct LDL (148 mg/dL; Total Cholesterol 221 mg/dL), with repeat fasting lipid panel at routine follow-up.