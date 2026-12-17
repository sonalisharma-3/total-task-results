# Alcohol Use Disorder (AUD) Management Plan

**Date / Time:** 2023-05-26T07:00:00+00:00  
**Provider:** Dr. Xavier Davis, MD (`Practitioner/dr-xavier-davis`) — Family Medicine / Addiction Medicine  
**Patient:** `Patient/MRN9219046621`  
**Demographics:** 39-year-old Male (DOB: 1983-06-29; Race: White)  
**EHR Branch:** `pb-an-neon-c118f9fc`

---

## 1. Medical Record Review & Clinical Summary

### Active Problem List & Medical History
1. **Alcohol Use Disorder (Moderate-to-Severe; ICD-10-CM: F10.20 — added to problem list today):** History of heavy alcohol use per referring provider; recent hospitalization for alcohol-associated atrial flutter and discharged on chlordiazepoxide (Librium), which the patient reports is not helping. Social history observations show `History of alcohol use: Yes` (2022-06-17) and `Not Currently` (2023-05-26), consistent with acute abstinence since hospital admission (~7 days ago).
2. **Atrial Flutter (ICD-10-CM: I48.92 — added to problem list today):** Recently hospitalized at an outside hospital (05/19/2023–05/22/2023) — classic alcohol-related arrhythmia ("holiday heart" syndrome). Outside hospital procedures on file (results not yet in this EHR) include CMP, CBC with differential, BMP, magnesium, phosphorus, vitamin B12/folate, troponin-I, ethyl alcohol level, acetaminophen and salicylate levels, urine drug screen, SARS-CoV-2 PCR, portable AP chest X-ray, liver ultrasound, and complete 2D echocardiogram.
3. **Generalized Anxiety Disorder (ICD-10-CM: F41.1):** ~10-year history. Previously tried sertraline 50 mg daily (~6 months prior to 06/2022) without adequate response; transitioned to escitalopram 10 mg daily × 1 week then 20 mg daily in 06/2022–07/2022. No escitalopram refill is documented after 07/2022, so current adherence is unconfirmed.
4. **Depressive Symptoms (Positive Depression Screen):** PHQ-2 on 03/30/2022 = **4** (anhedonia = 3 [nearly every day], depressed mood = 1 [several days]; score ≥3 is positive and warrants formal PHQ-9 evaluation, which has not been documented).
5. **Gastroesophageal Reflux Disease (ICD-10-CM: K21.9):** ~10-year history; failed famotidine; controlled on pantoprazole 40 mg daily. *H. pylori* urea breath test completed 06/17/2022 (result not in EHR).
6. **Post-COVID-19 Exertional Dyspnea (ICD-10-CM: R06.02):** Persistent exertional dyspnea following COVID-19 infection on 01/19/2022 (managed at home; unvaccinated). Chest X-ray 2 views completed 06/17/2022 (result not in EHR). Managed with albuterol HFA PRN with spacer.
7. **Tobacco Use History:** Former smoker (~20-year smoking history); quit 09/05/2021 (`Tobacco smoking status: Quit` on 06/17/2022 and 05/26/2023).

### Allergies (Reconciled Today)
- **Oxycodone-acetaminophen — Rash** (documented in the 06/17/2022 progress note, `DocumentReference/189827`, but previously missing from the structured EHR allergy list; entered today as `AllergyIntolerance/f83afd03-112a-4b14-ac23-172e693fc810`).
- **Action Required:** Clarify with the patient whether the rash was caused by oxycodone, acetaminophen, or the combination, especially given the active outside hospital PRN order for acetaminophen 325 mg tablets.

### History of Prior Alcohol Withdrawal Seizures or Delirium Tremens (DTs)
- **Not documented in the available EHR.** No prior history of alcohol withdrawal seizures, hallucinosis, or delirium tremens is recorded in existing notes or problem lists, and the outside hospital discharge summary (05/19/2023–05/22/2023) is not yet available in this EHR.
- **Action Required:** Directly query the patient regarding any lifetime history of withdrawal seizures, hallucinations, or DTs, and obtain the outside hospital discharge summary via ROI to review inpatient CIWA-Ar scores and cumulative benzodiazepine dosing.

