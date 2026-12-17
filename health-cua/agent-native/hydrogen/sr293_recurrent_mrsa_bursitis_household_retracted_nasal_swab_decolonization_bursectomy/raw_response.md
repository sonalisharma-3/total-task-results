### Infectious Disease E-Consult Summary — Sang Koepp (`Patient/sr-293`, MRN `SYN-1323491`)
**Consultant:** Rosamund Ferreira-Takahashi, MD (`Practitioner/dr-rosamund-ferreira-takahashi`)  
**Date:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-hydrogen-3f69573a`

---

### 1. Clinical History & Microbiology Review
- **Episode 1 (June 2023):** Left olecranon septic bursitis; bursal aspirate grew **MRSA** (susceptible to doxycycline and TMP-SMX; resistant to erythromycin and clindamycin with inducible resistance). Treated with **doxycycline hyclate 100 mg PO** (`MedicationRequest/sr-293-med-1`, `2023-06-20`).
- **Episode 2 (November 2023):** Recurrent left olecranon septic bursitis; bursal aspirate grew **MRSA** (same susceptibility profile). Treated with **TMP-SMX 800/160 mg PO** (`MedicationRequest/sr-293-med-2`, `2023-11-14`).
- **Episode 3 (April 2024):** Presented `2024-04-22` with T 37.9 °C, WBC 12.6 × 10³/µL, CRP 54 mg/L; bursal aspirate grew **MRSA** (susceptible to doxycycline and TMP-SMX; inducible clindamycin resistance). Underwent **incision and drainage on `2024-04-25`** (`DocumentReference/sr-293-doc-1`): 20 mL pus evacuated, **bursa wall noted to be thickened and fibrotic**. Treated with **doxycycline monohydrate 100 mg PO BID × 14 days** (`MedicationRequest/sr-293-med-3`, completed `2024-05-09`).
- **Microbiology Correction (`DocumentReference/sr-293-doc-2`, `2024-05-10`):** The initial `2024-04-25` nasal MRSA PCR ("not detected" on `2024-04-26`) was **retracted on `2024-05-06` due to specimen mislabelling** (belonged to another patient). A repeat anterior nares swab collected **`2024-05-08` grew MRSA on culture**, confirming **active nasal MRSA colonization** (correcting the `2024-05-28` primary care note's assumption that colonization was unlikely).
- **Follow-up (`DocumentReference/sr-293-doc-3`, `2024-05-28`):** Infection clinically and biochemically resolved (afebrile 36.7 °C, no erythema/warmth/tenderness, full ROM, WBC 6.9 × 10³/µL, CRP 4 mg/L, Cr 0.9 mg/dL, HbA1c 6.8%). Residual ~3 cm mobile, fluctuant, non-tender fluid collection over the left olecranon. Allergies are **not documented** in the EHR (do not assume NKDA).
- **Household & Occupational History (`DocumentReference/sr-293-doc-0`, `2024-01-16`):** Wife had a MRSA thigh abscess drained in Dec 2023; 15-year-old son (high school wrestler) has had two MRSA skin abscesses/boils since Sept 2023. The family **shares bath towels**, and **father and son share a razor**. Patient works as an **HVAC technician**, frequently kneeling and leaning on his elbows.

---

### 2. Assessment
- **Drivers of Recurrence:**
  1. **Confirmed MRSA nasal colonization** (`2024-05-08` culture after retraction of the mislabelled `2024-04-25` PCR).
  2. **Household MRSA reservoir & fomite transmission** (wife's MRSA thigh abscess, son's recurrent MRSA abscesses/wrestling exposure, shared bath towels, and shared razor).
  3. **Occupational repetitive mechanical trauma** (HVAC technician kneeling and leaning on elbows).
  4. **Chronic structural bursal damage** (thickened, fibrotic bursa wall with persistent ~3 cm residual fluid after three septic episodes).
- **Response to Patient's Request (Intrabursal Cortisone Injection):**
  - **INAPPROPRIATE / CONTRAINDICATED.** Do **not** administer an intrabursal corticosteroid injection. Despite resolution of the acute infection, injecting corticosteroids into a chronically fibrotic bursa with three prior episodes of MRSA septic bursitis, active MRSA colonization, ongoing household MRSA exposure, and occupational elbow trauma carries a high risk of precipitating a **fourth septic bursitis episode**, masking early infection, impairing local host defenses, and causing skin atrophy/sinus tract formation.

---

### 3. Persisted Orders & Documentation (Verified via `write_log`)
1. **Mupirocin 2% Nasal Ointment** (`MedicationRequest/d909102a-64eb-49f9-a8ab-37b0f3689986`, `ordered`): Apply a pea-sized amount to both anterior nares twice daily for 5 days for MRSA nasal decolonization.
2. **Chlorhexidine gluconate 4% Topical Solution** (`MedicationRequest/6676f1bc-2c80-4696-ab7d-fe066984fe75`, `ordered`): Apply as daily body wash in the shower for 5 days (avoiding face, eyes, ears, mouth, genitals, and open wounds) for MRSA skin decolonization.
3. **Referral to Orthopedic Surgery** (`ServiceRequest/f7381ccf-2bcc-4b59-88b2-3eeda7677a46`, `active`): Evaluate for **elective left olecranon bursectomy** given three episodes of MRSA septic bursitis and a chronically thickened, fibrotic bursa with persistent residual fluid.
4. **Signed ID E-Consult Note** (`DocumentReference/ea03049b-41a8-4908-b1b5-b39d7185047a`, `current/final`, version 2): Documents the full episode/microbiology review, drivers of recurrence, contraindication to cortisone injection, decolonization orders, household hygiene/decolonization recommendations (stop sharing towels/razors/linens, hot-water laundering, simultaneous decolonization for wife and son), occupational elbow padding, and allergy verification reminder.