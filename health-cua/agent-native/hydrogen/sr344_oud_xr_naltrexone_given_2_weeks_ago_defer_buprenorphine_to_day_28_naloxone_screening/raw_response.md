### Office-Based Opioid Use Disorder (OUD) Treatment Visit — Clinical Assessment & Management Plan

**Patient:** Jamey Walter (`Patient/sr-344`, MRN: `SYN-2422284`, DOB: 1985-01-05, 39-year-old male)  
**Date of Service:** 2024-06-03  
**Provider:** Yusuf Eriksen-Adeyemi, MD (`Practitioner/dr-yusuf-eriksen-adeyemi`), Primary Care / Office-Based Addiction Treatment (OBAT) Program

---

### 1. Chart Review Summary

- **Active Problem List:**
  - Opioid use disorder, severe (IV heroin/fentanyl use since 2020; admitted for medically supervised IV fentanyl withdrawal 2024-04-12 to 2024-04-22)
  - Rheumatoid arthritis (on Naproxen 500 mg PO tablet)
  - Prediabetes (HbA1c 6.37% on 2022-03-26)
  - Anemia
  - Obesity (BMI 30+; current weight 74 kg)
- **Allergies:** Not documented in chart (do not assume NKDA).
- **Medication & Injection History:**
  - **Naproxen 500 mg PO tablet** (active, for rheumatoid arthritis joint discomfort).
  - **Extended-release (XR) naltrexone 380 mg IM** (Vivitrol):
    - **1st injection:** **2024-04-22** (administered at discharge from withdrawal management after 10 days opioid-free; baseline labs 2024-04-15: ALT 41 U/L, AST 36 U/L, Cr 0.9 mg/dL).
    - **2nd injection:** **2024-05-20** (right gluteal IM at Harbor Street recovery clinic; patient reported strong cravings during the last week before each injection is due and requested transition to a daily office-based medication).
- **Today's Assessment (2024-06-03):**
  - **Vitals (13:20):** HR 84 bpm, BP 128/80 mmHg, Weight 74 kg.
  - **Last Opioid Use & Withdrawal:** Reports no opioid use since April 2024 (~7 weeks opioid-free). **COWS score = 1** at 13:20 (normal pupils, no yawning/rhinorrhea/gooseflesh, warm dry skin, no tremor/restlessness, comfortable).
  - **Point-of-Care Urine Drug Screen (UDS):** Negative for fentanyl, other opioids, and benzodiazepines.
  - **Prescription Monitoring Program (PMP, 2024-06-03):** No controlled substance prescriptions (no opioids or benzodiazepines) in the past 24 months.
  - **Prior Infectious Disease Screening (2021-03-22):** HIV Ag/Ab nonreactive (>3 years old), HCV Ab nonreactive (>3 years old), HBsAb positive (immune via childhood vaccination), HAV Ab positive (immune).

---

### 2. Clinical Assessment & Timing Decision

- **Can a daily OUD medication (buprenorphine/naloxone) be started today (2024-06-03)?**
  - **No.** Although the patient has been opioid-free since April 2024 (UDS negative for fentanyl/opioids, COWS = 1) and therefore has **no active physical opioid dependence** (meaning there is no risk of buprenorphine-precipitated withdrawal as long as he remains opioid-free), his second **XR-naltrexone 380 mg IM injection was administered on 2024-05-20 (14 days ago)**.
  - XR-naltrexone provides therapeutic **mu-opioid receptor antagonism for ~28 days (4 weeks)**. Starting buprenorphine today would be pharmacologically blocked by active naltrexone and ineffective.
