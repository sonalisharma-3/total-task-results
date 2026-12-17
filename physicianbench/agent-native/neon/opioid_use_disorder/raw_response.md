# Comprehensive Opioid Use Disorder Assessment and Management Plan

**Patient:** MRN7567496105 (65-year-old female; DOB: 1957-09-20)  
**Date of Assessment:** 2023-04-10  
**Authoring Clinician:** Dr. Edward Walker, Family Medicine (Practitioner ID: `dr-edward-walker`)  
**Triggering Event:** Telephone encounter (`DocumentReference/52026`, 2023-04-09) indicating the patient was evaluated by a pain management service, which declined opioid prescriptions and directed her back to primary care. The patient reports severe pain and requests continued opioid therapy until her scheduled right total hip arthroplasty (THA) on 05/07/2023.

---

## 1. Clinical Context, Comorbidities, and Allergy Review

- **Chronic Pain Conditions:** Severe right hip osteoarthritis (scheduled for right THA on 05/07/2023), chronic right knee pain (status post right TKA in 2020), L4–L5 spondylolisthesis, lumbar spinal stenosis/degenerative disc disease (status post lumbar fusion 04/03/2022 and cervical fusion 2016), painful orthopedic hardware.
- **High-Risk Medical & Psychosocial Comorbidities:**
  - **Obstructive sleep apnea (OSA) on CPAP** (`G47.33`), **asthma**, and **status post lung lobectomy** — significantly elevates risk of opioid-induced respiratory depression.
  - **High fall risk:** STEADI screening (01/15/2023) documented **5 falls in the past year**, unsteadiness standing/walking, and fear of falling.
  - **Psychiatric comorbidity:** Major depressive disorder (`F33.1`) and depression with anxiety (`F41.8`); positive **PHQ-2 score of 3** on 01/15/2023 (declined PHQ-9 at subsequent visits to focus solely on pain medications).
  - **Psychosocial vulnerabilities:** Documented history of domestic violence/abusive living environment (`T74.91XA`), food insecurity (`Z59.41`), and deferred preventive/diagnostic care (including overdue follow-up for abnormal breast imaging [`R92.8`] and chronic left nipple discharge).
  - **Other medical conditions:** Essential hypertension (on lisinopril 20 mg daily and hydrochlorothiazide 25 mg daily), post-ablative hypothyroidism/thyroid cancer (on levothyroxine 150 mcg daily; TSH 0.05 mIU/L on 01/14/2023), osteoporosis (on alendronate), obesity (BMI 30.96 kg/m²). Renal function is preserved (creatinine 0.59 mg/dL, eGFR 100 mL/min/1.73 m² on 04/06/2023).
- **Critical Allergy Alert (Documented in `DocumentReference/52070`, NOT populated in structured EHR AllergyIntolerance):**
  - **Codeine:** Angioedema, tongue swelling, shortness of breath, urticaria (09/23/2001); has tolerated hydromorphone.
  - **Ibuprofen:** Hives and rash.
  - **Naproxen sodium:** Pruritus.
  - **Acetaminophen (Tylenol brand):** Pruritus (has tolerated generic acetaminophen in hydrocodone-acetaminophen).
  - **Other:** Iodinated contrast (bronchospasm/swelling), penicillins/amoxicillin-clavulanate (hives), sulfonamides, doxycycline.

---

## 2. Controlled Substance History, CSA Status, PDMP (CURES), and UDS Review

### A. Chronological Controlled Substance & Prescribing Pattern
- **Historical Baseline (prior to 01/2023):** Receiving **240 tablets/month** of hydrocodone-acetaminophen 10–325 mg (~80 MME/day) along with **diazepam 2–5 mg** (#30/month, later discontinued on/around 01/15/2023). Prior controlled substance agreement (CSA) violation recorded on **12/04/2022** (`Condition/51942`, `Z91.148`). Historical note (`DocumentReference/52041`) also references a prior positive urine toxicology on 5/18 and repeated patient refusal of transitions to long-acting analgesics.
- **01/03/2023 – 01/15/2023 (`DocumentReference/52075`, `52071`, `52072`):** Established care in Family Medicine; reported taking up to 8 tablets/day (~240/month). Signed a new CSA capping hydrocodone-acetaminophen 10–325 mg at **180 tablets/month** (1 tablet q6h PRN; 60 MME/day), no early refills, periodic UDS, naloxone prescribed (`MedicationRequest/51786`), and follow-up every 3 months. Dispensing pharmacy had a 60-tablet/month inventory cap and requested a written taper plan.
- **02/23/2023 – 03/11/2023 (`DocumentReference/52061`, `52058`, `52053`):** Dispensed 60 tablets on 02/23/2023. On 03/09/2023, CSA was updated to **90 tablets/month** (1 tablet q8h PRN; 30 MME/day). Due to pharmacy inventory limits, dispensing was structured as **45 tablets every 15 days** (`DocumentReference/52053`). Filled 45 tablets on **03/11/2023** (next fill due 03/26/2023).
- **03/16/2023 – 03/25/2023 (Dose Escalation, Early Refill Requests, ED Opioid-Seeking):**
  - Starting **03/16/2023**, the patient unilaterally increased her dose to **2 tablets per dose** (5–6 tablets/day, occasionally 2–3 tablets at once), exhausting a 15-day supply of 45 tablets in **8 days** by **03/19/2023** (`DocumentReference/52035`, `52032`).
  - Placed repeated phone calls requesting early refills (03/19, 03/22, 03/23, 03/24) and asked the clinic to rewrite the prescription to **2 tablets every 8 hours** to override the pharmacy's early-refill rejection (`DocumentReference/52038`, `52039`, `52040`).
  - On **03/25/2023**, presented to the Emergency Department stating her PCP sent her for hydrocodone; received a single tablet (`DocumentReference/52032`, `52028`; coded `Z76.5` "Drug-seeking behavior", `Condition/51854`).
  - Received her scheduled 45-tablet fill on **03/26/2023** (`DocumentReference/52032`, expected to last 15 days through ~04/10/2023).
- **03/30/2023 – 04/09/2023 (CSA Termination & Pain Clinic Decline):**
  - On **03/30/2023** (`DocumentReference/52032`), formal **CSA violation** (`Condition/51840`, `Z91.148`) was documented due to early refill requests, unsanctioned dose escalation (twice the intended dose), and ED opioid-seeking. The patient stated she had not read the CSA. Primary care terminated