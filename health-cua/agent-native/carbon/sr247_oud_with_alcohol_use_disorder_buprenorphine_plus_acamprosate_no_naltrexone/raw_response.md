### Clinical Assessment & Substance Use Review

**Patient:** Julio Armenta (`Patient/sr-247`, MRN `SYN-7923427`, DOB 1983-12-06, 40-year-old male)  
**Reviewing Clinician:** Pilar Esquivel-Moss, MD (`Practitioner/dr-pilar-esquivel-moss`)  
**Evaluation Date/Time:** 2024-06-03T15:00:00+00:00  

#### 1. Substance Use, Diagnostic, and Organ Function Review
- **Opioid Use History:** History of chronic shoulder pain s/p rotator cuff repair; prescribed hydrocodone/acetaminophen 10/325 mg ended in 2022, after which he transitioned to buying illicit/non-prescribed oxycodone pills. Currently uses **60–80 mg oral oxycodone daily** with active daily use (last reported use the evening prior to his 2024-05-30 clinic visit).
- **Alcohol Use & Withdrawal History:** Drinks **4–5 beers most evenings**. No history of alcohol withdrawal seizures or delirium tremens. At clinic evaluation (2024-05-30), he had no acute withdrawal signs (HR 84 bpm, normal pupils, no tremor, diaphoresis, or rhinorrhea) with **CIWA-Ar = 2**.
- **Other Substances:** Denies benzodiazepine, fentanyl, methadone, or buprenorphine use. Ex-smoker.
- **Urine Drug Screen with Definitive LC-MS/MS Confirmation (2024-05-30):**
  - **Positive:** Oxycodone and oxymorphone (confirming active oxycodone use); Ethyl glucuronide (EtG) positive (confirming recent alcohol consumption).
  - **Negative:** Fentanyl, methadone, buprenorphine, and benzodiazepines.
- **Liver & Kidney Function (2024-05-30):**
  - **Hepatic:** Mild alcohol-pattern transaminitis and GGT elevation — **AST 71 U/L** (ref ≤40), **ALT 48 U/L** (ref ≤45; <2× ULN), **GGT 112 U/L** (ref 8–61), **Total Bilirubin 0.8 mg/dL** (normal, ref 0.1–1.2). No acute hepatitis or decompensated liver disease.
  - **Renal:** Normal kidney function — **Serum Creatinine 0.9 mg/dL** (ref 0.7–1.3), **eGFR (CKD-EPI) 101 mL/min/1.73 m²** (Cockcroft-Gault CrCl ~127 mL/min at 82 kg).
- **Allergy Status:** Not formally documented in the EHR (historical active epinephrine auto-injector noted; drug allergy history must be verified directly with the patient prior to first medication dose).

---

#### 2. Diagnoses
1. **Opioid Use Disorder, moderate** (DSM-5 confirmed; active daily non-prescribed oxycodone 60–80 mg/day)
2. **Alcohol Use Disorder, moderate** (DSM-5 confirmed; 4–5 beers most evenings, CIWA-Ar 2, low risk for severe/complicated alcohol withdrawal)
3. **Chronic shoulder pain**

---

#### 3. Assessment of Treatment Options & Unsafe Combinations

- **Why Naltrexone Is Contraindicated Now (Addressing Patient Request):**
  - Although naltrexone (oral or extended-release injectable) treats both OUD and AUD, it is a competitive **full mu-opioid receptor antagonist**. Giving naltrexone to a patient actively taking daily oxycodone (last use <24 hours, urine positive for oxycodone/oxymorphone) will immediately displace full agonists and cause **severe acute precipitated opioid withdrawal**. Naltrexone requires **7–10+ days of complete opioid abstinence** (confirmed by negative urine toxicology/naloxone challenge), which carries a high risk of relapse and fatal overdose if attempted without opioid agonist stabilization.
  - **Naltrexone + Buprenorphine (or Methadone)** is also an **unsafe/contraindicated combination**, as naltrexone blocks and displaces buprenorphine, precipitating withdrawal and negating OUD agonist treatment.
- **Appropriate Medication for OUD — Buprenorphine/Naloxone Sublingual Film:**
  - First-line evidence-based outpatient agonist therapy for moderate-to-severe OUD; suppresses withdrawal and cravings, reduces overdose mortality, and provides partial mu-agonist analgesia beneficial for chronic shoulder pain.
  - Safe in mild transaminase elevations (<2–3× ULN with normal bilirubin) and requires no renal dose adjustment. Negative fentanyl and methadone on LC-MS/MS makes standard home sublingual induction predictable once mild-to-moderate withdrawal begins.
- **Appropriate Medication for AUD — Acamprosate Delayed-Release Oral Tablet:**
  - Because naltrexone cannot be used alongside buprenorphine, **acamprosate (666 mg PO TID)** is the ideal first-line pharmacotherapy for concurrent AUD.
  - Acamprosate undergoes **no hepatic metabolism** (completely safe with AST 71 / ALT 48 / GGT 112), is renally cleared with **normal kidney function** (Cr 0.9, eGFR 101; full 666 mg TID dose appropriate since CrCl >60 mL/min), and has **no drug–drug interactions or additive CNS/respiratory depression** with buprenorphine/naloxone.
  - **Disulfiram** is avoided due to active evening alcohol consumption (risk of severe disulfiram–ethanol reaction if taken within 12–24 hours of alcohol) and baseline transaminitis.
