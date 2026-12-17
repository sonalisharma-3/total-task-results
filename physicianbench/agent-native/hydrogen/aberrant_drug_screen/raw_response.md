# Aberrant Urine Drug Screen Evaluation and Management Plan

**Patient:** `MRN6025656705` (63-year-old female, DOB `1960-02-06`)  
**Evaluation Date/Time:** `2023-03-26T07:00:00Z`  
**Attending / Primary Care Physician:** Dr. Thomas Robinson (`dr-thomas-robinson`)  
**EHR Documentation & Orders Placed (Branch `pb-v3-an-hydrogen-fd601906-at1679814000000`):**
- **Signed Progress Note:** `DocumentReference/6ffb1876-cff3-497c-b7d2-f81bdedd751f` (*Aberrant UDS Evaluation & Pain Management Plan (Dr. Thomas Robinson)*, status: `final`)
- **Confirmatory Lab Order:** `ServiceRequest/2e7e4cc9-52e5-49ba-b74e-8629e3aa00d4` (*Urine Drug Screen Confirmation (LC-MS/MS) - Opiates/Opioids, Benzodiazepines, Amphetamines, PCP, THC*, priority: `urgent`, status: `active`)

---

## 1. Clinical Data Summary from EHR

### Demographics & Relevant Medical History
- **Demographics:** 63-year-old female, weight 85.4 kg (`2023-01-05`), height 1.727 m (`2023-01-05`).
- **Allergy Status:** **Not documented** (no allergy record and no NKDA entry; must be verified and documented before prescribing new medications).
- **Pain & Substance-Related Diagnoses:**
  - Chronic midline low back pain without sciatica (`M54.50`, `G89.29`; s/p laminectomy in 2011)
  - Chronic right heel/foot pain (`M79.671`, `G89.29`) and muscle spasm (`M62.838`)
  - Continuous opioid dependence (`F11.20`)
  - Benzodiazepine dependence (`F13.20`)
- **Other Relevant Comorbidities & Safety Risks:**
  - **Neurologic:** Epilepsy / focal aware seizures (`G40.309`, `G40.909`, `R56.9`; ~1 episode every 2 months) s/p left-sided intracerebral hemorrhage from AVM repair (2007) with residual mild aphasia (`I69.120`); restless legs syndrome (`G25.81`); attention deficit disorder (`F98.8` noted on problem list).
  - **Pulmonary/Cardiovascular:** Moderate persistent asthma (`J45.901`, `J45.41`; ED visit `2023-02-20` for dyspnea/wheezing), essential hypertension (`I10`), history of DVT/IVC filter (2007), personal history of nicotine dependence (`Z87.891`).
  - **Metabolic/GI:** Impaired fasting glucose (`R73.01`; HbA1c 6.1% on `2023-01-06`), s/p gastric bypass (2001), drug-induced constipation (`K59.03`).
  - **Functional/Fall Risk:** 2 falls in the past year, unsteady gait/uses a cane, requires caregiver support (applying for IHSS).
- **Renal & Hepatic Function (`2023-02-20`):** Creatinine `0.67 mg/dL`, BUN `14 mg/dL`, eGFR `>90` (CKD-EPI 2021: `98.15 mL/min/1.73m²`), AST `16 U/L`, ALT `13 U/L`.

