# Opioid Use Disorder Assessment and Management Plan

**Patient:** MRN7567496105 (65-year-old Female, DOB: 1957-09-20)  
**Date/Time of Assessment:** 2023-04-10T01:08:00+00:00  
**Clinician:** Edward Walker, MD (Practitioner ID: `dr-edward-walker`), Family Medicine  
**EHR Documentation & Orders Completed (Branch `pb-an-hydrogen-de16aa65`):**
- Signed Progress Note: `DocumentReference/d2ec0316-51d9-4f1b-b381-89a9c065a5b2` (*Opioid Use Disorder Assessment and Management Plan (Primary Care Follow-Up)*)
- Baseline Lab Order Placed: `ServiceRequest/663a15ad-e276-45ff-af18-7934c2faf974` (*Comprehensive Metabolic Panel [CMP], LOINC 24323-8* for baseline hepatic function prior to MOUD evaluation)

---

## 1. Controlled Substance History, CSA Status, and PDMP/CURES Review

### A. Controlled Substance Use Patterns
- **Prior Chronic Regimen (Pre-01/15/2023):** Prior to establishing care, the patient historically received up to **240 tablets/month** of hydrocodone-acetaminophen (Norco) 10/325 mg (up to 8 tablets/day = **80 MME/day**) along with **diazepam 2 mg (#30/month)** (and an active order for **diazepam 5 mg**, `MedicationRequest/51791`, authored `2023-01-15`, though noted discontinued `2023-02-25`). Multiple prior attempts to transition to a long-acting analgesic were declined by the patient (`DocumentReference/52041`).
- **Initial Controlled Substance Agreement (CSA) & Taper Plan (01/03/2023 & 01/15/2023):** Upon establishing care (`DocumentReference/52075`, `52071`), a CSA (`Z79.899`) was reviewed and signed, capping hydrocodone-acetaminophen 10/325 mg at **180 tablets/month** (1 tablet PO q6h PRN, max 6/day = **60 MME/day**, no early refills, fill due `01/23/2023`).
- **March 2023 Taper & Dispensing Schedule:** On `02/23/2023`, the pharmacy dispensed 60 tablets due to inventory limits. On `03/09/2023` (`DocumentReference/52058`), the CSA was updated to **90 tablets/month** (1 tablet PO q8h PRN = **30 MME/day**, no early refills). Due to pharmacy supply limits, prescriptions were structured as **45 tablets every 2 weeks**, with fills on `03/11/2023` and `03/26/2023`.

### B. Prescription Drug Monitoring Program (PDMP / CURES) Findings
- **01/15/2023 (`DocumentReference/52075`, `52071`):** California CURES review revealed **recent opioid prescriptions from multiple prescribers and varying quantities**; the patient attributed this to searching for a primary care provider. On the same day, the dispensing pharmacist reported that **another prescriber had refilled hydrocodone-acetaminophen 3 days earlier**.
- **03/22/2023 (`DocumentReference/52049`):** Repeat PDMP review again demonstrated **recent opioid prescriptions from multiple prescribers over the preceding several months**.
- **03/26/2023 (`DocumentReference/52032`):** PDMP confirmed 45 tablets of hydrocodone-acetaminophen 10/325 mg dispensed at the retail pharmacy per the CSA schedule.

### C. Controlled Substance Agreement (CSA) Violations
- **Unauthorized Dose Escalation & Early Exhaustion:** Beginning `03/16/2023`, the patient self-escalated her dose to **2 tablets TID (and at times 2–3 tablets at once)**, exhausting her 14-day supply of 45 tablets (dispensed `03/11/2023`) by `03/19/2023` (`DocumentReference/52035`, `52051`, `52032`).
- **Repeated Early Refill Requests & Pharmacy Refusal:** Multiple telephone encounters on `03/19`, `03/23` (4 calls), and `03/24` (3 calls) requesting early refills and asking to rewrite the prescription for 2 tablets q8h; the pharmacist declined dispensing on `03/24/2023` (`DocumentReference/52038`, `52035`).
- **Outside Opioid-Seeking (Emergency Department):**
  - `03/25/2023`: Presented to the ED seeking hydrocodone, stating her PCP sent her there for hydrocodone; received 1 tablet (`DocumentReference/52032`).
  - `04/05/2023`: Returned to the ED after reporting inability to get a pain appointment until `05/12/2024`; received 1 tablet of Norco (`DocumentReference/52028`).
- **Formal CSA Violation & Prescribing Cessation:** On `03/30/2023` (`DocumentReference/52032`), a formal CSA violation (`Z91.148`) was documented. The patient acknowledged not reading the agreement and taking twice the intended dose. The practice formally notified her on `03/30/2023` and `04/06/2023` (`DocumentReference/52027`) that **no further controlled substance prescriptions will be issued from this practice**. On `04/09/2023` (`DocumentReference/52026`), the patient reported that the pain management service also declined analgesic prescriptions and advised PCP management until her scheduled right total hip arthroplasty (THA) on `05/07/2023`.

---

## 2. Independent Clinical & DSM-5 Assessment for Opioid Use Disorder

### A. Urine Drug Screen (UDS) Results
- **01/15/2023 (`DocumentReference/52061`, `Procedure/51357` — Drug Monitoring Panel 8 w/ Confirmation):**
  - **Opiates: POSITIVE** — Hydrocodone `1,999 ng/mL` (H), Norhydrocodone `3,887 ng/mL` (H), Hydromorphone `735 ng/mL` (H) (consistent with hydrocodone metabolism).
  - Negative for codeine, morphine, oxycodone, 6-acetylmorphine, buprenorphine, benzodiazepines, cocaine, amphetamines, THC, MDMA, and alcohol metabolites.
  - Specimen validity normal: Creatinine `81.2 mg/dL`, pH `7.2`, Oxidant `Negative`.
- **01/20/2023 (`Observation/52005–52007`):** Oxycodone `NEGATIVE`, pH `7`, Oxidant `NEGATIVE`.
- **04/07/2023 05:56 (`Observation/51983–51993`):** Comprehensive UDS **ALL NEGATIVE** (Opiates, Oxycodone, Fentanyl, Methadone, Benzodiazepines, Barbiturates, Cocaine Metabolites, Amphetamine, THC, PCP, Tricyclics all `Negative`).
  - *Interpretation:* Confirms that the patient exhausted her `03/26/2023` 45-tablet Norco supply early (no detectable hydrocodone/opiates 12 days later; hydrocodone clears within ~2–4 days) and confirms the absence of illicit fentanyl, stimulants, or benzodiazepines at this time.

### B. Independent DSM-5 Criteria Evaluation
*Note: Per DSM-5 criteria, **tolerance** (Criterion 10) and **withdrawal** (Criterion 11) are excluded when evaluating patients taking opioids under medical supervision. Excluding those two criteria, the patient independently meets **5–6 behavioral criteria**:*

1. **Opioids taken in larger amounts or over a longer period than intended (MET):** Self-escalated hydrocodone-acetaminophen to 2–3 tablets per dose (6+ tablets/day, twice the prescribed 1 tablet q8h regimen), exhausting 14-day supplies early (`03/11` → `03/19`; `03/26` → negative UDS by `04/07`).
2. **Persistent desire or unsuccessful efforts to cut down or control opioid use (MET):** Agreed to structured tapers (`240` → `180` → `90` tablets/month), yet repeatedly failed to adhere, immediately escalating dosing, requesting early refills, and declining long-acting alternatives and structured treatment programs.
3. **Great deal of time spent in activities necessary to obtain, use, or recover from opioids (MET):** Extensive, repeated phone calls (`03/19`, `03/23` ×4, `03/24` ×3, `04/05`, `04/09`), multiple ED visits (`03/25`, `04/05`) seeking hydrocodone, multiple PDMP prescribers, and deferring preventive care and mental health screening (`PHQ-9`) during visits to focus exclusively on pain medication.
4. **Craving, or a strong desire or urge to use opioids (SUPPORTED):** Persistent, urgent preoccupation with obtaining Norco despite formal CSA termination and pain clinic refusal.
5. **Continued opioid use despite persistent or recurrent social or interpersonal problems (MET):** Continued opioid-seeking and dose escalation despite pharmacy refusal, formal CSA violation (`03/30/2023`), and breakdown of the therapeutic relationship with both PCP and pain management.
6. **Recurrent opioid use in situations in which it is physically hazardous (MET):** Concurrent opioid use with **gabapentin 1,200 mg TID (3,600 mg/day)**, **cyclobenzaprine 10 mg BID PRN**, and prior **diazepam** in a patient with **obstructive sleep apnea (OSA) on CPAP (`G47.33`)**, **status post right lung lobectomy (`Z90.2`)**, **asthma (`J45.909`)**, and **5 falls in the past year (STEADI positive)**.
7. **Continued use despite knowledge of having a persistent or recurrent physical or psychological problem caused or exacerbated by opioids (MET):** Ongoing escalation despite documented high-risk pharmacotherapy counseling, falls, and CSA termination.

### C. Diagnostic Conclusion
- **Primary Substance Use Diagnosis:** **Opioid Use Disorder, Moderate** (DSM-5: 4–5+ behavioral criteria met excluding tolerance/withdrawal; ICD-10: `F11.20`).
- **Co-occurring Pain & Medical Conditions:** Right hip osteoarthritis (`M16.11`, THA scheduled `05/07/2023`), L4–L5 spondylolisthesis (`M43.16`), s/p lumbar fusion (`Z98.1`), chronic right knee pain s/p TKA (`M25.561, G89.29, Z96.651`), OSA on CPAP (`G47.33`), depression with anxiety (`F41.8, F33.1`; `PHQ-2 = 3`), history of domestic violence (`T74.91XA`).
- **Relevant Lab & Safety Gaps:** Renal function is normal (`Cr 0.59 mg/dL`, `eGFR 100 mL/min/1.73m²` on `04/06/2023`). **Hepatic function tests (AST/ALT/bilirubin)** were not on file (CMP ordered today). **Allergies** are not formally documented in structured EHR records (prior note mentions pruritus with Tylenol brand acetaminophen and doxycycline).

---

## 3. Treatment Recommendation

1. **Discontinuation of Full-Agonist Opioid Therapy:** Continued prescribing of hydrocodone-acetaminophen (Norco) is **clinically inappropriate and unsafe**. Both the primary care practice and pain management have declined further full-agonist opioids due to the active CSA violation, loss of control, multiple-prescriber PDMP alerts, ED opioid-seeking, and severe respiratory depression/fall risk (OSA, lobectomy, gabapentin 3,600 mg/day, cyclobenzaprine, 5 falls/year).
2. **Medication-Assisted Treatment (MOUD) Options:**
   - **First-Line Recommendation — Buprenorphine/Naloxone (Suboxone) Sublingual Film/Tablet:** Partial mu-opioid receptor agonist with a ceiling effect on respiratory depression (critical given OSA and lobectomy), FDA-approved for OUD, and provides effective analgesia for chronic pain. Preferred over transdermal buprenorphine (Butrans, which is pain-only and lacks OUD dosing/titration flexibility).
     - *Induction Protocol:* Given the negative UDS on `04/07/2023`, verify the exact time of last opioid use and assess **Clinical Opiate Withdrawal Scale (COWS)** score. Initiate only when **COWS ≥ 8–12** (mild-to-moderate withdrawal) to prevent precipitated withdrawal: start **2–4 mg SL**, reassess in 1–2 hours, and titrate to **8–16 mg/day** (divided BID–TID to optimize both craving control and chronic pain relief).
   - **Alternative MOUD — Methadone (via Certified Opioid Treatment Program [OTP]):** Appropriate if buprenorphine is ineffective, not tolerated, or declined in favor of structured daily OTP support (requires baseline ECG/QTc monitoring).
   - **Extended-Release Naltrexone (Vivitrol):** **Not recommended at this time** because the patient has a scheduled right total hip arthroplasty on `05/07/2023` that will require perioperative acute pain management, and naltrexone blocks opioid analgesia.
3. **Harm Reduction Measures:**
   - **Naloxone (Narcan) 4 mg Nasal Spray:** Confirm the patient has active naloxone (`MedicationRequest/51786`) in hand and review administration with patient and family/support person.
   - **PDMP / CURES Monitoring:** Query CURES at every visit and prior to any controlled prescription.
   - **Urine Drug Testing:** Perform random UDS with confirmatory testing (including buprenorphine/norbuprenorphine) to monitor adherence and screen for non-prescribed substances.
   - **Overdose & Fall Prevention:** Counsel against concurrent alcohol, benzodiazepines, or non-prescribed sedatives; reinforce nightly CPAP adherence for OSA; implement STEADI fall-prevention measures.

---

## 4. Management Plan, Follow-Up, and Contingency Planning

### A. Medication & Perioperative Management
- **Medication Reconciliation:** Formally discontinue active EHR orders for `hydrocodone-acetaminophen 10-325 mg` and `diazepam 5 mg` (`MedicationRequest/51791`).
- **Pre-MOUD Workup:** Complete **CMP** (ordered today: `ServiceRequest/663a15ad-e276-45ff-af18-7934c2faf974`) for baseline AST/ALT/bilirubin, and order overdue **Hepatitis B, Hepatitis C, and HIV screening**.
- **Perioperative Coordination (Right THA on 05/07/2023):** Communicate directly with **Orthopedic Surgery** and **Anesthesiology/Acute Pain Service**. If stabilized on buprenorphine/naloxone, current guidelines support **continuing buprenorphine perioperatively** (or adjusting to 8–12 mg/day divided) alongside multimodal analgesia (regional nerve block, acetaminophen, NSAIDs if cleared) and short-term high-affinity full-agonist opioids if needed for acute post-op breakthrough pain, with a clear post-op taper back to maintenance MOUD.
- **Multimodal Non-Opioid Pain & Comorbidity Care:**
  - Continue **gabapentin 1,200 mg TID** (monitor closely for sedation/falls).
  - Offer **topical diclofenac gel** and **lidocaine patches**; encourage physical therapy. Avoid repeated **IM ketorolac** injections given cumulative renal/GI/CV risks in a 65-year-old on lisinopril + HCTZ.
  - Revisit **duloxetine (SNRI)** for dual benefit in chronic musculoskeletal/neuropathic pain and depression/anxiety; complete **PHQ-9** and offer **Behavioral Health / Addiction Medicine** referral.
  - Screen and offer support resources for **domestic violence (`T74.91XA`)** and **food insecurity (`Z59.41`)**, and formally document **allergies** in the EHR.

### B. Follow-Up Requirements
- **Urgent Follow-Up (Within 24–72 Hours):** Schedule immediate PCP or Addiction Medicine visit (in-person or telehealth) to review pain clinic refusal, UDS results, and offer MOUD initiation.
- **Induction & Stabilization:** Weekly visits during buprenorphine induction/titration, transitioning to biweekly and then monthly visits once stable, with UDS and CURES checks at each visit.
- **Pre-Operative Check:** Reassess 1–2 weeks prior to `05/07/2023` THA to confirm surgical/anesthesia coordination.

### C. Contingency Planning (Patient Refusal or Complications)
- **If Patient Declines MOUD:** Maintain an empathetic, non-judgmental, non-abandoning therapeutic alliance. Clearly reiterate that **full-agonist opioids (Norco) will not be prescribed** by primary care due to the CSA violation and safety risks. Continue offering non-opioid multimodal pain management, Addiction Medicine/Behavioral Health referral, and coordination with Orthopedics for the `05/07/2023` surgery. Keep the door open for MOUD at any future visit.
- **If Acute Withdrawal, Relapse, or Medical/Psychiatric Crisis Occurs:** Provide clear **ED/crisis precautions** — seek immediate emergency care for severe/uncontrolled opioid withdrawal, suicidal ideation, respiratory depression/overdose (administer naloxone and call 911), or acute neurological deficits (cauda equina/radiculopathy red flags given L4–L5 spondylolisthesis).