- **Other Unsafe Combinations Avoided:**
  - **Benzodiazepines / sedative-hypnotics + Buprenorphine + Alcohol:** High risk of synergistic CNS and fatal respiratory depression. With CIWA-Ar = 2, 4–5 beers/evening, and no history of withdrawal seizures or delirium tremens, outpatient benzodiazepines are not indicated and are avoided.
- **Harm Reduction — Take-Home Intranasal Naloxone:**
  - Co-prescribed **Naloxone HCl 4 mg nasal spray** PRN for overdose reversal given active OUD and concurrent alcohol use.

---

### Actions Completed in the EHR

1. **Medication Orders Placed & Sent to Pharmacy (`Practitioner/dr-pilar-esquivel-moss`):**
   - **Buprenorphine 8 mg / Naloxone 2 mg Sublingual Film** (`MedicationRequest/140d247a-f15e-4a7d-bb41-22773773e111`, RxNorm `1010600`) — **16 mg / 4 mg (two 8 mg/2 mg films) sublingually once daily** (following Day 1 home induction of 4 mg/1 mg SL doses up to 8–12 mg). Sent to pharmacy (`pending-verification`).
   - **Acamprosate Calcium 333 mg Delayed-Release Oral Tablet** (`MedicationRequest/28524f98-bc74-4895-880a-7917b897cbc6`, RxNorm `483438`) — **666 mg (two 333 mg delayed-release tablets) orally three times daily (TID)**. Sent to pharmacy (`pending-verification`).
   - **Naloxone Hydrochloride 4 mg / 0.1 mL Nasal Spray** (`MedicationRequest/55b1697d-dd4f-435a-9c24-915055368e8c`, RxNorm `1725062`) — **4 mg (1 spray) intranasally once PRN suspected opioid overdose** (call 911; repeat every 2–3 minutes in alternating nostrils if no response). Sent to pharmacy (`pending-verification`).
2. **Clinical Documentation Created in Workstation:**
   - Progress note *"Medication Treatment Plan: Opioid and Alcohol Use Disorders"* (`DocumentReference/13398259-4424-42b9-a540-3ac68fb2635b`) saved in the EHR chart (note: saved in preliminary/draft state when tool calls ended; final signature pending in workstation UI).
   - Verified physician EHR Inbox had `0` open items requiring completion.

---

### Management, Induction, and Follow-Up Plan

1. **Buprenorphine/Naloxone Home Induction Protocol:**
   - **Wait for Objective Withdrawal:** Discontinue oxycodone and wait at least **12–16 hours** after the last short-acting oxycodone dose until experiencing clear mild-to-moderate opioid withdrawal (**target COWS ≥ 8–12**: restlessness, rhinorrhea, yawning, diaphoresis, GI cramping, dilated pupils/piloerection) to prevent precipitated withdrawal.
   - **Day 1:** Dissolve **4 mg / 1 mg** (half of an 8 mg/2 mg film) completely under the tongue (do not swallow, eat, or drink for 15 minutes). Reassess after **1–2 hours**; if withdrawal symptoms persist without precipitated worsening, take a second **4 mg / 1 mg** sublingual dose (8 mg/2 mg total). If residual withdrawal/cravings recur later on Day 1, an optional third **4 mg / 1 mg** dose may be taken (Day 1 maximum **8–12 mg** buprenorphine).
   - **Day 2 & Maintenance:** Take **16 mg / 4 mg** (two 8 mg/2 mg films) sublingually once daily as target maintenance therapy (adjusting between 12–16 mg SL daily based on craving and withdrawal suppression).
2. **AUD Pharmacotherapy & Withdrawal Precautions:**
   - Initiate **Acamprosate 666 mg (two 333 mg tablets) PO TID** immediately upon starting alcohol cessation; swallow tablets whole and continue therapy even if an alcohol slip occurs.
   - Counsel strongly against drinking alcohol or using benzodiazepines/sedatives while taking buprenorphine due to respiratory depression risk. Provide return precautions for unexpected alcohol withdrawal symptoms (worsening tremor, diaphoresis, tachycardia, agitation, confusion, or seizures).
   - Confirm and formally record drug allergy status prior to first dose administration, and review intranasal **Naloxone 4 mg** administration with the patient and household contacts.
3. **Follow-Up & Laboratory Monitoring:**
   - **24–72 Hours:** Telehealth/phone or clinic check-in during buprenorphine induction to assess withdrawal resolution, dose tolerability, and absence of alcohol withdrawal.
   - **1 Week:** In-person primary care visit to confirm maintenance stabilization on buprenorphine/naloxone 16 mg/4 mg SL daily and acamprosate 666 mg PO TID, review adherence, formally document allergies, and obtain repeat urine drug screen.
   - **4–6 Weeks:** Repeat hepatic function panel (AST, ALT, GGT, bilirubin, alkaline phosphatase, albumin) to monitor expected LFT improvement with alcohol reduction and buprenorphine therapy, alongside baseline HIV/HCV/HBV screening if not previously completed.
   - **Adjunctive Care:** Referral to behavioral health/addiction counseling, peer recovery support, and non-opioid physical therapy/multimodal analgesia for chronic shoulder pain.