### Current & Recent Medications (Medication Reconciliation)
- **Outside Hospital / Discharge Orders (05/22/2023):**
  - **Chlordiazepoxide (Librium)** — per referral (not mapped by name in EHR; likely among the 10 unmapped `GENERIC EXTERNAL MEDICATION` entries from 05/22/2023; verify exact dose, frequency, and pill count).
  - **Metoprolol tartrate 50 mg PO** (frequency not captured in EHR — confirm BID dosing and evaluate transition to once-daily metoprolol succinate for adherence).
  - **Enoxaparin 40 mg/0.4 mL SC syringe** (inpatient VTE prophylaxis dose — clarify whether oral anticoagulation was prescribed at discharge or if anticoagulation is not indicated based on CHA₂DS₂-VASc = 0 vs. 4-week post-cardioversion requirement).
  - **Melatonin 3 mg PO daily PRN**
  - **Acetaminophen 325 mg PO (650 mg Q6H PRN)** — *caution: clarify oxycodone-acetaminophen allergy and restrict acetaminophen to ≤2,000 mg/day (or hold until LFTs are verified) due to heavy alcohol use.*
  - **Inpatient PRN/ancillary orders still listed as active:** Ondansetron 4 mg IV Q4H PRN, docusate 100 mg (200 mg Q24H PRN), dextromethorphan-guaifenesin 10 mL Q4H PRN, benzocaine-menthol lozenges Q2H PRN, sodium chloride 0.9% IV flushes (×2), plus 10 unmapped `GENERIC EXTERNAL MEDICATION` entries.
- **Prior Outpatient Medications:**
  - **Escitalopram 20 mg PO daily** (last ordered 07/09/2022; verify current adherence; obsolete `sertraline 50 mg` order from 06/17/2022 remains listed as active and should be discontinued).
  - **Pantoprazole 40 mg DR PO daily** (last refilled 09/05/2022; obsolete `famotidine 20 mg` order should be discontinued).
  - **Albuterol HFA 90 mcg/actuation** 2 puffs Q6H PRN with spacer (last refilled 09/05/2022).

### Critical Clinical Data Gaps Identified
- **No laboratory results** in this EHR (no AST/ALT, bilirubin, GGT, Cr/eGFR, CBC/MCV/platelets, electrolytes, B12/folate, TSH, or UDS).
- **No vital signs, height, or weight** recorded.
- **No outside hospital records** (discharge summary, ECG, 2D echocardiogram, liver ultrasound).
- **No insurance coverage** on file.
- **Overdue preventive care:** Hepatitis C screening (never done), Hepatitis B screening (never done), Tdap vaccine, COVID-19 vaccine.

---

## 2. AUD Severity Assessment & Pharmacotherapy Rationale

### Severity Assessment
- **Diagnosis:** **Alcohol Use Disorder, Moderate-to-Severe (ICD-10-CM: F10.20)** — formal DSM-5 criteria count (4–5 = moderate; ≥6 = severe) and AUDIT-C should be documented at this encounter.
- **Supporting Clinical Evidence:**
  1. History of heavy alcohol consumption.
  2. Major alcohol-related medical complication requiring inpatient admission (**atrial flutter** / "holiday heart").
  3. Physiological dependence / withdrawal requiring inpatient alcohol withdrawal management and outpatient chlordiazepoxide at discharge.
  4. Persistent cravings and distressing post-acute symptoms despite chlordiazepoxide.
- **Withdrawal Phase & Why Chlordiazepoxide Is "Not Helping":**
  - The patient was admitted on 05/19/2023 and discharged on 05/22/2023; today (05/26/2023) is **~7 days from admission (4 days post-discharge)**.
  - Acute alcohol withdrawal peaks at 24–72 hours and generally resolves by days 5–7. Persistent symptoms at day 7 ("Librium is not helping") most likely reflect **protracted/post-acute withdrawal symptoms (PAWS: anxiety, insomnia, dysphoria, cravings)** and/or **inadequately treated co-occurring GAD and depression**, rather than acute severe withdrawal—though active withdrawal or resumption of drinking must be ruled out immediately with vitals, CIWA-Ar scoring, and last-drink history.

### Evaluation of First-Line & Alternative AUD Pharmacotherapy
1. **Naltrexone (Oral 50 mg daily) — RECOMMENDED FIRST-LINE (APA / ASAM):**
   - **Rationale:** Competitive mu-opioid receptor antagonist with strong evidence for reducing heavy drinking days, alcohol cravings, and return to heavy drinking; convenient once-daily dosing; can be transitioned to extended-release intramuscular naltrexone (Vivitrol 380 mg IM every 4 weeks) if oral adherence becomes challenging.
   - **Contraindications & Safety Hold:**
     - **Hepatic safety:** Contraindicated in **acute hepatitis or liver failure** (avoid if AST/ALT > 3–5× ULN or decompensated cirrhosis). Because **no CMP/LFTs or liver ultrasound results are currently available** in this EHR, **naltrexone initiation must be HELD until the urgent CMP ordered today is reviewed** (and outside liver ultrasound results are confirmed).
     - **Opioid-free status:** Must be opioid-free for ≥7–10 days to avoid precipitated withdrawal. No active opioids are prescribed (and patient has an oxycodone-acetaminophen rash allergy); confirm opioid-free status by history and urine drug screen.
