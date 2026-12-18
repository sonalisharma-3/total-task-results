# Buprenorphine-Naloxone Initiation and Chronic Opioid Transition Treatment Plan

**Date/Time:** 2022-09-25T07:00:00+00:00  
**Provider:** Dr. Teresa Adams, MD (`Practitioner/dr-teresa-adams`), Outpatient Primary Care Clinic  
**Patient:** Patient MRN4522690020 | 67-year-old Female | DOB: 1955-03-25  
**Primary Indications:** Opioid Use Disorder (`ICD-10-CM: F11.90`); Chronic Pain Syndrome (`ICD-10-CM: G89.4`), Chronic Right Knee Pain / Osteoarthritis (`M25.561`, `M17.11`)

---

## 1. Clinical Assessment, Opioid History & Clinical Context

### Demographics & Latest Vitals (09/19/2022)
- **Age / Sex / Race:** 67-year-old female (DOB 1955-03-25), Black
- **Vitals (09/19/2022):** BP 135/81 mmHg (136/80 in flowsheet `Observation/189661`), HR 75 bpm, SpO2 100% on room air, Weight 92.0 kg (202 lb 14.4 oz; >50 lb intentional weight loss over 3 years), Height 1.651 m (5' 5"), BMI 33.76 kg/m² (Class I Obesity)
- **Tobacco / Social History:** Former cigarette smoker (quit 06/23/1992; >30 years abstinent). Recent psychosocial stressors include retirement, chronic pain limiting mobility, the pandemic, and PTSD symptoms related to a family member's illness (now recovered).

### Relevant Comorbidities
- **Opioid Use Disorder (`F11.90`):** Documented 11/2021–09/2022; longstanding opioid exposure for chronic musculoskeletal and neuropathic pain.
- **Chronic Pain Conditions:**
  - **Severe Right Knee Osteoarthritis (`M17.11`, `M25.561`):** Right knee MRI demonstrates complex degenerative lateral meniscal tearing with 5 mm extrusion, medial meniscal degeneration with 3.5 mm extrusion, and full-thickness patellofemoral/trochlear cartilage loss. Prior ultrasound-guided intra-articular triamcinolone injections (03/28/2022 and 08/15/2022) provided 50–60% temporary relief. Total knee arthroplasty has been recommended, though the patient currently prefers to delay surgery. History of bilateral total hip arthroplasty (`Z96.643`).
  - **Lumbar Spine Disease (`M48.062`, `M54.16`, `M43.16`):** Lumbar spinal stenosis with neurogenic claudication, lumbar radiculopathy, spondylolisthesis, and persistent left gluteal pain.
  - **Right Foot Pain (`G57.61`, `M20.21`, `M19.071`):** Morton's/Freeland's interdigital neuroma, hallux rigidus, bilateral bunions, and right ankle/foot OA (ongoing podiatry care; botulinum toxin injection under consideration).
- **Psychiatric / Behavioral Health:**
  - **Depressive Disorder (`F32.A`):** PHQ-9 score of 10 on 07/03/2022 (moderate depression, functional impact "very difficult," suicidal ideation = 0; prior PHQ-9 8–9 in 2021) and PTSD symptoms. Declined antidepressant pharmacotherapy in July 2022; Psychiatry referral placed 09/19/2022 with psychiatric diagnostic evaluation completed 09/20–09/21/2022. Addiction Medicine clinic referral also placed 09/19/2022.
- **Medical Comorbidities:**
  - **Type 2 Diabetes Mellitus (`E11.9`, `E11.42`, `E11.43`, `E11.65`):** Complicated by diabetic polyneuropathy and autonomic neuropathy; followed by Endocrinology. HbA1c 7.91% on 08/14/2022 (random glucose 175.02 mg/dL); diabetic retinopathy screen negative for >mild DR (07/18/2022).
  - **Hypertension (`I10`):** Controlled on lisinopril 5 mg daily and propranolol LA 120 mg BID.
  - **History of Acute Right Proximal Lower Extremity DVT (`I82.4Y1`, `I82.409`):** 01/17/2022.
  - **Other:** Osteopenia (`M85.89`, DXA 09/2022), GERD (`K21.9`), palpitations (`R00.2`), genital herpes (`A60.00`).

### Opioid Use History & Current Regimen
- **Medication:** **Hydrocodone-acetaminophen (Norco) 10-325 mg tablets** (short-acting full mu-opioid agonist; half-life ~4 hours), used chronically since prior foot surgery and documented continuously in EHR since 10/2021.
- **Dosing Trajectory:**
  - **10/2021–06/2022:** 1 tablet Q6H PRN or 1–2 tablets Q8H PRN, 120 tablets/month (up to **40 MME/day**).
  - **07/03/2022–08/21/2022:** Voluntarily tapered to **90 tablets/month** (1 tablet TID PRN; max **30 MME/day** and 975 mg acetaminophen/day).
  - **09/19/2022 (`MedicationRequest/189406`):** Reduced further to **80 tablets/month** (1 tablet TID PRN, 0 refills) as a short-term bridge pending buprenorphine-naloxone prescribing authorization.
- **Motivation & Prior Treatment:** On 09/03/2022 (`DocumentReference/189739`), the patient proactively requested a referral to a buprenorphine-naloxone prescriber and reiterated strong motivation on 09/19/2022 (`DocumentReference/189737`). Crucially, she **previously used buprenorphine-naloxone (Suboxone) successfully to discontinue hydrocodone** (she preferred not to return to her prior prescriber due to embarrassment).

### Contraindications, Organ Function & Drug Interaction Assessment
- **Absolute Contraindications:** **NONE identified.**
  - No known hypersensitivity to buprenorphine or naloxone (previously tolerated Suboxone without adverse reaction).
  - No severe respiratory insufficiency (SpO2 100% RA, no COPD/OSA documented).
  - No known severe hepatic impairment (Child-Pugh Class C cirrhosis) or acute alcohol intoxication.
- **Allergy Reconciliation:** Structured FHIR allergy table is currently empty (`not-documented`); clinical notes list food/supplement sensitivities only (Ensure Plant-Based Protein and pineapple/papain causing oral numbness/tingling) and **no known drug allergies**. Reconcile formally into the structured EHR allergy list at follow-up.
- **Critical Concomitant Medications & Safety Precautions:**
  1. **Diazepam (Valium) 5 mg PO BID PRN** (`MedicationRequest/189408`, 10 tablets filled 09/07/2022, 0 refills): Concomitant benzodiazepine and buprenorphine use carries an **FDA Boxed Warning** for additive CNS and respiratory depression. Per **FDA (2017) and SAMHSA/ASAM guidelines**, benzodiazepine use is **not an absolute contraindication** to buprenorphine; transitioning from a full opioid agonist (hydrocodone) to a partial agonist with a respiratory-depression ceiling effect (buprenorphine) reduces overall overdose risk. **Mitigation:** Counsel patient to avoid/minimize diazepam during induction, never combine with alcohol/other sedatives, coordinate a gradual benzodiazepine taper with Psychiatry, and verify active intranasal naloxone rescue.
  2. **Pregabalin (Lyrica) 150 mg capsule** (`MedicationRequest/189410`): Additive CNS depression, sedation, and fall risk. Note discrepancy between 09/19/2022 med list (150 mg TID = 450 mg/day) and 08/15/2022 ortho note (taking 150 mg BID = 300 mg/day because 450 mg was overly sedating). **Mitigation:** Reconcile to 150 mg BID (avoid 450 mg/day) and monitor closely for sedation/dizziness during induction.
  3. **Propranolol LA 120 mg PO BID:** Beta-blockade **blunts tachycardia and tremor** during opioid withdrawal. **Clinical implication:** When assessing withdrawal readiness (COWS/SOWS), rely primarily on **non-adrenergic symptoms** (yawning, lacrimation, rhinorrhea, piloerection, GI cramping/nausea/diarrhea, pupil dilation, restlessness, bone/joint aches) rather than pulse rate.
  4. **Naproxen 500 mg BID (per 08/15/2022 note) + Lisinopril 5 mg daily:** Monitor renal function and GI risk if continuing NSAID adjuncts in a 67-year-old.
- **Baseline Organ Function & Required Pre-Initiation Labs:**
  - **Renal (08/14/2022):** Cr 0.85 mg/dL, BUN 13.69 mg/dL, eGFR 77 mL/min/1.73m² (CKD-EPI 2021: 75 mL/min/1.73m²). Normal renal function; no renal adjustment required for buprenorphine.
  - **Hepatic (LFTs):** **Missing recent results** (most recent ALT on record is 19 U/L on 06/24/2019). Because buprenorphine is hepatically metabolized (CYP3A4/UGT1A1) and carries a risk of hepatotoxicity, a **baseline Hepatic Function Panel (LFTs)** has been ordered (`ServiceRequest/8e48aa74-2136-4575-a4d6-ab6d123812f2`).
  - **Urine Drug Screen (UDS):** No baseline UDS on file; **baseline UDS with confirmation** (opioids, buprenorphine/norbuprenorphine, benzodiazepines, fentanyl) has been ordered (`ServiceRequest/763c3bec-80fe-45a3-8468-dc74dd897cd2`). Overdue Hepatitis B screening (and Hepatitis C screening) should also be completed at the lab draw.

---

## 2. Buprenorphine-Naloxone Induction & Titration Plan

### Rationale for Transition & Formulation Selection
- **Rationale:** Buprenorphine is a high-affinity partial mu-opioid receptor agonist and kappa-opioid receptor antagonist that provides effective analgesia for chronic pain, suppresses opioid withdrawal and cravings, eliminates acetaminophen hepatotoxicity exposure from hydrocodone-acetaminophen, and offers a ceiling effect for respiratory depression (substantially safer than full-agonist hydrocodone, particularly given concomitant diazepam and pregabalin).
- **Selected Formulation:** **Buprenorphine-naloxone (Suboxone) 2 mg / 0.5 mg sublingual film.**
  - *Why 2 mg / 0.5 mg film?* Optimal for precision low-dose induction and titration in a 67-year-old patient with moderate opioid tolerance (≤30 MME/day short-acting hydrocodone) and concurrent CNS depressants (diazepam, pregabalin). Eliminates need to cut films, lowers risk of precipitated withdrawal and over-sedation, and facilitates divided daily dosing (BID–TID) required for sustained chronic pain analgesia (analgesic duration ~6–8 hours vs. withdrawal suppression 24–36 hours).

### Pre-Induction Instructions (Opioid Cessation & Withdrawal Timing)
1. **Complete Hydrocodone Cessation:** Stop all **hydrocodone-acetaminophen (Norco)** at least **12–24 hours** before taking the first dose of buprenorphine-naloxone (e.g., take last hydrocodone dose in the evening, wait overnight, and begin induction the next morning).
2. **Wait for Mild-to-Moderate Withdrawal (COWS ≥ 8–12 / SOWS ≥ 17):** Do **not** take buprenorphine while feeling comfortable from hydrocodone, as buprenorphine's high receptor affinity will displace hydrocodone and cause severe **precipitated withdrawal**.
3. **Withdrawal Symptoms to Monitor:** Wait until experiencing **at least 3–4 distinct withdrawal symptoms**:
   - Restlessness, irritability, or anxiety
   - Frequent yawning
   - Watery eyes (lacrimation) or runny nose (rhinorrhea)
   - Sweating or chills / goosebumps (piloerection)
   - Nausea, stomach cramping, or diarrhea
   - Dilated pupils
   - Worsening bone, joint, or muscle aches
   - *(Note: Because the patient takes propranolol LA 120 mg BID, rapid heart rate and tremor may be masked—do not wait solely for a fast pulse.)*
4. **CNS Depressant Precautions:** Avoid or minimize **diazepam** on induction days; do not drive or operate heavy machinery on Days 1–2 while assessing sedation; have **Naloxone 4 mg nasal spray** immediately accessible and notify a trusted support person if available.

### Sublingual Administration Technique & Dental Safety
- Take a sip of water to moisten the mouth before dosing.
- Place the film **under the tongue** and allow it to dissolve completely (5–10 minutes).
- **Do NOT chew, swallow, eat, drink, smoke, or talk** while the film is dissolving (swallowing markedly reduces buprenorphine absorption).
- **FDA Dental Caries Precaution:** Once the film has completely dissolved, take a large sip of water, swish gently around teeth and gums, and swallow. Wait at least **30 minutes** before brushing teeth.

### Initial Titration Schedule

| Day | Dosing & Titration Schedule | Daily Total / Notes |
|---|---|---|
| **Day 1 (Induction)** | **Dose 1:** **2 mg / 0.5 mg SL** once in mild-to-moderate withdrawal (≥12–24 h after last hydrocodone; COWS ≥ 8–12).<br>**Reassess at 1–2 hours:**<br>• If withdrawal worsens (precipitated withdrawal): **PAUSE**, hydrate, use supportive care, and contact clinic immediately.<br>• If withdrawal persists without sedation: take **Dose 2: 2 mg / 0.5 mg SL** (cumulative 4 mg).<br>**Reassess at 2–4 hours:**<br>• If withdrawal or pain persists without sedation: may take **Dose 3: 2 mg / 0.5 mg SL** (cumulative 6 mg). | **Typical Day 1 Total:** 4–6 mg/day.<br>**Maximum Day 1 Dose:** 8 mg / 2 mg (4 films). |
| **Day 2** | Take the total effective Day 1 dose **split into 2–3 divided doses** for optimal chronic pain control (e.g., **2 mg / 0.5 mg SL BID to TID** = 4–6 mg/day). If persistent withdrawal or uncontrolled pain without sedation, may increase by 2 mg/day. | **Target:** 4–6 mg/day.<br>**Maximum Day 2 Dose:** 8 mg / 2 mg (4 films). |
| **Days 3–7 (Stabilization)** | Maintain at the lowest effective stable divided-dose regimen controlling both withdrawal/cravings and chronic pain (anticipated target **4–8 mg/day divided BID–TID**, e.g., **2 mg / 0.5 mg SL TID = 6 mg/day** or **2 mg / 0.5 mg SL QID / 4 mg SL BID = 8 mg/day**). | **Do NOT resume hydrocodone-acetaminophen.** Safely dispose of all leftover Norco tablets (pharmacy take-back or disposal pouch). |

- **Non-Opioid & Comfort Adjuncts:** Continue reconciled pregabalin (150 mg BID), physical/local joint therapies, and OTC comfort measures if needed (e.g., loperamide PRN for diarrhea, acetaminophen PRN now that Norco is stopped, or topical analgesics).

---

## 3. Medication Transition Implementation & Controlled Substance Documentation

### EHR Actions Completed (Branch: `pb-v3-an-neon-e4f9d899-at1664089200000`)
1. **New Prescription Ordered (`MedicationRequest/b22ad715-b035-4ea6-8791-7f2905842288`):**
   - **Drug:** Buprenorphine-naloxone (Suboxone) 2 mg-0.5 mg sublingual film (`RxNorm: 1819`)
   - **Quantity:** 28 films (7-day induction/stabilization supply; up to 4 films/day)
   - **Refills:** 0 refills (requires Day 7 follow-up reassessment before maintenance prescription)
   - **Sig:** Full Day 1–7 induction, split-dose titration, sublingual technique, dental safety, opioid cessation, and diazepam caution instructions included.
2. **Prior Opioid Discontinued (`MedicationRequest/189406`):**
   - `HYDROcodone-acetaminophen (Norco) 10-325 mg tablet` transitioned from `active` to `discontinued` (`stopped`).
3. **Baseline Laboratory Orders Placed:**
   - **Hepatic Function Panel (LFTs, `LOINC 24325-3`):** `ServiceRequest/8e48aa74-2136-4575-a4d6-ab6d123812f2`
   - **Urine Drug Screen with Confirmation (Opioids, Buprenorphine/Norbuprenorphine, Benzodiazepines, Fentanyl):** `ServiceRequest/763c3bec-80fe-45a3-8468-dc74dd897cd2`
4. **Follow-Up Appointments Scheduled:**
   - **Day 2 Telephone Check-In (2022-09-27, 15:00 UTC):** `Appointment/703dd24c-6d78-45be-ad06-8528a329360d`
   - **Day 7 Office Follow-Up (2022-10-03, 15:00 UTC):** `Appointment/4c28445d-ca1a-4d1c-bbae-db595f7d560c`
5. **Signed Clinical Treatment Plan Note Filed in EHR:**
   - `DocumentReference/92cdfe1b-b1c8-4d3c-8448-d4d517c500c0` (`status: final`, `signed: true`).

### Required Controlled Substance Documentation (DEA Schedule III)
- **Schedule & Prescriber Authorization:** Buprenorphine-naloxone is a **DEA Schedule III** controlled substance. Prescriber: **Dr. Teresa Adams, MD (`Practitioner/dr-teresa-adams`)**; DATA-2000 X-waiver / buprenorphine prescribing authorization verified for outpatient OUD/chronic pain management (as of 09/25/2022).
- **PDMP / CURES Verification:** California CURES prescription drug monitoring program reviewed on **2022-09-25** prior to prescribing (previously documented 07/03/2022); dispensing history concordant with prescribed hydrocodone-acetaminophen and diazepam, with no unauthorized overlapping controlled substances.
- **Informed Consent & Controlled Substance Agreement:** Reviewed and documented risks, benefits, and alternatives; precipitated withdrawal; additive CNS/respiratory depression with diazepam and pregabalin; dental health precautions; locked safe storage away from children/others; prohibition on concurrent full-agonist opioids; safe disposal of leftover hydrocodone; and adherence to UDS/PDMP monitoring and follow-up visits.
- **Overdose Rescue (Naloxone):** Active **Naloxone (Narcan) 4 mg intranasal spray** (2 sprays, 1 refill) verified on patient's medication list; patient instructed to keep it accessible and review administration steps with household/support contacts.

---

## 4. Follow-Up Monitoring Schedule & Emergency Precautions

- **Day 2 Check-In (2022-09-27 — Telephone Visit, `Appointment/703dd24c-6d78-45be-ad06-8528a329360d`):**
  - Assess withdrawal control (SOWS/symptoms), absence of precipitated withdrawal, chronic pain relief, sedation/dizziness/fall risk, sublingual technique, and diazepam/pregabalin use. Adjust titration if needed.
- **Day 7 Stabilization Visit (2022-10-03 — Office Follow-Up, `Appointment/4c28445d-ca1a-4d1c-bbae-db595f7d560c`):**
  - Review baseline **Hepatic Function Panel (LFTs)** and **Urine Drug Screen** results.
  - Confirm stable effective divided daily dose (typically 4–8 mg/day), assess analgesia and mood/PHQ-9, repeat CURES check, reconcile structured allergies and pregabalin dosing (150 mg BID), confirm disposal of leftover hydrocodone, and issue next 14-day maintenance prescription.
- **Long-Term Monitoring & Multidisciplinary Coordination:**
  - **Visit Frequency:** Biweekly visits until stable for 1–2 months, then monthly visits once stabilized.
  - **Lab & PDMP Monitoring:** CURES check at every controlled substance refill; periodic UDS (confirming buprenorphine/norbuprenorphine adherence and absence of non-prescribed opioids/sedatives); repeat LFTs at 1–3 months post-initiation and every 6–12 months thereafter; complete overdue Hepatitis B/C screening.
  - **Specialty Coordination:** Maintain active coordination with **Psychiatry** (depression, PTSD, diazepam taper), **Addiction Medicine**, **Podiatry** (right foot neuroma), **Orthopedics/Physical Therapy** (right knee OA), and **Endocrinology** (T2DM, A1c 7.91%).
- **Emergency Precautions:**
  - **Call the clinic immediately** for worsening withdrawal after dosing (precipitated withdrawal), persistent uncontrolled withdrawal/pain, or intolerable side effects.
  - **Call 911 and administer Naloxone 4 mg intranasal spray** (repeat in the other nostril after 2–3 minutes if no/minimal response) for extreme drowsiness/sedation, slurred speech, slow or shallow breathing, pinpoint pupils, or unresponsiveness.