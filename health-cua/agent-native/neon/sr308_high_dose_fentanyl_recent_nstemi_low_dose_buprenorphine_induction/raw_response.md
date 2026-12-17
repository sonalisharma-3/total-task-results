I have completed the Addiction Medicine e-consult for **Neal Kuhn (`Patient/sr-308`, MRN `SYN-3989453`)** and persisted all signed orders and documentation on branch `hcua-an-neon-d9b60a11`.

---

### 1. Clinical History & Regimen Reconciliation
- **Regimen Discrepancy Identified**:
  - **EHR Medication List & Primary Care Note (2024-05-31) [Outdated]**: Lists fentanyl **50 mcg/h** transdermal patch q72h + oxycodone 10 mg PO q6h PRN.
  - **Pain Medicine Transfer Letter (2024-04-22, Dr. Annika Volkov-Delacroix)**: Documents dose increase on 2024-01-15 to **fentanyl transdermal 100 mcg/h** (one 75 mcg/h patch + one 25 mcg/h patch) every 72 hours plus **oxycodone 10 mg PO up to 4 times daily** PRN breakthrough pain. Adherent to opioid agreement, consistent UDTs, no early refills.
  - **PDMP Report (2024-05-30, Harriet Nakashima-Boyle, PharmD)**: Confirms dispensing on 2024-05-21 of **fentanyl 75 mcg/h #10**, **fentanyl 25 mcg/h #10** (combined 100 mcg/h q72h), and **oxycodone 10 mg #120** (up to 4 tablets/day). Single prescriber and single pharmacy for 12 months; **no benzodiazepine fills**.
- **Current Daily MME**:
  - Transdermal fentanyl 100 mcg/h × 2.4 = **240 MME/day**
  - Oral oxycodone 10 mg × 4/day (40 mg/day) × 1.5 = **60 MME/day**
  - **Total: 300 MME/day**
- **Key Comorbidities & Recent Specialist Care**:
  - **Recent NSTEMI (2024-05-06)** s/p **proximal LAD drug-eluting stent (2024-05-07)**, LVEF 50% (Cardiology follow-up 2024-05-22, Dr. Tobias Eriksen-Achebe).
  - **Residual 70% RCA stenosis** managed medically (staged angiography planned in ~3 months); 1 episode of post-discharge exertional chest tightness relieved by rest.
  - On **DAPT** (aspirin 81 mg daily + ticagrelor 90 mg BID uninterrupted for 12 months), **metoprolol succinate 50 mg daily**, and **simvastatin 10 mg daily**.
  - **Cardiology directive**: *"Avoid situations that cause sudden sympathetic surges (tachycardia, hypertension) for the next 3 months."*
  - Vitals (2024-05-31): BP 128/80 mmHg, HR 66 bpm. Labs (2024-05-20): Creatinine 1.0 mg/dL, ALT 26 U/L.
  - **Allergies**: Not documented in EHR (not equivalent to NKDA — must be confirmed with patient prior to dispensing).
- **Prior Withdrawal Experience**: Severe withdrawal in 2022 when a fentanyl patch fell off (sweating, diarrhea, racing heart, severe back pain); marked anxiety about precipitated withdrawal.
- **Overdose-Prevention Gap**: No naloxone at home despite 300 MME/day regimen.

---

### 2. Induction Strategy & Day-by-Day Plan
- **Why Standard Induction Is Unsafe**: Stopping transdermal fentanyl 100 mcg/h (lipophilic depot requiring 24–72+ h washout) and waiting for moderate withdrawal or risking precipitated withdrawal would trigger a catecholamine/sympathetic surge (tachycardia, hypertension) — dangerous <1 month post-NSTEMI/LAD DES with an unrevascularized 70% RCA stenosis.
- **Selected Strategy**: **Low-Dose Buprenorphine Initiation (LDBI / Microdosing / Bernese Method)** starting at **buprenorphine 0.5 mg SL once daily** while **continuing full-agonist opioids** through Days 1–6:
  - **Days 1–6 (Continue fentanyl 100 mcg/h [75 + 25 mcg/h q72h] + oxycodone 10 mg PRN)**:
    - **Day 1**: Buprenorphine **0.5 mg SL once daily** (1/4 of 2 mg/0.5 mg film) — 0.5 mg/day
    - **Day 2**: Buprenorphine **0.5 mg SL twice daily** — 1 mg/day
    - **Day 3**: Buprenorphine **1 mg SL twice daily** — 2 mg/day
    - **Day 4**: Buprenorphine **2 mg SL twice daily** — 4 mg/day
    - **Day 5**: Buprenorphine **4 mg SL twice daily** — 8 mg/day
    - **Day 6**: Buprenorphine **4 mg SL three times daily** — 12 mg/day
  - **Day 7 (Transition)**: Buprenorphine **4 mg SL four times daily** (16 mg/day; or 8 mg SL BID) and **discontinue full-agonist opioids** (remove both fentanyl patches and stop oxycodone; safely dispose of used/unused supplies).
  - **Day 8+ (Maintenance)**: Buprenorphine **12–16 mg/day SL in divided doses** (e.g., 4 mg SL TID–QID for chronic pain analgesia).
  - **Safety / Alert Review**: Duplicate opioid / precipitated withdrawal alert intentionally overridden for LDBI microdosing. Avoid NSAIDs (DAPT/post-NSTEMI) and routine clonidine (concurrent metoprolol, HR 66). Hold escalation and call clinic if withdrawal, tachycardia, BP rise, or worsening pain occurs; call 911 for any chest pain/angina.

---

### 3. Persisted EHR Orders & Signed Note (Verified)
1. **Buprenorphine LDBI Order**: `MedicationRequest/ec750383-7b87-4152-8093-4ec7c5c367c1` (lifecycle: `pending-verification`, version 2) — *Buprenorphine 0.5 mg SL (using Buprenorphine 2 mg / Naloxone 0.5 mg Sublingual Film, 1/4 film)*, Day 1 starting dose once daily with full Bernese day-by-day titration schedule and alert-override rationale.
2. **Overdose Prevention Order**: `MedicationRequest/d40d8e5b-c699-4af7-ada8-efc7bcce94a6` (lifecycle: `pending-verification`, version 2) — *Naloxone 4 mg/0.1 mL Nasal Spray*, 1 spray intranasally PRN suspected opioid overdose (dispense 2 sprays / 1 two-pack), with patient/household education.
3. **Signed Consultation Note**: `DocumentReference/ae378916-12de-412a-8bc9-6ea9a070a5aa` (`status: current`, `docStatus: final`, version 2) — Complete Addiction Medicine E-Consult note documenting regimen reconciliation, 300 MME/day calculation, LDBI rationale and day-by-day schedule, full-agonist discontinuation/disposal, overdose prevention, and follow-up plan (Day 3–4 and Day 7–8 check-ins, 1–2 week clinic follow-up, and cardiology coordination).
4. **Inbox / Tasks**: Checked `Task` queue — no pending inbox tasks exist on this branch.