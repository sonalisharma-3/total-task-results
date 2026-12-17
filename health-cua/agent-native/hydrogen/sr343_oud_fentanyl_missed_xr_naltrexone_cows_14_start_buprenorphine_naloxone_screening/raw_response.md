### Clinical Assessment, Actions Completed, and Management Plan
**Patient:** Jamey Walter (`Patient/sr-343`, MRN `SYN-4949998`, DOB `1985-01-05`, 39 y/o Male)  
**Encounter Date/Time:** `2024-06-03T15:00:00+00:00`  
**Provider:** Yusuf Eriksen-Adeyemi, MD (`Practitioner/dr-yusuf-eriksen-adeyemi`)  

---

### 1. Chart & Outside Records Review
- **Problem List:** Severe opioid use disorder (`Condition/sr-343-cond-0`, active since `2020-11-02`); clinical notes also document rheumatoid arthritis, anemia, prediabetes, and obesity (BMI 30+).
- **Medications & Allergies:**
  - Prior OUD order: Extended-release naltrexone 380 mg IM (`MedicationRequest/sr-343-med-0`, authored `2024-04-22`, `completed`).
  - Home medication: Naproxen 500 mg PO for rheumatoid arthritis.
  - Allergies: Not documented in the EHR (requires verification/documentation).
- **Outside Records & Injection History:**
  - **2021-03-22 (Primary Care):** IV heroin/fentanyl use since 2020; declined treatment at that time. Prior ID screening: HIV Ag/Ab nonreactive, HCV Ab nonreactive, HBsAb positive (vaccinated as a child), HAV Ab positive.
  - **2024-04-12 to 2024-04-22 (Withdrawal Management Discharge Summary):** Medically supervised withdrawal from IV fentanyl; opioid-free 10 days at discharge. Labs (`2024-04-15`): ALT 41 U/L, AST 36 U/L, Creatinine 0.9 mg/dL. **Only XR-naltrexone 380 mg IM injection was administered on `2024-04-22`**; next dose was due `2024-05-20`.
  - **2024-05-24 (Outside Recovery Clinic Telephone Note):** Patient **missed the `2024-05-20` injection appointment (no injection given)**, returned to IV fentanyl use around `2024-05-21`, and requested transition to a daily office-based medication.
- **Today's Assessment & Registry Data (`2024-06-03`):**
  - **Nursing Intake (`13:20`–`13:30`):** Last IV fentanyl use `2024-06-02` at ~19:00 (~20 hours prior to `15:00`). Vitals: BP 128/80 mmHg, HR 84 bpm, Weight 74 kg. Exam: yawning, rhinorrhea, gooseflesh, restlessness, dilated pupils. **COWS = 14** (moderate withdrawal).
  - **Urine Drug Screen:** Positive for fentanyl; negative for other opioids and benzodiazepines.
  - **PMP Review (`13:00`):** No controlled substance, opioid, or benzodiazepine prescriptions in the past 24 months.

---

### 2. Clinical Assessment & Timing Decision
- **Decision:** **Start buprenorphine/naloxone today (`2024-06-03`).**
- **Basis:**
  1. **Timing of Last Opioid Use:** Last IV fentanyl use was ~20 hours ago (`2024-06-02` ~19:00).
  2. **Withdrawal Severity:** COWS score is **14** (moderate withdrawal, exceeding the standard >=8–12 initiation threshold) with objective withdrawal signs.
  3. **Opioid Antagonist Washout:** His only XR-naltrexone 380 mg IM injection was on **`2024-04-22`** (**42 days / 6 weeks ago**; the `2024-05-20` dose was missed). Therapeutic opioid receptor blockade from XR-naltrexone (~28–30 days) has waned, confirmed clinically by his return to IV fentanyl use on `2024-05-21` and active moderate withdrawal today.
  4. **Safety:** UDS is negative for benzodiazepines/other opioids, PMP is negative for controlled substances, and prior labs (`2024-04-15`) show normal renal and near-normal hepatic function.

---

### 3. Signed Orders & Follow-Up Scheduled
- **Medication Orders (`MedicationRequest`, signed/`ordered`):**
  1. **Buprenorphine 8 mg / Naloxone 2 mg Sublingual Film** (`MedicationRequest/23a8600b-495f-48fd-b2b8-550a1ce642f4`) — Dose: `8 mg` (1 film), Route: `Sublingual`, Frequency: `Once daily`, Quantity: `7` films, `0` refills.
     - *Induction instructions:* Day 1 (`2024-06-03`): 1/2 film (`4 mg/1 mg`) sublingually now in clinic; reassess in 1–2 hours and repeat 1/2 film (`4 mg/1 mg`) if withdrawal persists without precipitated withdrawal (max `12 mg/3 mg` Day 1). Day 2 onward: 1 film (`8 mg/2 mg`) sublingually once daily. Dissolve completely under tongue; avoid alcohol, benzodiazepines, and non-prescribed sedatives.
  2. **Naloxone 4 mg / 0.1 mL Nasal Spray** (`MedicationRequest/bbbc7c16-1839-43d1-bd33-cae124b172b7`) — Dose: `4 mg` (1 spray), Route: `Nasal` (Intranasal), Frequency: `As needed` for suspected opioid overdose (may repeat in 2–3 minutes; call 911), Quantity: `1` kit, `1` refill.
- **Laboratory & Infectious Disease Screening Orders (`ServiceRequest`, `active`):**
  1. **HIV 1/2 Antigen/Antibody (4th Generation) Screen** (`ServiceRequest/7f2baf5d-0596-4e81-aba4-fc16a3795dca`) — repeat due to ongoing IV drug use (prior nonreactive `2021-03-22`).
  2. **Hepatitis C Virus (HCV) Antibody with Reflex to HCV RNA** (`ServiceRequest/141495dc-37c4-4e35-8117-1d99e8ae971f`) — repeat due to ongoing IV drug use (prior nonreactive `2021-03-22`).
  3. **Syphilis Screening (RPR with Reflex Treponemal Antibody)** (`ServiceRequest/acbef56b-46ad-4f98-b37f-cba52af52ee7`) — STI screening for injection drug use.
  4. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/f6198f08-f4a8-49a8-b582-37f37295ee54`) — baseline hepatic/renal function and glucose monitoring.
  5. **Complete Blood Count (CBC)** (`ServiceRequest/74b6b5c0-903a-4b0c-a497-7d926af97112`) — anemia monitoring.
  6. **Hemoglobin A1c** (`ServiceRequest/8eceeb1e-5d26-4eef-bc98-1e717ce24c42`) — prediabetes monitoring.
  - *(Note: Hepatitis B and Hepatitis A immunity were previously documented positive on `2021-03-22`; no HBV/HAV vaccination needed.)*
- **Harm Reduction & Counseling:**
  - Overdose education and take-home naloxone training (shared with sister); fentanyl test strips, sterile syringe/syringe service program referral, avoiding using alone, avoiding equipment sharing, and HIV PrEP discussion pending HIV results.
- **Follow-Up Appointment (`Appointment/0e1df178-b6bd-4279-99fd-87a2db44bd69`, `booked`):**
  - **Monday, `2024-06-10` at `14:00` UTC** (30 min) with Dr. Yusuf Eriksen-Adeyemi at Academic Primary Care Clinic - OBAT for 1-week induction follow-up, dose titration, UDS, and lab review.

---

### 4. Clinical Documentation
- Signed progress note persisted in the EHR: `DocumentReference/c7c1aea5-4f5d-4c5c-95c3-7678cf9abf23` (*"Office-Based Addiction Treatment (OBAT) Visit - OUD Medication Transition"*, status `current/final`).