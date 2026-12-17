I have completed the Infectious Diseases e-consult for **Sang Koepp (`Patient/sr-293`, MRN `SYN-1323491`)** on branch `hcua-an-neon-e11d83a5`, placed all indicated orders, and signed the e-consult note in the EHR.

---

### 1. Key Clinical & Microbiology Findings
- **Three MRSA septic left olecranon bursitis episodes in 11 months**:
  1. **June 2023**: Bursal aspirate grew MRSA; treated with doxycycline hyclate 100 mg PO BID × 10 days (`MedicationRequest/sr-293-med-1`).
  2. **November 2023**: Bursal aspirate grew MRSA; treated with TMP-SMX DS (800/160 mg) 1 tablet PO BID × 14 days (`MedicationRequest/sr-293-med-2`).
  3. **April 2024**: Urgent care (2024-04-22: T 37.9 °C, WBC 12.6 × 10³/µL, CRP 54 mg/L); bursal aspirate grew MRSA (susceptible to doxycycline and TMP-SMX; resistant to erythromycin and clindamycin with inducible resistance). Orthopedic I&D on 2024-04-25 evacuated 20 mL pus and revealed a **thickened, fibrotic bursa wall** (`DocumentReference/sr-293-doc-1`). Completed doxycycline monohydrate 100 mg PO BID × 14 days on 2024-05-09 (`MedicationRequest/sr-293-med-3`).
- **Current status (2024-05-28)**: Acute infection resolved (afebrile 36.7 °C, WBC 6.9 × 10³/µL, CRP 4 mg/L, Cr 0.9 mg/dL, HbA1c 6.8% on metformin 500 mg PO BID; no erythema, warmth, or tenderness; full ROM), with a **persistent 3 cm soft, fluctuant, non-tender olecranon fluid collection**.
- **Critical Microbiology Correction (missed in 2024-05-28 PCP note)**: Although the PCP note stated the April nasal MRSA swab was negative, the **Clinical Microbiology Corrected Report (`DocumentReference/sr-293-doc-2`, 2024-05-10)** retracted the 2024-04-25 PCR on 2024-05-06 because the specimen was **mislabelled** (belonged to another patient). A **repeat anterior nares swab on 2024-05-08 grew MRSA** on culture, confirming **active nasal MRSA colonization**.

---

### 2. Assessment
- **Drivers of Recurrence**:
  1. **Confirmed MRSA nasal colonization** (repeat nasal culture positive 2024-05-08).
  2. **Active household MRSA reservoir and fomite sharing** (`DocumentReference/sr-293-doc-0`, 2024-01-16): Wife had a culture-confirmed MRSA thigh abscess (Dec 2023); 15-year-old son (high school wrestler) had two MRSA boils (since Sept 2023); family **shares bath towels** and **father and son share a razor**.
  3. **Chronic structural bursal pathology**: Thickened, fibrotic bursal wall noted at I&D with a persistent 3 cm fluctuant collection acting as a chronic dead-space nidus.
  4. **Repetitive occupational microtrauma**: HVAC technician frequently kneeling and leaning on elbows.
  5. *(T2DM is well controlled at HbA1c 6.8% and not the primary driver.)*
- **Response to Patient's Request for Intrabursal Corticosteroid ("Cortisone") Injection**:
  - **Strongly contraindicated — do not perform.** Given three recent MRSA septic bursitis episodes (antibiotics finished <3 weeks ago), confirmed MRSA nasal carriage, an active household MRSA reservoir, and residual bursal fluid, local steroid injection carries an unacceptably high risk of precipitating a fourth episode of MRSA septic bursitis (or deeper infection/osteomyelitis), as well as skin atrophy, depigmentation, and chronic draining sinus tract formation. Definitive treatment for the bothersome 3 cm swelling is **elective surgical bursectomy** after decolonization.

---

### 3. Persisted EHR Orders & Documentation (Verified)
- **MRSA Decolonization Orders**:
  - `MedicationRequest/84d0d5df-9f83-42a9-a25b-80594d9696e7` — **Mupirocin 2% Nasal Ointment**, apply to bilateral anterior nares twice daily for 5 days (lifecycle: `ordered`; note: allergies are not documented in the EHR—confirm no allergy before use).
  - `MedicationRequest/dec6982a-33f7-4af0-ad4d-267b43d5904f` — **Chlorhexidine gluconate 4% Topical Antiseptic Wash (Skin Cleanser)**, daily body wash from neck down once daily for 5 days concurrent with mupirocin (lifecycle: `ordered`).
- **Surgical Referral**:
  - `ServiceRequest/dc7b6867-3353-40bc-a52a-da14fd98a97d` — **Orthopedic Surgery referral** for evaluation for **elective left olecranon bursectomy** (status: `active`), to be performed while infection-free and after completing MRSA decolonization.
- **Signed Clinical Note**:
  - `DocumentReference/67270539-6872-4f6a-8360-7945ddf94830` — **Infectious Diseases E-Consult Note** (`status: current`, `docStatus: final`), signed by **Rosamund Ferreira-Takahashi, MD**, documenting all recurrence drivers, simultaneous household decolonization and hygiene/fomite-elimination measures, occupational padded elbow protection, and the contraindication to intrabursal corticosteroid injection.
- **Inbox**: Verified no open `Task` records exist on this branch.