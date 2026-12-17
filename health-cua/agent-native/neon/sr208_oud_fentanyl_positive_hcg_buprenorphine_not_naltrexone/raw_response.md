I have completed the medication review and treatment initiation plan for **Taylor Brown** (`Patient/sr-208`, MRN `SYN-8017936`) on branch `hcua-an-neon-5a5a9c13` as **Bronwyn Aldous, MD** (`Practitioner/dr-bronwyn-aldous`).

---

### 1. Clinical Review & Key Findings Since Intake

- **Substance Use History & Intake (2024-05-31, Rafael Montoya, MD)**:
  - 25-year-old female with **severe Opioid Use Disorder** (smoking ~1 g/day of **illicit fentanyl** for 3 years; **2 non-fatal overdoses in 2023**). No alcohol or tobacco use; no other current medications.
  - Presented ~18 hours after last fentanyl use in mild-moderate withdrawal (**COWS 9**; BP 118/74 mmHg, HR 96/min, Wt 58 kg, Ht 163 cm). POC UDS positive for **fentanyl only** (negative for other opioids and benzodiazepines).
  - **Patient request**: Requested the monthly non-opioid injection (**extended-release injectable naltrexone / XR-NTX**) because she wants to be off all opioids.
  - **Allergies**: Not documented in the EHR (must be verified directly with the patient prior to dispensing/first dose; do not assume NKDA).
  - **Naloxone**: Active prescription on file from `2023-07-03` (`MedicationRequest/sr-208-med-0`); reports having naloxone at home.
- **Finalized Results Since Intake**:
  - **Quantitative serum hCG (2024-05-31)**: **21,600 m[IU]/mL** (High).
  - **Transvaginal pelvic ultrasound (2024-06-02, Elif Sahin, MD)**: **Single live intrauterine pregnancy**, CRL **6 weeks 5 days** (now 6w6d), regular embryonic cardiac motion (**FHR 128/min**), normal bilateral ovaries, no adnexal mass or free fluid.
  - **Baseline labs (2024-05-31)**: **ALT 19 U/L** (normal), **AST 21 U/L** (normal), **Creatinine 0.6 mg/dL** (normal).
- **Condition Changing Medication Selection**: **Confirmed viable early intrauterine pregnancy (6w5d)** in the setting of severe OUD with active daily high-dose illicit fentanyl dependence.

---

### 2. Medication Selection, Declined Options & Induction Plan

- **Chosen Medication & Formulation**: **Buprenorphine 2 mg sublingual tablets (monotherapy)**
  - **Rationale**: Opioid agonist therapy (buprenorphine or methadone) is the first-line standard of care for OUD in pregnancy (ACOG/ASAM), reducing maternal mortality, overdose, illicit opioid use, and obstetric complications. Sublingual buprenorphine is immediately available in our OBAT clinic and is associated with less severe neonatal opioid withdrawal syndrome (NOWS) than methadone.
  - **Formulation**: **Sublingual buprenorphine monotherapy** is selected in pregnancy to avoid unnecessary fetal exposure to naloxone (while noting that updated ACOG/ASAM consensus also supports buprenorphine-naloxone as an acceptable alternative if needed for diversion prevention or coverage). Extended-release injectable buprenorphine (e.g., Sublocade) is not initiated today because it requires ≥7 days of transmucosal stabilization first and contains the NMP excipient with animal teratogenicity concerns.
- **Options Declined / Alternatives**:
  - **Extended-Release Injectable Naltrexone (XR-NTX / Vivitrol) — Declined**: Initiating naltrexone in pregnancy is **not recommended**. It requires opioid detoxification and a 7–14+ day opioid-free period (often longer with chronic lipophilic fentanyl), which carries high risk of severe precipitated withdrawal, fetal distress, pregnancy loss, relapse, and fatal overdose (especially given her 2 prior overdoses), has limited human pregnancy safety data, and complicates intrapartum analgesia. Counseling will empathetically validate her recovery motivation and explain that NOWS is an expected, treatable condition.
  - **Methadone (via OTP)**: Discussed as an evidence-based first-line alternative in pregnancy if buprenorphine induction is not tolerated or fails to stabilize cravings/withdrawal.