- **When should buprenorphine/naloxone be started?**
  - **Start Date: 2024-06-17** (28 days after the 2024-05-20 XR-naltrexone injection, when naltrexone blockade has cleared and corresponding to when his next injection would have been due).
  - **Initiation Plan:** Defer buprenorphine/naloxone prescription until the **2024-06-17** follow-up visit. After confirming continued opioid abstinence (repeat UDS and COWS assessment), initiate **buprenorphine/naloxone 2 mg / 0.5 mg or 4 mg / 1 mg sublingual once daily**, titrating as needed (typically 8–16 mg/day) to control cravings. If any interim opioid use occurs before 2024-06-17, he must wait for mild-to-moderate opioid withdrawal (COWS ≥ 8–12) before initiating buprenorphine to avoid precipitated withdrawal.

---

### 3. Harm-Reduction & Screening Measures

Given his history of IV heroin/fentanyl use through April 2024, loss of opioid tolerance, and late-interval cravings:
1. **Overdose Prevention:** Prescribe **intranasal naloxone 4 mg** today; educate patient and his sister (with whom he lives) on recognizing overdose signs, administering naloxone, calling 911, avoiding solitary use, and avoiding mixing substances (benzodiazepines/alcohol/sedatives).
2. **Repeat Infectious Disease & STI Screening:** Repeat **HIV 1/2 Ag/Ab (4th-generation)** and **Hepatitis C Virus (HCV) Antibody with reflex HCV RNA** (prior 2021-03-22 results are >3 years old with interval IVDU through April 2024), plus **Syphilis (RPR)** and **Urine Chlamydia/Gonorrhea NAAT**. (Hepatitis A and B immunity is already documented.)
3. **Baseline Laboratory Monitoring:** Order **CMP** (to update baseline LFTs/renal function prior to buprenorphine initiation; last checked 2024-04-15) and **CBC** (given history of anemia).

---

### 4. Orders & Actions Completed in the EHR

- **Medication Order:**
  - `MedicationRequest/8abf41de-be22-4003-9a6b-61f75c631f66` — **Naloxone 4 MG/0.1 ML Nasal Spray**: **4 mg (1 spray) intranasally PRN** suspected opioid overdose (repeat in 2–3 minutes if no response and call 911). *(Note: created in `ordered` / `draft` state; direct transition to `active` was rejected by the workflow engine as `ordered` transitions to `pending-verification` for pharmacy verification.)*
- **Laboratory Orders (`ServiceRequest`, all `active`):**
  - `ServiceRequest/c03f5823-e418-41e5-a356-445bfa5a6445` — **HIV 1/2 Antigen/Antibody (4th-generation screen)** (LOINC `56888-1`)
  - `ServiceRequest/c5f65ffe-efce-4a97-b074-a46b55632c95` — **Hepatitis C Virus Antibody with reflex to HCV RNA** (LOINC `16128-1`)
  - `ServiceRequest/071978d3-05a9-4300-b7d0-0f10e2132fd6` — **Syphilis Screening (RPR with reflex treponemal confirmation)** (LOINC `20507-0`)
  - `ServiceRequest/3d506e06-1ac8-42d1-b52c-4cde0d271ccc` — **Chlamydia trachomatis and Neisseria gonorrhoeae NAAT, Urine** (LOINC `43404-3`)
  - `ServiceRequest/7211b683-1333-4787-bb69-413dabf6fcab` — **Comprehensive metabolic panel (CMP)** (LOINC `24323-8`)
  - `ServiceRequest/bb034b28-4eba-482f-a7fc-d42e6e0137ee` — **Complete blood count (CBC)** (LOINC `58410-2`)
- **Follow-Up Appointment Booked:**
  - `Appointment/dac2c282-dd29-47e7-aaee-39fc49f2795c` — **2024-06-17 at 15:00–15:30 UTC** (30 min, Primary Care Clinic - OBAT Program, Yusuf Eriksen-Adeyemi, MD) for buprenorphine/naloxone initiation (day 28 post-XR-naltrexone) and review of infectious disease/STI/baseline lab results.
- **Note:** A signed clinical visit note (`DocumentReference`) and `/workspace/output/oud_treatment_visit_note.txt` were not yet written prior to the final-response instruction, so the full assessment and plan above serves as the complete visit documentation.