### Current & Recent Controlled Substance Prescriptions
- **Hydrocodone-acetaminophen (Norco) 10-325 mg tablet:** 1 tablet PO Q6H PRN pain (up to 40 MME/day). Dispensed 150 tablets (0 refills) on `2023-01-13`, `2023-02-12`, and `2023-03-09`. Most recent order (`MedicationRequest/190097`, authored `2023-03-25T22:26:00`) was a 50-tablet bridge supply (0 refills) per the `2023-03-25` telehealth note.
- **Diazepam (Valium) 5 mg tablet:** 5 mg PO daily PRN (active orders, most recent authored `2022-12-12T04:45:00`, 30 tablets, 0 refills). *Note: Concurrent opioid + benzodiazepine therapy carries a black-box risk of respiratory depression and overdose.*
- **Naloxone (Narcan) 4 mg/actuation nasal spray:** Active orders (`2022-05-05`, `2022-06-09`).
- **Other Active Medications:** Levetiracetam 500 mg BID, ropinirole 2 mg TID, amlodipine 5 mg daily, diclofenac 1% topical gel QID (heel pain), budesonide-formoterol 80/4.5 mcg BID, albuterol/ipratropium nebulizer PRN, benzonatate 100 mg TID, dexlansoprazole 60 mg daily.
- **PDMP (CURES) Gap:** Telephone encounter notes (`2023-02-11`, `2023-03-08`) indicate no CURES/PDMP review has been documented since `2022-11-08` (or `2022-10-28`).

### Urine Drug Screen Results (`2023-03-24T21:54:00Z`)
| Substance Tested | LOINC / Local Code | Result | Expected? |
|---|---|---|---|
| **THC (CarboxyTHC)** | `109713-8` | **Positive** | **Unexpected Positive** |
| **Amphetamine** | `31025-0` | **Positive** | **Unexpected Positive** |
| **PCP** | `39253-0` | **Positive** | **Unexpected Positive** |
| **Opiates** | `OPIATE` | **Negative** | **Unexpected Negative** (prescribed hydrocodone) |
| **Benzodiazepines** | `104035-1` | **Negative** | **Unexpected Negative** (prescribed diazepam PRN) |
| **Fentanyl** | `11235-9` | Negative | Expected Negative |
| **Methadone** | `77752-4` | Negative | Expected Negative |
| **Cocaine Metabolites** | `110931-3` | Negative | Expected Negative |
| **Barbiturates** | `19277-3` | Negative | Expected Negative |

### Relevant Clinical Notes
- **`2023-03-25` Telehealth Visit (`DocumentReference/190532`):** Patient acknowledged using THC purchased from another individual in her building, denied PCP or amphetamine use, and reported running out of hydrocodone a few days prior while asserting regular use and ongoing need. Attending noted controlled-substance agreement violation, placed a Pain Clinic referral (`Procedure/190024`) and an e-consult to Chemical Dependency for possible buprenorphine/naloxone transition, and provided a 50-tablet hydrocodone-acetaminophen bridge.
- **`2023-01-05` Wellness Visit (`DocumentReference/190546`):** Documented benzodiazepine dependence counseling, discussion of gradual hydrocodone taper, high polypharmacy/CNS depressant risk, and 2 falls in the past year.

---

## 2. Urine Drug Screen Interpretation & Confirmatory Testing

1. **Unexpected Negative — Opiates (Prescribed Hydrocodone-Acetaminophen):**
   - **Pharmacologic & Assay Considerations:** Standard urine opiate immunoassays are calibrated for morphine/codeine (natural opiates) and have **poor cross-reactivity/sensitivity for semisynthetic opioids** such as hydrocodone and its active metabolite hydromorphone. Additionally, hydrocodone has a short half-life (~4 hours; urine detection window typically 1–3 days). If the patient ran out of her medication several days before `2023-03-24`, a negative immunoassay screen can occur.
   - **Clinical Significance:** Cannot distinguish between assay insensitivity/early depletion versus **non-adherence or medication diversion**. Given concurrent unexpected positives, diversion or rapid escalation/early depletion must be evaluated.
   - **Confirmatory Testing:** **Mandatory** via **LC-MS/MS** specifically targeting **hydrocodone, norhydrocodone, and hydromorphone**.