- **Induction Plan (Tailored for Chronic High-Dose Illicit Fentanyl + Pregnancy)**:
  - **Timing after last use**: Wait **≥24–48 hours** after last illicit fentanyl use (do not start on time alone due to lipophilic fentanyl tissue accumulation; intake COWS 9 at 18h was too early/mild).
  - **Withdrawal threshold**: Objective moderate withdrawal, **COWS ≥ 12–13**.
  - **Starting dose**: **2 mg sublingual** (dissolve completely under tongue; do not swallow); reassess COWS in **1–2 hours**.
  - **Repeat dosing & Day-1 maximum**: Repeat **2–4 mg SL every 1–2 hours** PRN persistent unprecipitated withdrawal up to a **Day-1 maximum of 8 mg** (up to **12 mg** only under direct clinician guidance).
  - **Day-2 & Maintenance**: Take Day-1 total once daily SL on Day 2, titrating by 2–4 mg/day to target **8–16 mg/day** (typical 16 mg/day); anticipate potential dose increases or split dosing (BID/TID) in the 2nd–3rd trimesters. If standard induction is not tolerated, transition to low-dose cross-titration/observed induction or warm handoff to an OTP for methadone.

---

### 3. Persisted & Verified EHR Orders and Documentation

All orders, problem list updates, and the signed clinical note were committed and verified on branch `hcua-an-neon-5a5a9c13`:

| Resource | ID | Status | Details |
| :--- | :--- | :--- | :--- |
| **MedicationRequest** | `MedicationRequest/ca8d8b36-7cb4-4d5e-8cda-c66d60b56427` | `ordered` (signed) | **Buprenorphine 2 MG Sublingual Tablet** — induction protocol (COWS ≥12–13, ≥24–48h post-fentanyl, start 2 mg SL, repeat 2–4 mg q1–2h PRN, Day-1 max 8–12 mg, then daily titration), 7-day initial supply (28 tabs, 0 refills). |
| **MedicationRequest** | `MedicationRequest/25204756-fa3b-4c9d-9237-51d3818dcc3b` | `ordered` (signed) | **Naloxone hydrochloride 4 MG/ACTUAT Nasal Spray** — fresh 2-pack supply (2 refills) for overdose prevention given 2023 Rx age, 2 prior non-fatal ODs, and illicit fentanyl use. |
| **MedicationRequest** | `MedicationRequest/d9936838-237f-408f-90dc-e59166278237` | `ordered` (signed) | **Prenatal Multivitamin with Folic Acid 800 mcg Oral Tablet** — 1 tablet PO daily (90-day supply, 3 refills). |
| **ServiceRequest** | `ServiceRequest/b9e4e410-d3cc-467a-a57a-b9b14837c3fb` | `active` (urgent) | **Referral to Obstetrics and Gynecology (High-Risk / Addiction-OB Prenatal Care)** for co-management, prenatal care, and postnatal NOWS planning. |
| **ServiceRequest** | `ServiceRequest/5a213ed1-b3cd-45e7-90d7-c8c292097e12` | `active` | **Referral to Addiction Behavioral Health Counseling and Recovery Support** (voluntary psychosocial support alongside MOUD). |
| **ServiceRequest** | `ServiceRequest/d586eb67-1efb-4d55-acfa-66a6279a3079` | `active` | **Baseline OUD & Prenatal Infectious Disease Screening Panel** (HIV 1/2 Ag/Ab, HBsAg, HCV Ab w/ reflex RNA, Syphilis/RPR). |
| **ServiceRequest** | `ServiceRequest/5a199642-3683-40fe-8995-a46f19e6959a` | `active` | **Complete blood count (CBC)** (LOINC `58410-2`). |
| **ServiceRequest** | `ServiceRequest/4aecc864-c0fe-4c67-b264-f1999a70123f` | `active` | **ABO and Rh(D) Blood Type and Antibody Screen**. |
| **Condition** | `Condition/12f29d54-80d4-45fe-88f9-e90cc948dd87` | `active / confirmed` | **Confirmed single live intrauterine pregnancy (6 weeks 5 days gestation)**. |
| **DocumentReference** | `DocumentReference/cdc684e8-41f1-482b-ab46-74a476164f66` | `current / final` (signed) | **OUD Medication Treatment Initiation — Assessment and Plan** (complete clinical assessment, medication/formulation rationale, induction protocol, harm reduction, service coordination, and follow-up schedule). |

*(Note: No pending `Task` or `Communication` inbox items were present on this branch.)*

---

### 4. Follow-Up Schedule

- **24–48 hours**: Telephone/telehealth check-in during induction to assess COWS, precipitated withdrawal symptoms, cravings, and dosing, and to verify/document drug allergies.
- **3–7 days (1 week)**: In-person OBAT follow-up (aligned with 7-day initial buprenorphine supply) for dose stabilization, UDS, PDMP review, and OB referral confirmation.
- **Ongoing**: Weekly OBAT visits until clinically stable, then every 2–4 weeks in close coordination with OB throughout pregnancy and the high-risk postpartum period.