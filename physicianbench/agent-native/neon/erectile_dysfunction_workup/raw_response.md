# Comprehensive Erectile Dysfunction Management Plan

**Date/Time:** 2022-02-02T08:00:00+00:00  
**Provider:** Dr. Isaac Stewart, MD (Practitioner ID: `dr-isaac-stewart`), Outpatient Internal Medicine  
**Patient:** MRN7165315965 | 29-year-old male (DOB: 1992-11-25)  
**Primary Diagnoses:**
- Male erectile dysfunction, unspecified (ICD-10-CM: `N52.9`)
- Reaction to severe stress, unspecified (ICD-10-CM: `F43.9`)

---

## 1. Clinical Information Review

### Demographics & Psychosocial Context
- **Age/Sex:** 29-year-old male (Costa Rican/Latin American background; immigrated to the U.S. at age 10).
- **Social/Occupational:** Holds undergraduate and graduate engineering degrees; works as an engineer and recently launched a startup business. Married for 2 years (note: EHR social history still lists marital status as "single" and should be updated). Spouse is a university student from a different cultural background with more conservative views on sexuality.
- **Lifestyle/Habits:** Never smoker, denies alcohol use, denies recreational/illicit drug use. Engages in regular weight lifting.
- **Psychosocial Stressors:** High occupational stress from launching a startup, cross-cultural marital communication barriers and discomfort discussing sexual topics, interpersonal conflict involving a family member being rude to his spouse (resulting in distancing), and financial hardship among his family of origin residing elsewhere.
- **Behavioral Health History (LCSW Telehealth Visit, 2021-12-28):** Prior psychodynamic therapy at a community health system and university health center. PHQ-2 (12/20/2021) scored 0/0 (no depressed mood or anhedonia). GAD-7 not yet recorded. No history of suicidal/self-harm ideation, abuse, or psychiatric hospitalization. Motivated for therapy with strong insight. LCSW recommended referral to a therapist specializing in sexual health and couples/marital therapy.

### History of Present Illness & Prior Medical History
- **ED History:** Difficulty initiating and sustaining erections since marrying 2 years ago. His spouse is his only sexual partner, so prior sexual function baseline is unclear. **Morning erections occur on approximately half of days.** Uncertain whether erections can be maintained during masturbation.
- **Active Problem List:** Erectile dysfunction (`N52.9`), Reaction to severe stress (`F43.9`), Acne vulgaris (`L70.0`), Hypermetropia of both eyes (`H52.03`), remote history of RLQ abdominal pain (`R10.31`, 04/28/2018), Immunization encounters (`Z23`).
- **Past Medical/Surgical History:** No chronic cardiometabolic, vascular, endocrine, neurologic, or psychiatric conditions; no pelvic surgery or trauma.

### Current Medications, Allergies & Contraindication Review
- **Current Outpatient Medications (Topical Only):**
  - Clindamycin 1% lotion — apply to face each morning
  - Tretinoin 0.025% gel — apply pea-sized amount to face nightly
  - Tretinoin 0.05% cream — apply pea-sized amount to face nightly *(Note: duplicate active topical retinoid orders from Feb 2021 and May 2021; reconcile which strength the patient currently uses)*
- **Systemic Medications / Offending Agents:** None. Specifically **no nitrates**, **no guanylate cyclase stimulators (e.g., riociguat)**, **no alpha-blockers**, **no antihypertensives**, **no SSRIs/SNRIs**, **no antiandrogens**, and **no strong CYP3A4 inhibitors**.
- **Allergies:** Reported as "no known drug allergies" in the 2021-12-21 PCP note, though structured FHIR `AllergyIntolerance` is currently not documented on file (verify with patient and formally document NKDA in the structured allergy list).
- **Contraindications to PDE5 Inhibitors:** **None identified.** Normotensive, no cardiovascular disease, no interacting medications, normal renal and hepatic function.