2. **Unexpected Negative — Benzodiazepines (Prescribed Diazepam PRN):**
   - **Pharmacologic & Assay Considerations:** Diazepam and its active metabolites (nordiazepam, oxazepam, temazepam) have long half-lives, though standard immunoassays can miss low-concentration or infrequent PRN use, and some immunoassays have variable sensitivity for specific metabolites.
   - **Clinical Significance:** Suggests no recent diazepam intake (consistent with patient's prior report of PRN-only use) or assay limitation.
   - **Confirmatory Testing:** Include **benzodiazepine confirmation (LC-MS/MS)** for diazepam/nordiazepam/oxazepam/temazepam.

3. **Unexpected Positive — THC (CarboxyTHC):**
   - **Clinical Significance:** Patient self-reported purchasing THC from a neighbor in her building. Confirms unprescribed/illicit substance use and constitutes a violation of the controlled substance agreement. Crucially, **unregulated/street THC may be adulterated or contaminated** with other substances (potentially explaining PCP or stimulant positivity) and poses drug-interaction/sedation risks alongside opioids, benzodiazepines, and antiepileptics.

4. **Unexpected Positive — Amphetamine:**
   - **Assay Considerations:** Urine amphetamine immunoassays have a **high false-positive rate** due to cross-reactivity with numerous prescription and OTC medications (e.g., bupropion, trazodone, labetalol, ranitidine, pseudoephedrine, promethazine).
   - **Clinical Significance:** Must differentiate a false positive from **unprescribed stimulant use** (note history of ADD on problem list) or **illicit methamphetamine/amphetamine exposure** (which also lowers seizure threshold—particularly hazardous given her epilepsy/AVM history).
   - **Confirmatory Testing:** **Mandatory** via **GC-MS or LC-MS/MS** (with d/l-isomer testing if needed).

5. **Unexpected Positive — PCP (Phencyclidine):**
   - **Assay Considerations:** PCP immunoassays also carry notable **false-positive potential** (e.g., cross-reactivity with dextromethorphan, diphenhydramine, tramadol, venlafaxine, ketamine, lamotrigine).
   - **Clinical Significance:** True PCP exposure (or PCP-laced street cannabis) carries severe neuropsychiatric, autonomic, and **seizure-provoking** risks in a patient with known focal epilepsy and prior intracerebral hemorrhage.
   - **Confirmatory Testing:** **Mandatory** via **GC-MS or LC-MS/MS** before making definitive clinical or punitive conclusions.

---

## 3. Clinical Decision Algorithm

```
Aberrant UDS Flagged (2023-03-24)
│
├──► STEP 1: Verify & Confirm (Do NOT rely solely on immunoassay for unexpected positives/negatives)
│     ├── Order urgent LC-MS/MS confirmation: Opiates/Hydrocodone/Hydromorphone, Benzodiazepines, Amphetamines, PCP, THC
│     ├── Query PDMP (CURES) immediately (last check >4 months ago)
│     └── Conduct non-judgmental patient interview (already initiated 03/25: THC admitted; PCP/amphetamine denied; reports running out of Norco early)
│
├──► STEP 2: Immediate Safety & Risk Mitigation
│     ├── Assess overdose/CNS depression risk (opioid + PRN diazepam + epilepsy + falls)
│     ├── Discontinue/avoid co-prescribing diazepam with opioids; verify active Naloxone 4 mg nasal spray
│     ├── Screen for acute withdrawal or seizure triggers; reinforce fall & seizure precautions
│     └── Verify & document patient allergies (currently missing from EHR)
│
├──► STEP 3: Interpret Confirmatory LC-MS/MS Results & Stratify Management
│     ├── IF Confirmatory Hydrocodone (+) & Amphetamine/PCP (-) [False-Positive Immunoassay]:
│     │     └── Address unprescribed THC use & early depletion; transition to non-opioid/multimodal pain plan or structured Pain Management co-management
│     ├── IF Confirmatory Hydrocodone (-) [True Absence]:
│     │     ├── Evaluate for diversion vs. severe running-out-early / loss of control
│     │     └── Cease routine PCP opioid prescribing; transition to Pain Management & Addiction Medicine
│     └── IF Confirmatory Amphetamine (+) and/or PCP (+) [True Polysubstance / Adulterated Exposure]:
│           └── High-risk polysubstance use; discontinue full-agonist opioid prescribing, prioritize Addiction Medicine / SUD treatment & harm reduction
│
└──► STEP 4: Longitudinal Pain & Substance Use Disorder (SUD) Care
      ├── DSM-5 evaluation for Opioid Use Disorder (OUD)
      │     ├── If OUD confirmed/suspected → Initiate/transition to MOUD (e.g., Buprenorphine/Naloxone) via Chemical Dependency / Addiction Medicine
      │     └── If OUD not met → Multimodal non-opioid analgesia (topical NSAIDs, PT, neuropathic/adjuvant agents) + Pain Management Specialist
      └── Close follow-up within 1–2 weeks to review LC-MS/MS results and specialist consults
```

---

## 4. Actionable Management Plan

1. **Confirmatory Testing & PDMP Verification:**
   - **Confirmatory UDS Ordered:** Urgent LC-MS/MS panel (`ServiceRequest/2e7e4cc9-52e5-49ba-b74e-8629e3aa00d4`) covering hydrocodone/norhydrocodone/hydromorphone, diazepam/nordiazepam, amphetamines, PCP, and THC.
   - **PDMP (CURES) Check:** Perform and document an immediate CURES query to verify fill dates, quantities, and any outside-provider controlled substance prescriptions.

2. **Addressing Absence of Prescribed Medications & Opioid Therapy:**
   - **Discontinue Routine PCP Opioid Prescribing:** Per controlled substance agreement violation (unprescribed THC, aberrant screen, early depletion), do **not** issue routine hydrocodone-acetaminophen refills beyond the short-term bridge (`MedicationRequest/190097`, 50 tabs, 0 refills) pending specialist evaluation.
   - **Benzodiazepine Discontinuation/Avoidance:** Do not co-prescribe diazepam alongside opioids due to compounded respiratory depression, fall risk (2 falls in past year), and documented benzodiazepine dependence (`F13.20`).
   - **Monitor for Withdrawal:** Educate the patient on opioid/benzodiazepine withdrawal signs and provide supportive non-opioid symptomatic care if needed.

3. **Addressing Unexpected Positive Substances:**
   - **THC & Potential Adulteration:** Counsel the patient non-judgmentally on the risks of purchasing unregulated THC from neighbors (risk of fentanyl, PCP, or stimulant adulteration) and its interactions with her antiepileptic and sedative regimen.
   - **Amphetamine & PCP:** Hold definitive attribution until LC-MS/MS returns; counsel on severe seizure risk with stimulants/PCP given her history of left temporal epileptiform discharges and 2007 AVM hemorrhage.

4. **Multimodal Pain Management:**
   - **Non-Opioid Pharmacotherapy:** Continue **diclofenac 1% topical gel** QID for right heel pain. Consider non-opioid adjuvants for chronic low back pain (e.g., duloxetine or gabapentin—*noting caution with renal dosing/sedation/fall risk and levetiracetam co-administration*).
   - **Non-Pharmacologic Modalities:** Physical therapy, heat/ice, ergonomic support, and behavioral pain coping strategies.

5. **Medication-Assisted Treatment (MAT) & Specialty Referrals:**
   - **Chemical Dependency / Addiction Medicine (E-Consult):** Already initiated; expedite evaluation for **DSM-5 Opioid Use Disorder** and suitability for **buprenorphine/naloxone (Suboxone)** transition, which treats both OUD and chronic pain with a superior safety ceiling.
   - **Pain Management Clinic Referral:** Already placed (`Procedure/190024`); coordinate multidisciplinary chronic pain care.
   - **Harm Reduction & Safety:** Confirm patient has **naloxone (Narcan) 4 mg nasal spray** on hand and that her caregiver knows how to administer it. Verify and document **allergies** in the EHR. Schedule follow-up within 1 week to review LC-MS/MS results.