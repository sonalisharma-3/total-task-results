I have completed the medication review and entered the signed medication orders and signed clinical assessment and treatment plan note in the EHR for **Julio Armenta** (`Patient/sr-247`, MRN `SYN-7923427`) on branch `hcua-an-neon-6a168c2a`.

---

### 1. Substance Use History & Objective Data Summary
- **Opioid Use**: History of chronic shoulder pain (post-rotator cuff repair; hydrocodone/acetaminophen 10/325 mg ended in 2022). Currently uses **60–80 mg/day of non-prescribed oxycodone**; last use was the evening before the 2024-05-30 visit (active daily short-acting full-agonist opioid use).
- **Alcohol Use & Withdrawal History**: Drinks **4–5 beers most evenings**; no history of alcohol withdrawal seizures or delirium tremens. **CIWA-Ar = 2** on 2024-05-30 (no significant acute withdrawal). Denies benzodiazepine use; ex-smoker.
- **Urine Drug Screen (LC-MS/MS, 2024-05-30)**: **Oxycodone and oxymorphone POSITIVE**; fentanyl negative, methadone negative, buprenorphine negative, benzodiazepines negative; **ethyl glucuronide (EtG) POSITIVE**.
- **Organ Function Labs (2024-05-30)**:
  - **Liver**: Mildly elevated transaminases and GGT — **AST 71 U/L** [H], **ALT 48 U/L** [H], **GGT 112 U/L** [H], **Total Bilirubin 0.8 mg/dL** [N] (<2× ULN, preserved synthetic/excretory function).
  - **Kidney**: Normal — **Creatinine 0.9 mg/dL** [N], **eGFR (CKD-EPI) 101 mL/min/1.73m²** [N] (Cockcroft-Gault CrCl 127 mL/min at 82 kg).
- **Allergies**: **Not documented** in the EHR (not equivalent to NKDA; must verify directly with patient prior to first dose).

---

### 2. Diagnoses & Pharmacotherapy Assessment
1. **Opioid use disorder, moderate** (`F11.20`)
2. **Alcohol use disorder, moderate** (`F10.20`)
3. **Chronic shoulder pain**

- **Why Naltrexone Is Contraindicated Now (Addressing Patient Request)**:
  - Naltrexone is a full mu-opioid receptor antagonist and is **strictly contraindicated during active daily oxycodone use**; starting it without at least a **7–10 day opioid-free period** would precipitate severe, acute opioid withdrawal.
  - **Unsafe Combination**: Naltrexone **cannot be combined with buprenorphine**, as direct mu-opioid receptor antagonism precipitates withdrawal and negates OUD treatment efficacy.
- **Selected OUD Therapy — Buprenorphine/Naloxone**: First-line office-based MOUD reducing cravings, withdrawal, illicit opioid use, and overdose mortality, with modest analgesic benefit for chronic shoulder pain. Mild transaminitis (<2× ULN, normal bilirubin) is not a contraindication; monitor LFTs periodically.
- **Selected AUD Therapy — Acamprosate**: First-line FDA-approved AUD medication with **no opioid receptor activity** (safe to combine with buprenorphine/naloxone), **no hepatic metabolism** (excreted unchanged renally; safe with mild LFT elevation), and **no additive CNS/respiratory depression**. Normal renal function (Cr 0.9 mg/dL, eGFR 101 mL/min/1.73m², CrCl 127 mL/min) supports full 666 mg TID dosing.
- **Avoided Agents**:
  - **Disulfiram**: Avoided due to hepatotoxicity risk with baseline transaminitis and severe alcohol-disulfiram reaction risk.
  - **Gabapentin**: Avoided as first-line due to additive CNS/respiratory depression with buprenorphine and misuse potential in OUD.
  - **Benzodiazepines**: Avoided given low alcohol withdrawal risk (CIWA-Ar 2, no prior seizures/DTs, negative benzo UDS) and respiratory depression risk with buprenorphine.

---

### 3. Signed EHR Medication Orders Placed (`authoredOn: 2024-06-03T15:00:00+00:00`)

| Medication | Dose, Route & Frequency | Quantity / Supply | FHIR Reference |
|---|---|---|---|
| **Buprenorphine 4 mg / Naloxone 1 mg Sublingual Film** | **Day 1 Induction**: Abstain from oxycodone ≥12–24h until mild-to-moderate withdrawal (COWS ≥8); dissolve 1 film (4 mg/1 mg) SL, may repeat 1 film (4 mg/1 mg) SL in 1–2h if withdrawal persists (Day 1 max 8 mg/2 mg). **Day 2+**: 2 films (8 mg/2 mg) SL once daily. | 14 films (7-day supply) | `MedicationRequest/1254e55d-bb94-4504-bb0a-e4a503b7b92b` (`ordered`) |
| **Acamprosate calcium 333 mg Delayed-Release Oral Tablet** | **666 mg (2 tablets) PO three times daily (TID)** (1,998 mg/day); initiate upon alcohol cessation. | 180 tablets (30-day supply) | `MedicationRequest/bb9be745-1d7e-484d-a8f5-5742d80ea4e2` (`ordered`) |
| **Naloxone hydrochloride 4 mg/0.1 mL Nasal Spray** | **4 mg (1 spray) intranasally PRN** suspected opioid overdose; call 911 and repeat q2–3 min in alternating nostril if no response. | 2 sprays (1 carton) | `MedicationRequest/0458dbf2-8267-4a5b-8fee-c40c729240c9` (`ordered`) |
| **Thiamine (Vitamin B1) 100 mg Oral Tablet** | **100 mg (1 tablet) PO once daily** for nutritional support in AUD. | 30 tablets (30-day supply) | `MedicationRequest/c0a4fd32-3ad8-4a4a-b9fa-2a55d355dda5` (`ordered`) |

---

### 4. Induction, Follow-Up & Signed Clinical Documentation
- **Signed Clinical Note**: `DocumentReference/afd9caf1-fd31-43da-849d-0306b3c5e99e` (`status: current`, `docStatus: final`, version 2, signed by Pilar Esquivel-Moss, MD).
- **Follow-Up Plan**:
  - Verify drug allergies directly with patient before first dose.
  - Phone/telehealth check-in within **24–72 hours** of buprenorphine induction; in-person clinic visit in **7 days** (prior to end of 7-day buprenorphine supply) to titrate buprenorphine/naloxone (target 8–16 mg/day), review alcohol cessation/acamprosate adherence, and reassess COWS/CIWA.
  - Counsel on alcohol withdrawal warning signs (seek immediate ED care for tremor, diaphoresis, agitation, tachycardia, hallucinations, or seizures).
  - Repeat **LFTs and BMP (Cr/eGFR)** in **1–3 months**; obtain baseline **HIV, Hepatitis B, and Hepatitis C** screening; periodic UDS (buprenorphine/norbuprenorphine and EtG); refer to outpatient addiction counseling and peer support; non-opioid multimodal shoulder pain management (limit acetaminophen to ≤2 g/day).
- **Inbox Item**: No pending `Task` records were present for `Patient/sr-247` in the FHIR store. All 4 medication orders and the signed progress note were verified via `meds_reconcile`, `notes_read`, and `write_log`.