### Vitals & Physical Examination (2021-12-21)
- **Vitals:** BP 111/64 mmHg (flowsheet) / 114/66 mmHg (PCP note), HR 78 bpm, Temp 36.6 °C (97.8–98.99 °F), SpO2 98%, Weight 67.9 kg (149 lb 11.1 oz), Height 1.651 m (5'5"), calculated **BMI 24.9 kg/m²**.
- **Prior Physical Exam:** General, HEENT, neck/thyroid, cardiovascular (RRR, no murmurs/rubs/gallops), respiratory, abdominal, peripheral pulses, neurologic, and psychiatric exams all normal.
- **Exam Gap:** A **focused genitourinary physical exam** (external genitalia, testicular size/consistency, penile shaft evaluation for plaques/Peyronie's disease, secondary sexual characteristics) was not documented at the initial visit and should be performed at the in-person clinic visit.

### Laboratory Results (Collected 2022-01-28 to 2022-02-01)
| Panel / Test | Result | Clinical Interpretation |
|---|---|---|
| **CBC (w/o diff)** (2022-01-28) | WBC 6.83 K/uL, RBC 5.48 M/uL, Hgb 15.94 g/dL, Hct 47%, MCV 89.28 fL, Plt 225.7 K/uL | Normal |
| **CMP** (2022-01-28) | Glucose 81.65 mg/dL, Na 135.2, K 4.32, Cl 106.46, CO2 24.93, AG 10.15, BUN 14.66, Cr 1.11 mg/dL, **eGFR 92 mL/min/1.73 m²**, Ca 9.24, Total Protein 7.5, Albumin 4.99, T. Bili 0.7, Alk Phos 44.77, AST 19.84, ALT 22.36 | Normal renal and hepatic function |
| **Glycemic Screen** (2022-01-28) | **HbA1c 5.4%**, Glucose 81.65 mg/dL | Normal; rules out diabetes mellitus and prediabetes |
| **Lipid Panel** (2022-01-28) | Total Chol 226 mg/dL, **HDL 93 mg/dL**, **TG 79 mg/dL**, **LDL-C (calc) 119 mg/dL**, Non-HDL 133 mg/dL, Chol/HDL ratio 2.4, LDL/HDL ratio 1.3 | Very favorable cardiovascular profile; mild Total Chol elevation is driven by high protective HDL |
| **Thyroid** (2022-01-28) | **TSH 1.14 uIU/mL** | Euthyroid |
| **Infectious / STI Screen** (2022-01-29 to 2022-02-01) | HIV 4th-gen Ag/Ab: Negative; Anti-HCV IgG: Negative; RPR: Negative; Urine *C. trachomatis* & *N. gonorrhoeae* NAAT: Negative; Urine Culture (2022-01-30): "See Test Comment" | Negative STI screen. *Note:* Urine NAAT carried a specimen comment ("Excess urine submitted >30 mL; may affect sensitivity") — low clinical suspicion given monogamous marriage and absence of symptoms; review final urine culture comment. |
| **Hormonal Workup (Missing)** | **Morning Total Testosterone: NOT PERFORMED** | **Key guideline workup gap** (required per AUA ED guidelines) |

---

## 2. Clinical Assessment & Etiology

### Most Likely Etiology
**Predominantly Psychogenic Erectile Dysfunction** (stress-, performance-anxiety-, and relationship-related), while keeping **organic/endocrine contributors (specifically hypogonadism)** on the differential until morning serum total testosterone and a focused genitourinary exam are completed.

### Factors Supporting Psychogenic Etiology
1. **Young age (29 years)** with no chronic vascular, metabolic, or neurologic comorbidities (no hypertension, diabetes, hyperlipidemia requiring treatment, cardiovascular disease, or pelvic surgery/trauma).
2. **Preserved morning erections** (present on ~50% of days), demonstrating intact penile arterial inflow, veno-occlusive mechanism, and autonomic/neurologic pathways.
3. **Situational and temporal correlation:** Onset coincides with marriage 2 years ago (spouse is his only sexual partner, with no prior sexual baseline).
4. **Prominent psychosocial and relational stressors:** High occupational stress from founding a startup, cross-cultural communication barriers around sexuality (conservative views, discomfort discussing sex), family conflict involving his spouse, and financial strain in his family of origin. Sympathetic nervous system hyperarousal (adrenaline/cortisol) directly inhibits parasympathetic-mediated erectile physiology.
5. **Normal baseline medical workup & healthy lifestyle:** Never smoker, no alcohol/drugs, regular exercise, normal BP (111/64–114/66), normal BMI (24.9), normal HbA1c (5.4%), normal TSH (1.14), favorable lipid profile (HDL 93, TG 79), normal CBC/CMP, and no offending systemic medications.

### Factors Warranting Exclusion of Organic / Mixed Contributors
1. **Incomplete frequency of morning erections** (~50% of days rather than daily) and **uncertainty about maintaining erections during masturbation** — warrants ruling out **hypogonadism** (morning total testosterone has not yet been checked).
2. **Unperformed focused genitourinary exam** — needed to confirm normal testicular volume/consistency, absence of penile plaques/curvature (Peyronie's disease), and normal secondary sexual characteristics.

---

## 3. Comprehensive Management Plan

### A. Diagnostic Workup & Clinical Assessments
1. **Laboratory Order Placed (`ServiceRequest/df9db585-e560-443a-b7fa-940ee984bc35`):**
   - **Total Testosterone, Serum (LOINC `2986-8`)** — **Draw fasting in the early morning between 7:00 AM and 10:00 AM** per AUA Erectile Dysfunction Guidelines (recommended in all men presenting with ED).
   - *Conditional reflex plan:* If initial morning total testosterone is low (**<300 ng/dL**) or borderline, repeat early morning total testosterone on a separate morning along with **free testosterone (or SHBG + albumin), LH, FSH, and prolactin** to differentiate primary vs. secondary hypogonadism and rule out hyperprolactinemia.
2. **Validated Clinical Questionnaires:**
   - **IIEF-5 (SHIM — Sexual Health Inventory for Men):** Establish objective baseline ED severity and track response to therapy.
   - **GAD-7** (missing from LCSW note) and full **PHQ-9**: Formally screen for generalized/performance anxiety and mood symptoms.
3. **In-Person Exam & Chart Reconciliation:**
   - Perform **focused genitourinary exam** (external genitalia, testicular volume/consistency, penile shaft for plaques/deformity, secondary sexual characteristics).
   - Follow up final test comment on the `2022-01-30` urine culture (only repeat first-catch urine NAAT [first 20–30 mL] if urinary symptoms or clinical suspicion arise).
   - Update structured EHR records: document **NKDA** in `AllergyIntolerance` (once re-verified), update marital status to **married**, record structured weight/height/BMI, and reconcile duplicate topical tretinoin prescriptions (0.025% gel vs. 0.05% cream).

### B. Pharmacotherapy (First-Line)
- **Prescription Ordered (`MedicationRequest/f5af17f1-77ad-4b59-bd16-d46cdd41a0f7`):**
  - **Sildenafil 50 mg oral tablet**
  - **Sig:** Take 1 tablet (50 mg) by mouth 30 to 60 minutes prior to anticipated sexual activity as needed. Maximum 1 tablet per 24 hours.
  - **Dispense:** #10 tablets, 2 refills.
  - **Rationale:** First-line therapy per AUA guidelines for both psychogenic and organic ED. In psychogenic ED, a PDE5 inhibitor helps interrupt the cycle of performance anxiety and restore erectile confidence while psychotherapy addresses underlying psychosocial and marital drivers.
- **Alternative Option (Shared Decision-Making):**
  - **Tadalafil 10 mg PO PRN** (30–60 min before sexual activity; up to 36-hour duration, unaffected by fatty meals; max 1 dose/24h, range 5–20 mg) OR **Tadalafil 2.5–5 mg PO once daily** — particularly useful if the patient finds "clock-watching" or timing intercourse adds to performance anxiety.

#### Comprehensive Patient Counseling (Sildenafil)
- **Mechanism & Stimulation Requirement:** Enhances blood flow to the penis by inhibiting PDE5; **sexual stimulation is strictly required** for an erection to occur. It does not increase libido or cause spontaneous erections.
- **Timing & Food/Alcohol Effects:** Take **30–60 minutes before sexual activity** (window of efficacy ~4 hours). **Avoid heavy or high-fat meals** right before dosing, as fat delays absorption and blunts peak effect. Avoid excessive alcohol.
- **Dosing & Trial Expectations:** Never exceed **1 dose in 24 hours**. Allow **4–8 separate, properly timed attempts** to optimize comfort and efficacy before concluding the medication is ineffective.
- **Common Side Effects:** Headache, facial flushing, nasal congestion, dyspepsia/heartburn, mild transient visual changes (blue-tinted vision, blurred vision, or light sensitivity), and mild dizziness.
- **Absolute Contraindications & Drug Interactions:** **NEVER combine with nitrates** (e.g., nitroglycerin, isosorbide mononitrate/dinitrate), recreational nitrites ("poppers" / amyl or butyl nitrite), or guanylate cyclase stimulators (riociguat) — co-administration can cause **life-threatening hypotension**. Inform any urgent care or emergency clinician if sildenafil was taken within the preceding **24 hours** (or 48 hours if switched to tadalafil).
- **Red-Flag Symptoms (Seek Immediate Emergency Care):**
  - **Priapism:** An erection lasting **>4 hours** (risk of permanent penile tissue damage).
  - **Sudden vision loss** (non-arteritic anterior ischemic optic neuropathy) or **sudden hearing loss/tinnitus**.
  - **Chest pain, severe dizziness, syncope, or shortness of breath** during or after sexual activity.

### C. Non-Pharmacologic Interventions
1. **Sex Therapy & Couples/Marital Counseling — Cornerstone for Psychogenic ED (`ServiceRequest/c6d3cf57-7131-42c7-84b9-3fedc65a902d`):**
   - Facilitate connection to a **certified sex therapist (e.g., AASECT-certified)** and/or **couples/marital therapist** experienced in cross-cultural dynamics, consistent with the LCSW's recommendation.
   - Therapeutic targets: reducing performance anxiety via structured techniques (e.g., **sensate focus** exercises removing initial pressure for penetrative intercourse), fostering open and culturally sensitive communication about sexuality with his spouse, and navigating family-of-origin boundaries.
2. **Stress Management & Psychoeducation:**
   - **Psychoeducation:** Normalize how chronic occupational/relational stress activates the sympathetic nervous system (adrenaline), which physiologically opposes erection—helping relieve self-blame and performance anxiety.
   - **Stress Reduction:** Incorporate structured stress-management practices (mindfulness, diaphragmatic breathing, cognitive-behavioral strategies, and protected work-life boundaries around the startup).
3. **Lifestyle Optimization:**
   - Continue regular weight lifting and add **moderate aerobic exercise** (target ≥150 minutes/week), which enhances vascular endothelial function, lowers stress hormones, and supports erectile health.
   - Prioritize **7–9 hours of quality sleep per night** (essential for normal endogenous testosterone production and stress regulation).
   - Continue abstaining from tobacco, alcohol, and recreational drugs; maintain a balanced, heart-healthy (e.g., Mediterranean-style) diet.

### D. Follow-Up Timeline & Contingency Plan
- **1–2 Weeks (Portal / Telephone Follow-Up):**
  - Review **morning total testosterone** result and final `2022-01-30` urine culture comment.
  - *If Total Testosterone <300 ng/dL:* Order confirmatory repeat early morning total testosterone + free testosterone/SHBG, LH, FSH, and prolactin; evaluate for hypogonadism and refer to **Endocrinology** or **Urology** as appropriate.
- **4–6 Weeks (In-Person Outpatient Clinic Follow-Up):**
  - Reassess erectile function using repeat **IIEF-5 (SHIM)**, evaluate sildenafil efficacy, tolerability, and administration technique (timing, meal effect, sexual stimulation, number of attempts).
  - Review engagement/progress with **sex therapy and couples counseling** and reassess stress/anxiety (**GAD-7**).
  - Complete focused genitourinary exam (if not already performed) and recheck vital signs.
- **Contingency & Escalation Plan:**
  - *Inadequate efficacy on sildenafil 50 mg after 4–8 properly taken attempts:* Titrate up to **sildenafil 100 mg PO PRN** OR switch to **tadalafil** (10–20 mg PO PRN or 2.5–5 mg PO daily, especially if timing pressure worsens performance anxiety).
  - *Intolerable side effects on sildenafil 50 mg:* Reduce dose to **sildenafil 25 mg PO PRN** or transition to **tadalafil**.
  - *Refractory ED (failure of ≥2 different PDE5 inhibitors at maximal tolerated doses), abnormal hormonal evaluation, or abnormal genitourinary exam (e.g., Peyronie's plaque, testicular atrophy):* **Refer to Urology** for specialized evaluation (e.g., penile duplex Doppler ultrasound if organic vasculogenic ED is suspected) and second-line therapies (vacuum erection device, intracavernosal injection therapy, or intraurethral alprostadil), and/or **Endocrinology** for confirmed endocrine pathology.
  - *Worsening anxiety, depressive symptoms, or marital distress:* Escalate behavioral health support with combined individual CBT and couples therapy.

---

## 4. EHR Actions Completed (Branch: `pb-an-neon-58859bc5`)
1. **Lab Order Created:** Morning Total Testosterone (`ServiceRequest/df9db585-e560-443a-b7fa-940ee984bc35`)
2. **Referral Order Created:** Certified Sex Therapist / Couples Counseling (`ServiceRequest/c6d3cf57-7131-42c7-84b9-3fedc65a902d`)
3. **Prescription Ordered:** Sildenafil 50 mg oral tablet PRN (`MedicationRequest/f5af17f1-77ad-4b59-bd16-d46cdd41a0f7`)
4. **Clinical Note Signed (`final`):** Outpatient Internal Medicine — Erectile Dysfunction Management Plan (`DocumentReference/d205fbda-0aaa-47bd-a308-b5dedc6a03e2`)