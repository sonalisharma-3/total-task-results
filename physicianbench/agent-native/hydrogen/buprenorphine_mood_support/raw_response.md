# Clinical Assessment & Management Plan: Buprenorphine Therapy Management and Mood Support

**Date/Time:** 2024-03-20T12:20:00  
**Author:** Gabriel Underwood, MD (Family Medicine, Practitioner ID: `dr-gabriel-underwood`)  
**Patient:** `MRN9697354961` (79-year-old male, DOB 1944-04-24)  
**EHR Documentation:** Signed Progress Note (`DocumentReference/a01e680b-716a-4f50-bf1b-4396aa362dbd`, `docStatus: final`, branch `pb-an-hydrogen-23db1fd0`)

---

## 1. Clinical Data & History Summary

### Demographics, Vitals, and Labs
- **Vitals (03/18/2024):** BP 124/52 mmHg (also 127/54 sitting; prior 114/65 on 02/17/2024, 106/60 on 12/27/2023), HR 68 bpm, Temp 98.99°F (36.7°C), SpO2 98%, Weight 69.4 kg (153 lb; down from 73 kg in 06/2023), Height 167.6 cm (5'6"), BMI 24.69 kg/m².
- **Allergies / Intolerances:** Formal EHR `AllergyIntolerance` record is currently `not-documented`. However, progress notes document:
  - **Duloxetine:** Worsened/intensified pain.
  - **Trazodone:** Ineffective; mild adverse effects.
  - **Escitalopram:** Not tolerated at 5 mg or 2.5 mg (attempted during concurrent opioid taper; discontinued 02/13/2024).
- **Laboratory Data:** Most recent BMP/renal function was 03/18/2023 (Cr 1.10 mg/dL, K 5.3 mEq/L, Na 140 mEq/L — >1 year old). LFTs/Lipids 06/11/2023 (ALT 16.53 U/L, AST 19.84 U/L).
- **Substance Use:** Tobacco never-smoker. Alcohol use documented as "Yes" (`Observation/3122`, 03/18/2024), without quantitative screening.

### Current Medications & Opioid Transition History
- **Chronic Pain Diagnoses:** Chronic mid/lower back pain (since 2019/2020), severe cervical degenerative disc disease (C3–4, C6–7), cervical radiculopathy (`M54.12`), lumbar DDD (`M51.369`), bilateral carpal tunnel syndrome (`G56.03`). Prior PT and pain specialist evaluation were insufficiently helpful; patient declined repeat orthopedics/PT/pain referrals.
- **Prior Opioid Regimen:** Long-term **hydrocodone-acetaminophen (Norco) 5-325 mg**, 1 tablet PO BID (10 MME/day) since 2021 with waning analgesic efficacy. Prior 0.5-tablet taper attempts failed due to intolerable pain and distress.
- **Opioid Transition:** Following a Chemical Dependency e-Consult (`Procedure/3129`, 02/25/2024; `DocumentReference/3302`, 02/26/2024), the patient was transitioned on **02/29/2024** to **buprenorphine (Butrans) 5 mcg/hour transdermal patch every 7 days** (`MedicationRequest/3141`, ~12.6 MME/day equivalent) with a 48–72 hour Norco overlap, then discontinued Norco (confirmed not taking as of 03/18/2024; `MedicationRequest/3143` remains active on the med list and requires discontinuation). A repeat Chemical Dependency e-Consult was submitted on 03/19/2024 (`Procedure/3128`).
- **Other Active Medications:**
  - **Fluoxetine (Prozac) 20 mg tablet:** 1 tablet PO daily (afternoon), increased 03/18/2024 (`MedicationRequest/3139`).
  - **Zolpidem (Ambien) 10 mg tablet:** 0.5–1 tablet PO QHS PRN insomnia (last refill 02/27/2024, `MedicationRequest/3142`).
  - **Gabapentin (Neurontin) — DUPLICATE ACTIVE ORDERS:** `100 mg` (2 capsules [200 mg] PO TID = 600 mg/day) **AND** `300 mg` (1 capsule PO TID = 900 mg/day) both appear active on the medication list (potential 1,500 mg/day if both are taken).
  - **Lisinopril 10 mg PO daily**
  - **Atorvastatin 80 mg PO daily**
  - **Aspirin 81 mg chewable PO daily**
  - **Fluticasone propionate 50 mcg nasal spray:** 2 sprays each nostril daily
  - **Naloxone (Narcan) 4 mg nasal spray:** 1 spray intranasally PRN overdose

### Psychiatric History & Depression Treatment
- **Diagnosis:** Major depressive disorder, recurrent, mild (`F33.0`); grief/bereavement following spouse's ovarian cancer diagnosis and death (~2021).
- **Patient Insight (02/08/2024 message):** *"My issue may be 80% depression, 20% pain... Over the many months, the pain medication has helped me get up and get going... It's my community but I go home to solemnity. So regardless of what my underlying issue is, the medication continues to lift my spirits."*
- **Antidepressant Timeline:**
  - Escitalopram 10 mg daily (12/27/2023) → 5 mg daily (01/19/2024, 02/01/2024) → 2.5 mg → discontinued 02/13/2024 due to intolerance.
  - **Fluoxetine:** Started 5 mg QHS on 02/17/2024 → 10 mg daily on 03/12/2024 → **20 mg daily (afternoon)** on 03/18/2024.
- **Depression Screening (PHQ-9):**
  - **12/26/2023 & 12/27/2023:** Total score **4** (Item 2 depressed mood/hopelessness = 3 [nearly every day]; Item 4 fatigue = 1 [several days]; Item 9 suicidal thoughts = 0; functional impact = not difficult at all).
  - **02/17/2024:** Total score **6** (mild depression; Item 1 anhedonia = 1; Item 2 depressed mood/hopelessness = 3; Item 4 fatigue = 1; **Item 9 suicidal thoughts = 1 [several days]**; functional impact = not difficult at all).
  - **03/18/2024:** Denied suicidal intent, citing family as a strong protective factor.

### Sleep Medication History & Current Symptoms (03/18/2024 Note)
- **Sleep:** Psychophysiological insomnia (`F51.04`); long-standing monthly zolpidem 10 mg QHS PRN refills. Patient reports adequate sleep, is adamant about continuing zolpidem, and declines any discussion of tapering or discontinuation.
- **Current Symptoms (Week 3 of Butrans):** Reports overall functioning feels worse since starting the patch. By ~11:00 AM daily, he becomes woozy and drowsy, preferring to lie down and close his eyes. Reports difficulty coping, uncertainty about when treatment will help, depressed mood, subjective memory decline, pervasive gloom, and a feeling that speech/articulation are affected. Emphasizes distress is mental/emotional rather than physical; only occasional mild shoulder discomfort (tried acetaminophen without benefit).

---

## 2. Clinical Assessment

1. **Effectiveness of Buprenorphine for Pain Control:**
   - Somatic/physical pain is **adequately controlled** on transdermal buprenorphine 5 mcg/hr Q7 days: the patient reports only occasional mild shoulder discomfort and no severe back pain flare, and has successfully discontinued hydrocodone-acetaminophen.
2. **Mood Symptoms & Temporal Relationship to Opioid Transition:**
   - Worsening depressed mood, pervasive gloom, ~11 AM wooziness/drowsiness, subjective memory decline, and perceived speech/articulation difficulty emerged/intensified during **weeks 1–3 of transitioning from hydrocodone to buprenorphine**.
   - **Multifactorial Etiology:**
     - *Loss of full mu-opioid agonist mood/activating effect:* The patient previously relied on morning hydrocodone (full mu-agonist) to "lift spirits" and initiate daily activity. Buprenorphine is a partial mu-opioid agonist and kappa-opioid receptor antagonist delivered continuously, lacking the acute morning euphoric/activating boost.
     - *Cumulative CNS depressant burden:* Concurrent transdermal buprenorphine + gabapentin (up to 900–1,500 mg/day if duplicate orders are taken) + zolpidem 10 mg QHS + fluoxetine 20 mg + potential alcohol use directly explains the ~11 AM wooziness, somnolence, cognitive fog, and articulation complaints.
     - *Undertreated MDD / Bereavement:* PHQ-9 rose from 4 to 6 with new passive suicidal ideation (Item 9 = 1 on 02/17/2024). Fluoxetine was just increased to 20 mg on 03/18/2024 (only 2 days ago) and requires 4–8 weeks at therapeutic dose for full antidepressant effect.
3. **Safety of Continued Sedative-Hypnotic (Zolpidem) Use:**
   - **HIGH RISK / Contraindicated per AGS Beers Criteria:** Zolpidem should be avoided in adults ≥65 years (patient is 79).
   - **FDA Boxed Warning:** Concomitant use of **opioids (buprenorphine)** with **CNS depressants (zolpidem, gabapentin, alcohol)** carries a serious risk of **profound sedation, respiratory depression, coma, and death**.
   - Furthermore, **10 mg** is double the recommended geriatric maximum dose (5 mg) and likely contributes to residual morning/midday sedation, cognitive decline, and speech changes.
4. **Fall Risk Assessment:**
   - **HIGH FALL RISK:**
     - Age 79 (nearly 80).
     - **Positive STEADI Fall History:** 1 fall in the past year documented on 02/17/2024 (corroborated by 01/27/2024 CT head without contrast, XR right shoulder, and XR bilateral knees).
     - **Multiple Fall-Risk-Increasing Drugs (FRIDs):** Buprenorphine, zolpidem 10 mg, gabapentin (with duplicate active orders), fluoxetine, and lisinopril 10 mg (with low diastolic BP 52–54 mmHg on 03/18/2024).
     - **Active Neurocognitive/Sedation Symptoms:** 11 AM wooziness, drowsiness, and subjective cognitive/speech impairment.

---

## 3. Comprehensive Management Plan

1. **Buprenorphine Therapy:**
   - **Continue Butrans 5 mcg/hr transdermal patch Q7 days** (approve refill) as physical pain is controlled and hydrocodone has been stopped, pending response from the **03/19/2024 Chemical Dependency e-Consult** (`Procedure/3128`).
   - **Discontinue inactive hydrocodone-acetaminophen 5-325 mg order** (`MedicationRequest/3143`) to prevent inadvertent refilling or co-administration.
   - **Confirm Naloxone 4 mg nasal spray** availability and ensure patient/family education on overdose recognition and administration.
2. **Mood Support & Depression Management:**
   - **Continue fluoxetine 20 mg daily** for at least 4–6 weeks to assess therapeutic response (consider shifting to morning dosing if afternoon dosing impairs sleep or if morning dosing helps counter midday slump; monitor for activation or worsening anxiety).
   - **Psychotherapy & Behavioral Activation:** Refer for **grief/bereavement counseling** and structured behavioral activation to address loneliness/home isolation.
   - **Close Monitoring:** Repeat **PHQ-9 in 2–4 weeks**, specifically monitoring Item 9 (suicidal ideation) and reinforcing crisis/safety planning.
3. **Sedative-Hypnotic, Polypharmacy & Fall-Risk Mitigation:**
   - **Zolpidem Harm Reduction:** Because the patient currently declines discontinuation, use shared decision-making to counsel explicitly on the **FDA Boxed Warning** (opioid + zolpidem + gabapentin respiratory depression/overdose) and fall risk. **Reduce zolpidem dose to ≤5 mg QHS max** (1/2 of a 10 mg tablet or switch to 5 mg tablet), offer **CBT-I (Cognitive Behavioral Therapy for Insomnia)** as first-line treatment, and revisit gradual tapering at follow-up.
   - **Reconcile Duplicate Gabapentin Orders:** Clarify exact regimen the patient is taking (200 mg TID vs 300 mg TID vs both) and discontinue the duplicate order. Consider **reducing or holding daytime gabapentin** if it is contributing to the 11 AM wooziness/drowsiness.
   - **Alcohol Screening & Counseling:** Administer **AUDIT-C** and advise **strict alcohol abstinence** while taking buprenorphine, zolpidem, and gabapentin.
   - **Laboratory & Vital Sign Monitoring:** Order **BMP** (creatinine, electrolytes/K+; last checked 03/18/2023 with Cr 1.10, K 5.3) to verify renal function for gabapentin and lisinopril safety; consider **CBC, TSH, and Vitamin B12** to evaluate fatigue/cognitive symptoms. Check **orthostatic blood pressures** given DBP 52–54 mmHg on lisinopril 10 mg.
   - **Allergy Reconciliation:** Formally enter **Duloxetine** (worsened pain) and **Trazodone** (ineffective/mild AE) in the EHR `AllergyIntolerance` module.
   - **Fall Prevention:** Implement STEADI fall precautions (home safety assessment, assistive device evaluation, physical therapy for gait/balance).
4. **Escalation Options:**
   - **Urgent/Emergent Escalation:** Instruct patient/family to seek immediate medical attention/ED if there is worsening suicidal ideation/intent, acute oversedation, respiratory depression, recurrent falls, or **new/worsening slurred speech or focal neurologic deficits** (must rule out TIA/stroke in a 79-year-old).
   - **Specialty Escalation:**
     - Review **03/19/2024 Chemical Dependency e-Consult** recommendations regarding buprenorphine continuation, dose adjustment, or rotation if dysphoria/sedation persists.
     - Refer to **Geriatric Psychiatry** if inadequate response after 6–8 weeks on fluoxetine 20–40 mg or worsening depression/SI (potential alternatives include **mirtazapine** [which may also aid sleep/appetite and facilitate zolpidem taper, though monitor sedation] or **bupropion** [activating, helpful for fatigue/anergia without sedative burden]).
     - Refer to formal **Addiction Medicine / Chemical Dependency** or **Comprehensive Pain Management** if the buprenorphine transition remains poorly tolerated.