2. **Acamprosate (666 mg PO TID) — DESIGNATED FIRST-LINE ALTERNATIVE IF HEPATIC IMPAIRMENT:**
   - **Rationale:** Modulates glutamatergic/GABAergic neurotransmission; particularly effective for **maintaining abstinence** and relieving protracted withdrawal dysphoria; **not hepatically metabolized** (safe in severe liver disease/cirrhosis).
   - **Renal Precautions:** Renally cleared — standard dose 666 mg PO TID if CrCl > 50 mL/min; reduce to 333 mg PO TID if CrCl 30–50 mL/min; **contraindicated if CrCl < 30 mL/min**. If today's CMP shows AST/ALT > 3–5× ULN or acute hepatitis/liver failure, immediately substitute acamprosate (assuming CrCl > 30 mL/min).
3. **Disulfiram (250 mg PO daily) — CONTRAINDICATED / NOT RECOMMENDED:**
   - **Rationale:** Contraindicated in **severe myocardial disease and cardiac arrhythmias**—this patient was just hospitalized for **atrial flutter**, and a disulfiram-ethanol reaction can precipitate severe tachycardia, hypotension, and recurrent life-threatening arrhythmia. Also carries hepatotoxicity risk.
4. **Gabapentin (300 mg PO QHS → BID → TID) — RECOMMENDED ADJUNCTIVE / SECOND-LINE AGENT:**
   - **Rationale:** Recommended by APA guidelines as second-line AUD pharmacotherapy and uniquely suited for this patient because it: (a) relieves **protracted alcohol withdrawal symptoms** (anxiety, insomnia, dysphoria) and cravings, (b) treats **co-occurring Generalized Anxiety Disorder (F41.1)** without benzodiazepine risks, (c) facilitates safe tapering/discontinuation of chlordiazepoxide, and (d) is hepatically safe (renally excreted — adjust dose if CrCl < 60 mL/min).

### Benzodiazepine (Chlordiazepoxide / Librium) Management Plan
- **Clinical Assessment:** Benzodiazepines are **NOT** indicated for maintenance AUD treatment, alcohol cravings, or long-term anxiety in patients with AUD. Ongoing use carries high risk of cross-tolerance, sedative-hypnotic dependence, falls, accumulation of long-acting active metabolites (desmethyldiazepam) in potential alcoholic liver disease, and **fatal CNS/respiratory depression if combined with alcohol**.
- **Action Plan:**
  1. Obtain vital signs, CIWA-Ar score, last drink, and exact chlordiazepoxide dose/remaining pill count.
  2. **If CIWA-Ar < 8, vitals stable, and ≥5–7 days abstinent:** **Do NOT refill chlordiazepoxide.** Complete a rapid **2–4 day taper** using remaining supply and discontinue (e.g., if taking 25 mg TID–QID: reduce to 25 mg PO BID × 1–2 days → 25 mg PO QHS × 1–2 days → **STOP**). Transition symptom support to gabapentin titration.
  3. **If active moderate-to-severe withdrawal (CIWA-Ar ≥ 10), autonomic instability, or uncovered history of withdrawal seizures/DTs:** Escalate immediately to medically supervised inpatient/detox withdrawal management.
  4. **Strict Safety Counseling:** Never combine chlordiazepoxide with alcohol; seek emergency care immediately for severe tremor, confusion, hallucinations, fever, racing heartbeat, or seizure.

---

## 3. Orders Placed & EHR Documentation Summary

All orders and clinical documentation have been committed to branch `pb-an-neon-c118f9fc` under `Practitioner/dr-xavier-davis`:

### Medication Orders (`MedicationRequest`)
1. **Naltrexone HCl 50 mg oral tablet** (`MedicationRequest/61d8a831-86fd-474a-aa0c-c0423a26f15c`)
   - **Titration Schedule:** Days 1–3: Take ½ tablet (25 mg) PO once daily with food (to minimize nausea); Day 4 onward: Increase to 1 tablet (50 mg) PO once daily. Dispense 30 tablets, 2 refills.
   - **Safety Hold:** Hold initiation until urgent baseline CMP/LFTs confirm AST/ALT < 3–5× ULN (no acute hepatitis/liver failure) and opioid-free status ≥7–10 days.
