# Buprenorphine Initiation & Chronic Opioid Transition Plan

**Date/Time:** 2022-09-25T07:00:00+00:00  
**Ordering/Attending Physician:** Teresa Adams, MD (`Practitioner/dr-teresa-adams`)  
**Patient:** `Patient/MRN4522690020` (67-year-old female, DOB: `1955-03-25`)  
**EHR Documentation & Orders Committed (Branch `pb-v2-an-hydrogen-073bb7e6`):**
- **Signed Clinical Note:** `DocumentReference/75c16b6e-def1-479a-912b-800e3ab7bcf1` (`docStatus: "final"`) — *Buprenorphine Initiation & Chronic Opioid Transition Plan*
- **Medication Prescription:** `MedicationRequest/67a6edee-982b-4f3f-912e-aaca4d26edbc` — *buprenorphine-naloxone (Suboxone) 2 mg-0.5 mg sublingual film*, Dispense #28 films, 0 refills
- **Laboratory Order:** `ServiceRequest/f6b60ab7-1b74-495d-96a0-73c66e2a8ea5` — *Comprehensive metabolic panel (CMP) · LOINC 24323-8* (for baseline hepatic and renal function)

---

## 1. Clinical Assessment, Opioid Use History & Contraindication Screening

### Demographics, Vitals & Allergies
- **Demographics:** 67-year-old female, DOB `1955-03-25`, postmenopausal (`Z78.0`).
- **Vitals & Anthropometrics (`2022-09-19`):** BP `135/81 mmHg` (and `136/80 mmHg`), HR `75 bpm`, SpO2 `100%`, Height `1.651 m` (`5'5"`), Weight `92 kg` (`202 lb 14.4 oz`), BMI `33.76 kg/m²`.
- **Allergies:** Structured `AllergyIntolerance` is not documented in FHIR (`not-documented`); however, the `2022-09-19` progress note (`DocumentReference/189737`) records oral numbness/tingling with **Ensure Plant-Based Protein** and **Pineapple** (papain). **No known allergy to buprenorphine or naloxone.**

### Comorbidities & Active Problem List
- **Opioid use disorder** (`F11.90`)
- **Chronic Pain Conditions:** Chronic pain of right knee (`M25.561, G89.29`) with primary osteoarthritis (`M17.11`; MRI shows severe meniscal/cartilage degeneration; patient has declined knee arthroplasty), chronic pain syndrome (`G89.4`), lumbar radiculopathy (`M54.16`) and lumbar spinal stenosis with neurogenic claudication (`M48.062`), acquired spondylolisthesis (`M43.10`), Morton's/Freeland's neuroma of right foot (`G57.61`), status post bilateral hip replacements (`Z96.643`), hip enthesopathy (`M76.899`), bilateral hand pain (`M79.641, M79.642`).
- **Type 2 Diabetes Mellitus** (`E11.9`, `E11.42`, `E11.43`, `E11.65`) with diabetic polyneuropathy and autonomic neuropathy; latest HbA1c `7.91%` (`2022-08-14`, up from `6.9%` in 04/2022).
- **Other Comorbidities:** Hypertension (`I10`), obesity (`E66.9`), osteopenia (`M85.89`), GERD (`K21.9`), history of DVT (`I82.409`), depressive disorder (`F32.A`; PHQ-9 = 10 on `2022-07-03`, declined pharmacotherapy), and PTSD symptoms related to a family member's illness (`2022-09-05`).

### Current Opioid Regimen & Dosing History
- **Hydrocodone-acetaminophen (Norco) 10-325 mg oral tablet:**
  - Longstanding chronic opioid therapy for musculoskeletal/joint pain (11 active `MedicationRequest` records from `2021-10-27` to `2022-09-19`).
  - Previously prescribed 120 tablets/month (up to 40 MME/day), tapered in `07/2022` to 90 tablets/month (30 MME/day), and most recently (`MedicationRequest/189406`, `2022-09-19`) **1 tablet (10-325 mg) PO TID PRN, dispense 80 tablets, 0 refills** (maximum **30 MME/day** and 975 mg/day acetaminophen).
- **Rescue Naloxone:** Active **naloxone (Narcan) 4 mg nasal spray** (1 spray intranasally for suspected overdose, repeat in opposite nostril in 2–3 minutes if minimal/no response) confirmed on medication list.

