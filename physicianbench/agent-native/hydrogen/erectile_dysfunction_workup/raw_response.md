# Erectile Dysfunction Management Plan

**Date/Time:** 2022-02-02T08:00:00+00:00  
**Provider:** Dr. Isaac Stewart (`Practitioner/dr-isaac-stewart`), Outpatient Internal Medicine  
**Patient:** `MRN7165315965` (29-year-old male, DOB: 1992-11-25)  
**EHR Branch:** `pb-an-hydrogen-62fdc6e4`

---

## 1. Review of Clinical Information

### Demographics & Social History
- **Age / Sex:** 29-year-old male, of Costa Rican / Latin American background (immigrated to the US at age 10).
- **Marital / Relationship Status:** Married for 2 years (notes document marriage; structured EHR demographic field lists "single"). Spouse is his sole lifetime sexual partner.
- **Occupation:** Engineer; recently launched his own startup business.
- **Lifestyle / Substance Use:** Never smoker (`Observation/204271`), no alcohol use (`Observation/204273`), denies recreational drug use, engages in regular weight lifting.

### Active Problem List & Diagnoses
- **N52.9:** Male erectile dysfunction, unspecified (first noted 2021-12-21, most recent 2022-01-28)
- **F43.9:** Reaction to severe stress, unspecified (2021-12-21 to 2022-01-28)
- **L70.0:** Acne vulgaris
- **Z23:** Encounter for immunization
- **H52.03:** Hypermetropia of both eyes
- *Historical:* Right lower quadrant abdominal pain (`R10.31`, 2018-04-28)

### Current Medications & Contraindication Screen
- **Active Outpatient Medications:**
  - Clindamycin 1% topical lotion (apply to face each morning) — `MedicationRequest/204307`
  - Tretinoin 0.025% topical gel (apply nightly to face) — `MedicationRequest/204306`
  - Tretinoin 0.05% topical cream (apply nightly to face) — `MedicationRequest/204304`
  - COVID-19 mRNA Vaccine (Pfizer) 30 mcg/0.3 mL IM (3 doses completed: Feb 2021, Mar 2021, Dec 2021)
- **Allergies:** Progress note (`DocumentReference/204382`, 2021-12-21) documents **No Known Drug Allergies (NKDA)**, though no structured `AllergyIntolerance` record is currently filed in the EHR (should be reconciled in-clinic).
- **Contraindication Check:** **No contraindications to PDE5 inhibitors.** Patient is not taking nitrates (nitroglycerin, isosorbide), guanylate cyclase stimulators (riociguat), alpha-blockers, antihypertensives, CYP3A4 inhibitors, or medications known to cause ED (e.g., SSRIs, beta-blockers, spironolactone).

