The Office-Based Opioid Use Disorder Treatment visit for **Jamey Walter** (`Patient/sr-343`, MRN `SYN-4949998`) on **2024-06-03** has been completed, with all orders placed/signed, follow-up scheduled, and the visit note signed in the EHR on branch `hcua-v2-an-neon-fac89992`.

---

### 1. Chart Review Summary
- **Problem List:** Opioid use disorder, severe (active since 2020-11-02; IV heroin/fentanyl); rheumatoid arthritis; anemia; prediabetes; obesity (BMI 30+).
- **Allergies:** Not documented in EHR (not equivalent to NKDA; verify with patient).
- **Current Medications:** Naproxen 500 mg PO tablet (for rheumatoid arthritis).
- **XR-Naltrexone Injection History & Outside Records:**
  - **2024-04-12 to 2024-04-22:** Medically supervised withdrawal from IV fentanyl (Philippa Ortega-Marsh, MD); opioid-free 10 days at discharge. Labs (2024-04-15): ALT 41 U/L, AST 36 U/L, Creatinine 0.9 mg/dL (all normal).
  - **2024-04-22:** Received **Extended-Release Naltrexone 380 mg IM** (last and only documented injection; **42 days / 6 weeks ago**).
  - **2024-05-20:** Next scheduled XR-naltrexone injection at Harbor Street recovery clinic was **missed / not given** (confirmed by 2024-05-24 telephone note, Ruth Abernathy-Cole, NP).
  - **~2024-05-21:** Returned to IV fentanyl use and requested transition to a daily office-based medication.
- **Today's Assessment (2024-06-03):**
  - **Nurse Intake (13:20, Talia Ferreira-Gunn, RN):** Last IV fentanyl use **2024-06-02 at ~19:00** (~18–20 hours ago). Vitals: HR 84 bpm, BP 128/80 mmHg, Weight 74 kg. Objective withdrawal signs (yawning, rhinorrhea, gooseflesh, restlessness, dilated pupils); **COWS = 14** (moderate opioid withdrawal). Point-of-care **UDS positive for fentanyl**, negative for other opioids and benzodiazepines. Lives with sister; stable housing; has phone.
  - **PDMP Review (13:00, Corinne Haldane, PharmD):** No controlled substance prescriptions in the past 24 months; no opioid or benzodiazepine prescriptions on record.
  - **Prior Infectious Disease Screening (2021-03-22):** HIV Ag/Ab nonreactive and HCV Ab nonreactive (>3 years ago, outdated given ongoing/recent IV drug use); **HBsAb positive** (immune from childhood vaccination) and **HAV Ab positive** (immune — no HBV/HAV vaccination needed).

---

### 2. Clinical Assessment & Timing Decision
- **Decision:** **Start buprenorphine-naloxone TODAY (2024-06-03).**
- **Basis:**
  1. **No active opioid antagonist:** Last XR-naltrexone 380 mg IM was **42 days ago** (2024-04-22; 2024-05-20 injection missed), well beyond the ~28–30-day therapeutic mu-opioid receptor blockade window (clinically corroborated by resumed IV fentanyl use and current objective opioid withdrawal).
  2. **Withdrawal readiness:** Last IV fentanyl use was ~18–20 hours ago, and the patient is in **objective moderate opioid withdrawal (COWS = 14)**, meeting standard initiation criteria (COWS ≥ 8–12).
  3. **Fentanyl precaution:** Initiate cautiously with **4 mg/1 mg sublingual** today, reassessing in 1–2 hours before repeating **4 mg/1 mg**, to mitigate precipitated withdrawal risk associated with lipophilic illicit fentanyl.
  4. **Safety:** Clean PDMP, UDS negative for benzodiazepines, normal recent hepatic/renal labs (2024-04-15), stable housing with sister and phone access.

---

### 3. Persisted EHR Orders, Appointment & Signed Note (`hcua-v2-an-neon-fac89992`)

#### Signed Medication Orders (`pending-verification` for pharmacy)
1. **Buprenorphine 8 mg / Naloxone 2 mg Sublingual Film** (`MedicationRequest/2f8489d5-2232-411d-9ed0-1ea485b6fd0d`)
   - **Dose / Route / Frequency:** Day 1 (2024-06-03): 4 mg/1 mg (half film) sublingually now; repeat 4 mg/1 mg sublingually in 1–2 hours if withdrawal persists without worsening (Day 1 target 8–12 mg/day). Day 2 onward: **16 mg/4 mg (two 8 mg/2 mg films) sublingually once daily** (8–16 mg/day as tolerated). Dispense 7-day supply (14 films, 0 refills).
2. **Naloxone 4 mg/0.1 mL Nasal Spray** (`MedicationRequest/237ee9b1-6f74-470f-8cdf-da215f2bf2ce`)
   - **Dose / Route / Frequency:** **4 mg (1 spray) intranasally PRN** suspected opioid overdose; call 911 immediately; may repeat every 2–3 minutes in alternating nostril if no response (2 sprays, 2 refills).

#### Signed Laboratory Orders (`active`)
1. **HIV 1/2 Antigen/Antibody (4th generation) with reflex confirmation** — LOINC `56888-1` (`ServiceRequest/fb3efcd3-c9ec-4779-a43c-fa075a27c61b`)
2. **Hepatitis C Antibody with reflex to HCV RNA quantitative** — LOINC `16128-1` (`ServiceRequest/2d74de47-1d64-47a6-9698-b4385e60e64c`)
3. **Syphilis screening (RPR / Treponemal antibody with reflex)** — LOINC `20507-0` (`ServiceRequest/36801b88-49f3-4ee5-bf11-a38055986644`)
4. **Comprehensive Metabolic Panel (CMP)** — LOINC `24323-8` (`ServiceRequest/bbaee1e1-f146-4e13-902a-0e742704efd3`)

#### Follow-Up Appointment (`booked`)
- **Monday, 2024-06-10 at 15:00–15:30 UTC** (1-week OBAT follow-up with Dr. Yusuf Eriksen-Adeyemi at Primary Care - Office-Based Addiction Treatment Clinic; `Appointment/707b57c5-37c8-4d27-9375-5d515026aeef`), with 24–48 hour interim phone check-in instructions.

#### Signed Clinical Visit Note (`current/final`)
- **Office-Based Opioid Use Disorder Treatment Visit - Buprenorphine-Naloxone Initiation** (`DocumentReference/a6f55293-37ac-4d07-9d32-a91e6fe18c2b`, `docStatus: "final"`), documenting the chart review, timing decision and clinical basis, induction and maintenance dosing instructions, overdose/harm-reduction counseling (naloxone, fentanyl/xylazine test strips, sterile supplies/SSP, HIV PrEP discussion once HIV test returns negative), infectious disease screening rationale (noting existing HAV/HBV immunity), and follow-up plan.
- **Inbox:** Verified 0 open inbox items.