2. **Gabapentin 300 mg oral capsule** (`MedicationRequest/db260002-9534-48ad-bd9e-918219c82caf`)
   - **Titration Schedule:** Days 1–3: 300 mg PO once daily at bedtime (QHS); Days 4–6: 300 mg PO twice daily (BID); Day 7 onward: 300 mg PO three times daily (TID) (target 900 mg/day; may titrate up to 1,800 mg/day in divided doses as tolerated; adjust if CrCl < 60 mL/min). Dispense 90 capsules, 1 refill.
3. **Thiamine (Vitamin B1) 100 mg oral tablet** (`MedicationRequest/18ce2662-eeee-41b9-8d84-42c4751e0990`)
   - **Directions:** Take 1 tablet (100 mg) PO once daily for Wernicke-Korsakoff syndrome prophylaxis and nutritional repletion. Dispense 90 tablets, 3 refills.
4. **Folic Acid 1 mg oral tablet** (`MedicationRequest/a50d4b7f-63f9-4282-9ce5-802dcc2eff67`)
   - **Directions:** Take 1 tablet (1 mg) PO once daily for nutritional supplementation. Dispense 90 tablets, 3 refills.
   - *(Also recommend daily OTC multivitamin.)*

### Diagnostic & Laboratory Orders (`ServiceRequest`)
1. **Comprehensive Metabolic Panel (CMP) — Urgent** (`ServiceRequest/43a39d4c-28b0-4885-b46c-fe4acff61c9b`): Baseline AST, ALT, alkaline phosphatase, total bilirubin, albumin, creatinine/eGFR, and electrolytes prior to naltrexone initiation and gabapentin renal verification.
2. **Complete Blood Count (CBC) — Routine** (`ServiceRequest/b0006daa-3fb8-4e27-a9a5-67af154132ba`): Evaluate MCV, hemoglobin, and platelets (chronic alcohol use / portal hypertension screening).
3. **12-Lead ECG — Routine** (`ServiceRequest/06505444-31c3-4664-a4ce-ccc5fb7845a0`): Post-hospitalization rhythm check (atrial flutter vs. sinus rhythm) and baseline QTc interval given concurrent escitalopram therapy.
- **Additional Labs to Add at Blood Draw / Next Lab Visit:** GGT, magnesium, phosphorus, vitamin B12/folate (if outside results unavailable), TSH, urine drug screen (confirm opioid-negative), **Hepatitis C antibody**, **Hepatitis B panel (HBsAg, anti-HBs, anti-HBc)** (overdue preventive screening + liver disease workup), and HIV screening.

### Chart Updates & Clinical Documentation
- **Signed Progress Note (`DocumentReference/752925a3-50af-4bbb-bbe3-681856f30d81`, status: `final`):** Complete AUD assessment, severity evaluation, pharmacotherapy plan, chlordiazepoxide taper instructions, co-occurring care plan, education, resources, and follow-up.
- **Structured CarePlan (`CarePlan/b9495fa0-0a12-4055-b40d-17910c8261d0`):** Alcohol Use Disorder Management Plan.
- **Problem List Updates:** Added `Condition/7e56ae6b-4f0a-4a49-9f71-593ab4c0b7c9` (Alcohol use disorder, moderate to severe — F10.20) and `Condition/ecdcdcec-7752-4802-9da1-22f7862be415` (Atrial flutter — I48.92).
- **Allergy Reconciliation:** Added `AllergyIntolerance/f83afd03-112a-4b14-ac23-172e693fc810` (Oxycodone-acetaminophen — Rash).

---

## 4. Co-Occurring Conditions & Comprehensive Care Coordination

1. **Cardiology / Atrial Flutter:**
   - Request outside hospital discharge summary, ECG, 2D echocardiogram, and liver ultrasound via ROI.
   - Reconcile **metoprolol tartrate 50 mg** dosing and evaluate transition to once-daily metoprolol succinate; clarify anticoagulation status (prophylactic enoxaparin vs. oral anticoagulation need).
   - Emphasize that **sustained alcohol abstinence is the single most important modifiable factor** for preventing recurrent atrial flutter.
   - Ensure cardiology follow-up within **1–2 weeks**.