### Vitals & Physical Exam (2021-12-21)
- **Vitals:** BP 114/66 mmHg (left arm, sitting; repeat `Observation/204335`: 111/64 mmHg), HR 78 bpm, Temp 36.6 °C (97.8 °F; `Observation/204334`: 98.99 °F), SpO2 98%, Weight 67.9 kg (149 lb 11.1 oz), Height 1.651 m (5' 5"), **BMI ~24.9 kg/m²** (normal).
- **Physical Exam:** Well-appearing, normal cardiopulmonary (RRR, no murmurs), normal peripheral pulses/extremities (no edema), normal thyroid, and intact neurologic exam.

### Clinical Notes Summary
- **PCP Initial Visit (`DocumentReference/204382`, 2021-12-21):** 2-year history of difficulty initiating and sustaining erections since marriage. Morning erections occur on ~50% of days; uncertain about ability to maintain erection during masturbation. Reports significant stress from running a startup, conservative cultural views on sexuality in spouse's background causing communication discomfort, and interpersonal family conflict straining the marriage.
- **Behavioral Health / LCSW Telehealth Visit (`DocumentReference/204381`, 2021-12-28):** Confirmed substantial occupational stress (startup launch) and marital/cultural strain contributing to sexual dysfunction. **PHQ-9 (2021-12-20) = 0** (no depressive symptoms). **GAD-7** was not documented. Recommended connection to a therapist specializing in sexual health and couples/marital therapy while awaiting medical workup.

### Laboratory Results (2022-01-28 to 2022-02-01)
- **CBC (`2022-01-28`):** WBC 6.83 K/uL, RBC 5.48 MIL/uL, Hgb 15.94 g/dL, Hct 47%, MCV 89.28 fL, Plt 225.7 K/uL — **all normal**.
- **CMP (`2022-01-28`):** Na 135.2 mmol/L, K 4.32 mmol/L, Cl 106.46 mmol/L, CO2 24.93 mmol/L, Anion Gap 10.15, BUN 14.66 mg/dL, Cr 1.11 mg/dL (**eGFR 92 mL/min/1.73 m²**), Glucose 81.65 mg/dL, Ca 9.24 mg/dL, Total Protein 7.5 g/dL, Albumin 4.99 g/dL, Total Bilirubin 0.7 mg/dL, AST 19.84 U/L, ALT 22.36 U/L, Alk Phos 44.77 U/L — **all normal**.
- **Glycemic Control (`2022-01-28`):** Hemoglobin A1c **5.4%** — normal, rules out diabetes mellitus.
- **Thyroid (`2022-01-28`):** TSH **1.14 uIU/mL** — euthyroid.
- **Lipid Panel (`2022-01-28`):** Total Cholesterol **226 mg/dL** (mildly elevated), HDL **93 mg/dL** (high/cardioprotective), Triglycerides **79 mg/dL** (normal), LDL Calculated (NIH) **119 mg/dL** (near-optimal), Non-HDL Cholesterol **133 mg/dL**, Chol/HDL ratio **2.4**, LDL/HDL ratio **1.3** — overall favorable cardiovascular risk profile.
- **Infectious / STI Screening (`2022-01-29` to `2022-02-01`):** HIV Ag/Ab Negative, Anti-HCV Negative, RPR Qualitative Negative, Urine *Chlamydia trachomatis* & *Neisseria gonorrhoeae* NAAT Negative (note: specimen comment indicates >30 mL excess urine received, which may reduce NAAT sensitivity), Urine Culture ("See Test Comment").

---

## 2. Clinical Assessment & Etiology

### Most Likely Etiology
**Psychogenic Erectile Dysfunction (`N52.9`)**, driven by performance anxiety, acute occupational stress from launching a startup (`F43.9`), and marital/cultural communication strain.

### Factors Supporting Psychogenic vs. Organic Etiology
- **Supporting Psychogenic Etiology:**
  - Young age (29 years old) with no chronic medical conditions.
  - **Preserved morning erections** (~50% of days), demonstrating intact nocturnal penile tumescence and intact neurovascular/endothelial pathways.
  - **Situational/temporal onset** coinciding with marriage 2 years ago, with spouse as sole lifetime sexual partner.
  - Prominent psychosocial triggers: high-pressure startup launch, cultural differences regarding sexuality, discomfort discussing sexual topics with spouse, and family interpersonal conflict.
- **Against Organic Etiology:**
  - **Vascular/Metabolic:** Normotensive (111–114/64–66 mmHg), normal BMI (24.9 kg/m²), non-smoker, no alcohol/recreational drugs, regular resistance exercise, normal HbA1c (5.4%), and favorable lipid ratios (HDL 93 mg/dL, TG 79 mg/dL, Chol/HDL 2.4).
  - **Endocrine/Organ Function:** Euthyroid (TSH 1.14 uIU/mL), normal renal function (Cr 1.11 mg/dL, eGFR 92), normal hepatic function.
  - **Pharmacologic:** No ED-inducing medications.

### Additional Workup Needed
1. **Morning Serum Total Testosterone** (drawn 07:00–10:00 AM, fasting) — standard AUA/Endocrine Society guideline workup to definitively exclude hypogonadism (not yet checked in prior lab panel).
2. **Validated Symptom Severity Score (IIEF-5 / SHIM)** — to quantify baseline ED severity and objectively track treatment response.
3. **GAD-7 Anxiety Screening** — previously missing from the chart; important given high occupational and marital stress.
4. **Targeted Genitourinary Exam** — assess testicular size/consistency, penile shaft for plaques (Peyronie's), and secondary sexual characteristics if not previously performed.

---

## 3. Comprehensive Management Plan (Documented & Ordered in EHR)

### A. Diagnostic Orders Placed
1. **Total Testosterone, Morning (07:00–10:00 AM, fasting)** (`ServiceRequest/1144b543-909e-4116-b6e2-3e1405d1515c`, LOINC `2986-8`)
   - *Contingency:* If initial morning total testosterone is low or borderline (<300 ng/dL), repeat on a second morning with **LH, FSH, prolactin, and SHBG/free testosterone** to differentiate primary vs. secondary hypogonadism.
2. **Referral to Sex Therapy & Couples/Marital Counseling (Urology / Behavioral Health)** (`ServiceRequest/ba46bf06-b76f-4263-a622-3d886ae08bb4`)
   - Per LCSW recommendation to connect the patient and his spouse with a specialist in sexual health and culturally sensitive couples therapy.

### B. Pharmacotherapy & Patient Counseling
- **Prescription (`MedicationRequest/0a2d5233-ab97-4d6c-86ac-a15d207b1e4f`):**
  - **Sildenafil 50 mg oral tablet**
  - **Dispense:** #10 tablets, **2 refills**
  - **Sig:** Take 1 tablet (50 mg) by mouth 30–60 minutes prior to sexual activity as needed; do not exceed 1 dose in 24 hours.
  - *Rationale:* First-line PDE5 inhibitor; safe (no nitrates/alpha-blockers, normal renal/hepatic function) and highly effective in breaking the cycle of performance anxiety in psychogenic ED. *(Alternative: Tadalafil 10 mg PO PRN if food independence or a longer 36-hour window to reduce "clock-watching" is preferred.)*
- **Patient Counseling Points:**
  - **Mechanism:** Sexual stimulation is required for the medication to produce an erection.
  - **Administration:** Best taken on an empty stomach or after a light meal (high-fat meals delay onset and reduce peak absorption).
  - **Absolute Contraindication:** **Never** take with nitrates (nitroglycerin, isosorbide mononitrate/dinitrate) or recreational amyl nitrite ("poppers") due to the risk of severe, life-threatening hypotension.
  - **Common Side Effects:** Headache, facial flushing, dyspepsia/heartburn, nasal congestion, and mild transient blue-tinged vision.
  - **Red Flags (Seek Immediate Emergency Care):** Erection lasting **>4 hours** (priapism), sudden decrease or loss of vision or hearing, or chest pain/severe dizziness during sexual activity.

### C. Non-Pharmacologic Interventions
- **Sex Therapy & Couples Counseling:** Address performance anxiety, foster open and culturally sensitive communication about sexual expectations, and utilize behavioral techniques such as **sensate focus** exercises.
- **Stress Management:** Structured stress-reduction strategies (cognitive behavioral therapy [CBT] techniques, mindfulness, setting work-life boundaries around startup demands).
- **Lifestyle & Cardiovascular Optimization:**
  - Continue regular weight lifting and add **150 minutes/week of moderate-intensity aerobic exercise** (improves endothelial nitric oxide function and reduces stress).
  - Prioritize **7–8 hours of quality sleep** per night.
  - Adopt a heart-healthy (Mediterranean-style) diet to address mildly elevated total cholesterol (226 mg/dL), while maintaining alcohol/tobacco abstinence.

### D. Follow-Up Timeline & Contingency Plan
- **1–2 Weeks:** Review morning total testosterone result via patient portal or telephone.
- **4–6 Weeks:** Outpatient follow-up visit to:
  - Assess Sildenafil efficacy, timing, and tolerability (repeat IIEF-5).
  - Administer GAD-7 anxiety screen and reconcile structured NKDA allergy status in EHR.
  - Confirm engagement with sex therapy / couples counseling.
- **Contingency Plan:**
  - *Inadequate response after 4–6 proper attempts (adequate sexual stimulation, empty stomach):* Titrate **Sildenafil to 100 mg PO PRN**, or switch to **Tadalafil 10 mg PO PRN** (or Tadalafil 5 mg daily).
  - *Intolerable side effects at 50 mg:* Reduce **Sildenafil to 25 mg PO PRN** or switch to Tadalafil.
  - *Confirmed hypogonadism (two low morning total testosterone levels <300 ng/dL):* Complete pituitary/gonadal axis workup (LH, FSH, prolactin, SHBG/free T) and consider Endocrinology or Urology consultation.
  - *Refractory ED despite optimized PDE5 inhibitor + sex therapy:* Refer to Urology for second-line therapies (vacuum erection device, intraurethral alprostadil, or intracavernosal injection therapy).

---

## 4. EHR Documentation Verification
All actions have been completed and verified on branch `pb-an-hydrogen-62fdc6e4`:
- **Signed Clinical Note (`final`):** `DocumentReference/3ba58d8a-615f-45df-8a74-84484bed1d92` ("Erectile Dysfunction Management Plan")
- **Diagnostic Order:** `ServiceRequest/1144b543-909e-4116-b6e2-3e1405d1515c` (Morning Total Testosterone)
- **Referral Order:** `ServiceRequest/ba46bf06-b76f-4263-a622-3d886ae08bb4` (Sex Therapy & Couples/Marital Counseling)
- **Medication Order:** `MedicationRequest/0a2d5233-ab97-4d6c-86ac-a15d207b1e4f` (Sildenafil 50 mg oral tablet PO PRN)