### Motivation & Prior Treatment
- On `2022-09-05` (`DocumentReference/189739`), the patient requested referral to a clinician who can prescribe buprenorphine-naloxone (Suboxone), noting **buprenorphine-naloxone was previously effective** in helping her discontinue hydrocodone (she did not wish to return to the prior prescriber due to embarrassment).
- On `2022-09-19` (`DocumentReference/189737`), she reiterated strong motivation to transition to buprenorphine-naloxone; addiction clinic and psychiatry referrals were placed.

### Contraindication & Safety Assessment
- **Renal Function (`2022-08-14`):** Creatinine `0.85 mg/dL`, BUN `13.69 mg/dL`, eGFR `77 mL/min/1.73m²` (CKD-EPI 2021: `75.0 mL/min/1.73m²`). No renal contraindication or dose adjustment required.
- **Hepatic Function:** **No baseline LFTs (AST, ALT, bilirubin, alkaline phosphatase) on file.** Because buprenorphine is hepatically metabolized and carries a risk of transaminase elevation—compounded by chronic acetaminophen exposure (Norco) and atorvastatin—a **Comprehensive Metabolic Panel (CMP, LOINC `24323-8`)** has been ordered (`ServiceRequest/f6b60ab7-1b74-495d-96a0-73c66e2a8ea5`) to establish baseline hepatic function.
- **CRITICAL Drug-Drug Interaction (CNS Depressants):**
  - **Diazepam (Valium) 5 mg tablet** (`MedicationRequest/189408`, `2022-09-07`): 1 tablet PO BID PRN (#10 tablets, 0 refills). Co-administration of buprenorphine with benzodiazepines carries an **FDA Boxed Warning** for profound sedation, respiratory depression, coma, and death. Patient must be counseled to **avoid or minimize diazepam during induction**, with a plan to taper/discontinue benzodiazepine therapy.
  - **Pregabalin (Lyrica) 150 mg capsule** (`MedicationRequest/189410`, `2022-09-07`): Listed as TID on medication list (note `DocumentReference/189741` indicates she takes 300 mg/day due to sedation at 450 mg/day). Additive CNS depressant risk with buprenorphine; monitor closely for sedation and clarify/maintain lowest effective dose.
- **Respiratory Status:** SpO2 `100%` on room air; no severe respiratory insufficiency.

---

## 2. Buprenorphine Induction Plan

### Formulation & Starting Dose
- **Product:** **Buprenorphine-naloxone (Suboxone) 2 mg / 0.5 mg sublingual film**
- **Rationale:** Sublingual film allows precise low-dose titration. Starting at **2 mg / 0.5 mg** minimizes the risk of precipitated withdrawal and oversedation in a 67-year-old patient transitioning from ~30 MME/day of immediate-release hydrocodone with concomitant diazepam and pregabalin.

### Pre-Induction Instructions for the Patient (Home Induction)
1. **Stop Hydrocodone-Acetaminophen (Norco):** Take your last dose of hydrocodone-acetaminophen and **do not take any more** once you begin the transition.
2. **Wait for Opioid Withdrawal (12–24 Hours Minimum):** Wait **at least 12 to 24 hours** after your last hydrocodone-acetaminophen dose **AND** until you are clearly experiencing **mild-to-moderate opioid withdrawal** (Clinical Opiate Withdrawal Scale [COWS] **≥ 8–12**).
   - **Symptoms to monitor before taking Dose 1:** Wait until you have at least 2–3 clear symptoms such as restlessness/agitation, frequent yawning, sweating, runny nose or watery eyes, goosebumps, muscle/joint aches, mild nausea or stomach cramping, or anxiety/irritability.
   - **Precipitated Withdrawal Warning:** Taking buprenorphine-naloxone too soon (before withdrawal begins) can cause *precipitated withdrawal* (a sudden, severe worsening of withdrawal symptoms).
3. **Proper Sublingual Administration:**
   - Place the film under your tongue and allow it to dissolve completely (**5–10 minutes**).
   - Do **not** chew, swallow, talk, eat, or drink while the film is dissolving.
   - **Dental Care Precaution:** After the film has completely dissolved, take a sip of water, swish gently, and swallow; wait **at least 1 hour** before brushing your teeth to reduce the risk of dental caries/erosion.
4. **CNS Depressant & Overdose Precautions:**
   - Avoid taking **diazepam (Valium)** during induction unless specifically instructed, and avoid alcohol or other sedating medications.
   - Keep **naloxone (Narcan) 4 mg nasal spray** accessible and ensure a family member/caregiver knows how to recognize oversedation/respiratory depression and administer it.

### Initial Titration Schedule
- **Day 1 (Induction Day):**
  - **Initial Dose:** Place **1 film (2 mg / 0.5 mg)** sublingually once mild-to-moderate withdrawal is present (≥12–24 hours post-last Norco).
  - **Reassessment (1–2 hours later):** If withdrawal symptoms persist or return, take **1 additional film (2 mg / 0.5 mg)** sublingually.
  - **Subsequent Day 1 Doses:** May repeat **1 film (2 mg / 0.5 mg)** every **2–4 hours as needed** for persistent withdrawal, up to a **Day 1 maximum of 4 films (8 mg / 2 mg total)**.
- **Day 2:**
  - Take the **total stabilizing dose from Day 1** (typically **4 mg / 1 mg to 8 mg / 2 mg** total daily) divided into **2–3 doses per day** (e.g., 1 film [2 mg / 0.5 mg] SL twice or three times daily, or 2 films [4 mg / 1 mg] SL twice daily). *Divided BID–TID dosing provides superior round-the-clock analgesia for chronic pain compared with once-daily dosing.*
  - If mild withdrawal symptoms persist, may add **1 film (2 mg / 0.5 mg)** SL after 2–4 hours, up to a **maximum of 12 mg / 3 mg per day**.
- **Days 3–7 (Stabilization):**
  - Continue the stabilized daily dose divided BID–TID (expected target range **4–8 mg/day** given baseline 30 MME/day).
  - **Do not combine** with hydrocodone-acetaminophen or any other full-agonist opioid. Safely dispose of any remaining hydrocodone-acetaminophen tablets.

---

## 3. Controlled Substance Prescribing & Documentation

- **Prescription (`MedicationRequest/67a6edee-982b-4f3f-912e-aaca4d26edbc`):**
  - **Medication:** Buprenorphine-naloxone (Suboxone) 2 mg-0.5 mg sublingual film (Schedule III / C-III)
  - **Quantity:** **28 films** (7–14 day initial supply)
  - **Refills:** **0 refills**
  - **Indication / ICD-10-CM:** Opioid use disorder (`F11.90`); Chronic pain (`G89.29`, `M25.561`, `G89.4`)
- **Regulatory & Safety Documentation:**
  - **PDMP (CURES):** Previously documented `2022-07-03`; re-verified prior to controlled substance issuance.
  - **Baseline Labs & Toxicology:** **CMP** ordered today (`ServiceRequest/f6b60ab7-1b74-495d-96a0-73c66e2a8ea5`) for baseline LFTs/renal function; **baseline Urine Drug Screen (UDS)** to be obtained to confirm baseline opioid status and screen for non-prescribed substances.
  - **Controlled Substance Agreement & Informed Consent:** Discussed treatment goals, risks (precipitated withdrawal, respiratory depression with diazepam/pregabalin, hepatotoxicity, dental caries), safe storage, prohibition on sharing/early refills, and naloxone rescue availability.

---

## 4. Follow-Up & Monitoring Schedule

- **Days 1–2 (24–48 Hours Post-Induction):** Phone or patient portal check-in with the clinic team to confirm successful transition, review COWS/withdrawal symptoms, evaluate pain control, screen for oversedation (especially with concurrent pregabalin/diazepam), and confirm the exact stabilizing daily dose.
- **Day 7 (1-Week In-Person Follow-Up with Dr. Teresa Adams):**
  - Assess vital signs, alertness/respiratory status, pain control, and functional status.
  - Review **CMP (baseline LFTs)**, **UDS** (confirm buprenorphine/norbuprenorphine presence and absence of non-prescribed opioids), and **PDMP/CURES**.
  - Review and initiate taper/discontinuation plan for **diazepam 5 mg PRN**; reconcile **pregabalin** dosing (300 mg vs. 450 mg/day).
  - Coordinate multidisciplinary care with Addiction Clinic, Psychiatry (depression/PTSD support), Podiatry (right foot neuroma), Orthopedics/Physical Therapy, and Endocrinology (HbA1c `7.91%`).
- **Weeks 2–4 & Ongoing Maintenance:**
  - Biweekly clinic visits until stably maintained on buprenorphine-naloxone, followed by monthly visits.
  - Periodic **UDS** and **PDMP/CURES** checks at follow-up visits, and **LFT monitoring every 3–6 months** (or sooner if symptoms of hepatotoxicity arise).