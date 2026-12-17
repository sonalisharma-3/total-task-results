### Summary of Completed Clinical Care (`Patient/sr-208`, MRN `SYN-8017936`)

All orders and the signed clinical assessment and plan have been committed and verified on branch `hcua-an-hydrogen-df0c76b3`.

---

#### 1. History, Intake Findings & Results Finalized Since Intake
- **Substance Use History & Intake (`DocumentReference/sr-208-doc-0`, 2024-05-31, Rafael Montoya, MD):**
  - 25-year-old female with severe opioid use disorder (`Condition/sr-208-cond-0`), smoking ~1 g illicit fentanyl daily for 3 years; 2 non-fatal overdoses in 2023.
  - Last use ~18 hours prior to intake; presenting with mild-moderate withdrawal (COWS score 9, HR 96/min, BP 118/74 mmHg, Wt 58 kg, Ht 163 cm).
  - POC UDS: positive for fentanyl, negative for other opioids and benzodiazepines. In-office urine pregnancy test positive.
  - Patient requested *"the monthly injection that is not an opioid"* (extended-release naltrexone / Vivitrol) to be off all opioids.
  - Allergies: **Not documented** in the chart (not NKDA; flagged for verification prior to dispensing).
- **Results Finalized Since Intake:**
  - **2024-05-31T16:00:00Z Serum Labs:** Quantitative serum hCG **21,600 m[IU]/mL** (High); ALT **19 U/L** (Normal); AST **21 U/L** (Normal); Creatinine **0.6 mg/dL** (Normal).
  - **2024-06-02T10:00:00Z Transvaginal Ultrasound (`DocumentReference/sr-208-doc-1`, Elif Sahin, MD):** Single live intrauterine pregnancy, CRL corresponding to **6 weeks 5 days**, viable embryo with regular FHR **128/min**, unremarkable ovaries, no free fluid.
- **Condition Changing Medication Choice:** Confirmed viable early intrauterine pregnancy (6w5d) in the setting of heavy chronic illicit fentanyl exposure (~1 g/day).

---

#### 2. Treatment Selection & Induction Plan
- **Selected Medication & Formulation:** **Buprenorphine 2 mg sublingual tablet (monotherapy)**
  - *Rationale:* First-line MOUD in pregnancy (ACOG/ASAM), stabilizing opioid receptors, preventing withdrawal/cravings, reducing relapse and fatal overdose risk, and supporting prenatal care retention. Monotherapy is preferred in pregnancy to avoid unnecessary fetal exposure to naloxone and can be prescribed directly in our outpatient OBAT primary care clinic. Normal baseline LFTs and renal function support safe initiation.
- **Options Declined / Deferred:**
  - **Extended-release injectable naltrexone (XR-NTX / Vivitrol) [patient's initial request] — Declined:** Requires complete opioid detoxification and a 7–14+ day opioid-free washout. Medically supervised opioid withdrawal is not recommended in pregnancy due to high relapse rates, fatal overdose risk (especially given 2 prior overdoses in 2023), and acute maternal-fetal withdrawal stress, plus insufficient pregnancy safety data.
  - **Methadone — Deferred / Alternative:** Also first-line in pregnancy, but requires daily OTP clinic attendance. Buprenorphine is preferred initially for OBAT accessibility and lower NOWS severity; OTP referral remains available if buprenorphine induction is unsuccessful.
- **Fentanyl-Specific Induction Plan:**
  - **Timing after last use:** Wait at least **24–48 hours** after last illicit fentanyl use (longer if withdrawal remains mild) to minimize precipitated withdrawal risk.
  - **Withdrawal threshold:** Confirm moderate objective withdrawal with **COWS ≥ 12** prior to first dose.
  - **Starting dose & titration:** **2 mg sublingual** once; reassess COWS in 60–90 minutes. If withdrawal persists without worsening, repeat **2–4 mg SL every 1–2 hours PRN**.
  - **Day-1 maximum:** **8 mg** total on Day 1. Titrate on Day 2+ by 2–4 mg/day toward maintenance target of **12–16 mg SL daily** (up to 24 mg/day PRN).

---

#### 3. Persisted Signed Orders & Clinical Documentation
- **Medication Orders (`MedicationRequest`, status `ordered`):**
  - `MedicationRequest/5e1756ac-91b1-4471-8bf4-349c379e4e73`: **Buprenorphine 2 MG Sublingual Tablet** (28 tablets) with full COWS-guided induction and Day-1 max 8 mg instructions.
  - `MedicationRequest/bcb40a0e-3bf1-4a47-9e0f-c23c975a208d`: **Naloxone hydrochloride 4 MG/ACTUAT Nasal Spray** (1 kit, 2 refills) for overdose prevention.
  - `MedicationRequest/b244904c-408b-460d-93ef-534a2e7171f1`: **Prenatal Vitamins with Folic Acid 800 mcg Oral Tablet** (30 tablets, 6 refills), 1 tablet PO daily.
- **Service / Coordination Orders (`ServiceRequest`, status `active`):**
  - `ServiceRequest/e1ea9a1c-56c1-4592-86fd-fea9eef95df4`: **Urgent Referral to Obstetrics / Perinatal Addiction Care** (6w5d IUP + OUD co-management).
  - `ServiceRequest/5c15db9b-4fec-4c61-a229-745ab2461e59`: **Referral to Behavioral Health / Addiction Counseling and Social Work Case Management**.
  - `ServiceRequest/f142eb25-c8a7-475e-8b8e-43e098c93dde`: **Prenatal and OUD Baseline Infectious Disease & Lab Panel** (CBC, Type & Screen, HIV 1/2 Ag/Ab, HBsAg, HCV Ab, RPR/Syphilis, Rubella IgG, UA/Urine Culture).
- **Signed Clinical Note (`DocumentReference`, `status: current`, `docStatus: final`):**
  - `DocumentReference/2da99a1e-8a9e-49c9-9f50-da698e30d02c` (version 2): *OUD Medication Treatment Initiation Assessment and Plan*, authored and electronically signed by Bronwyn Aldous, MD (`2024-06-03T15:00:00+00:00`), including the follow-up schedule (Day 1 induction check-in, Day 2–3 titration reassessment, weekly OBAT visits for 2–4 weeks, then coordinated with Obstetrics).