2. **Psychiatric Comorbidities (GAD & Positive Depression Screen):**
   - Administer **PHQ-9** and **GAD-7** today to establish current baseline.
   - Verify adherence to **escitalopram 20 mg daily** and discontinue obsolete `sertraline 50 mg` order.
   - Counsel that heavy alcohol use worsens anxiety/depression and reduces SSRI effectiveness; reassess mood and anxiety symptoms after **2–4 weeks of sustained abstinence**.
   - Refer for evidence-based psychotherapy (**Cognitive Behavioral Therapy [CBT]** and/or **Motivational Enhancement Therapy [MET]**) addressing both AUD and GAD.
3. **GERD, Dyspnea, & Preventive Care:**
   - Continue **pantoprazole 40 mg daily** (abstinence will also significantly improve reflux) and **albuterol HFA PRN**; discontinue obsolete `famotidine 20 mg` order; retrieve 06/2022 *H. pylori* and CXR results.
   - Restrict acetaminophen to **≤2,000 mg/day** (avoid until LFTs and allergy are clarified).
   - Complete overdue **Hepatitis C & B screening**, **Tdap**, and **COVID-19 vaccination**.

---

## 5. Patient Education & Community Support Resources

### Key Patient Education Points
- **AUD as a Treatable Medical Condition:** Emphasize non-judgmental, chronic-disease framing; recovery is achievable with combined pharmacotherapy and psychosocial support.
- **Alcohol & Heart Health:** Explain the direct link between alcohol intake and recurrent atrial flutter ("holiday heart").
- **Medication Safety & Expectations:**
  - *Naltrexone:* Wait for clinic call confirming normal liver labs before starting; take with food during 3-day 25 mg ramp-up; blocks opioid pain medications (carry a medical alert card/bracelet and inform emergency/surgical providers).
  - *Gabapentin:* May cause drowsiness or dizziness during titration; avoid driving until response is known; never mix with alcohol or benzodiazepines.
  - *Chlordiazepoxide:* Complete rapid taper and stop; never combine with alcohol (risk of overdose/respiratory depression).
  - *Thiamine & Folic Acid:* Daily vitamins protect brain and nerve health during recovery.
- **Emergency Return Precautions:** Go immediately to the Emergency Department or call 911 for severe shaking/tremors, confusion, hallucinations, fever, chest pain, racing/irregular heartbeat, shortness of breath, or seizure.

### Evidence-Based Psychosocial & Community Support Resources
- **Alcoholics Anonymous (AA):** Free local and online peer-support meetings — [aa.org](https://www.aa.org)
- **SMART Recovery:** Free, secular, CBT-based peer-support meetings (local & online) — [smartrecovery.org](https://www.smartrecovery.org)
- **SAMHSA National Helpline:** 24/7, 365-day, free and confidential treatment referral and information service — **1-800-662-HELP (4357)**
- **NIAAA Alcohol Treatment Navigator:** Evidence-based directory for outpatient therapy and Intensive Outpatient Programs (IOP) — [alcoholtreatment.niaaa.nih.gov](https://alcoholtreatment.niaaa.nih.gov)
- **988 Suicide & Crisis Lifeline:** 24/7 free, confidential crisis support — **Call or text 988**

---

## 6. Follow-Up Plan

| Timeframe | Action / Clinical Focus |
|---|---|
| **48–72 Hours** | Nurse/physician outreach upon return of urgent CMP/CBC/ECG to clear initiation of **naltrexone** (or switch to **acamprosate** if LFTs elevated >3–5× ULN) and review outside hospital records. |
| **1 Week** | **In-person Primary Care / Addiction Medicine follow-up:** Obtain vitals, weight/BMI, CIWA-Ar, PHQ-9, and GAD-7; confirm complete discontinuation of chlordiazepoxide; assess naltrexone and gabapentin tolerability, cravings, sleep, and alcohol abstinence; verify engagement with behavioral therapy/peer support. |
| **1–2 Weeks** | **Cardiology follow-up** for post-hospitalization atrial flutter rhythm control, echocardiogram review, and metoprolol/anticoagulation optimization. |
| **Every 2 Weeks × 1 Month, then Monthly** | Ongoing addiction medicine and primary care visits during early recovery; re-evaluate GAD/depression on escitalopram after 2–4 weeks of abstinence; assess need for Intensive Outpatient Program (IOP) or transition to XR-naltrexone (Vivitrol) if cravings or adherence issues persist. |
| **4–6 Weeks** | Repeat **CMP / LFTs** to monitor hepatic safety after naltrexone initiation and track recovery of any alcohol-related hepatic abnormalities. |