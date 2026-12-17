### Skin Rash Evaluation and Treatment — Summary

**Patient:** Moses Hermann (`Patient/sr-239`, MRN `SYN-5171310`, DOB `1988-12-13`, Weight `92 kg`)  
**Provider:** Benedikt Ahlgren, MD (`Practitioner/dr-benedikt-ahlgren`)  
**Date/Time:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-mac-an-hydrogen-e46929a0`

---

#### 1. Chart Review
- **History & Current Medications:**
  - Chronic plaque psoriasis (elbows and knees), managed with **Clobetasol propionate 0.05% topical ointment** (`MedicationRequest/sr-239-med-0`: 1 application twice daily to elbow and knee plaques, 2 weeks on / 1 week off).
  - Seizure disorder, stable on **clonazePAM 0.25 mg oral tablet** (`MedicationRequest/sr239-medicationrequest-2`).
  - Allergies: Not documented (do not assume NKDA).
- **Prior Treatment & Today's Findings:**
  - 6-week history of itchy, sore red patches in both inguinal folds and the gluteal cleft; tried OTC clotrimazole cream for 3 weeks without improvement.
  - **Today's in-office KOH prep** (from `DocumentReference/sr-239-doc-1`): **negative for hyphae and yeast**.
  - **Labs:** Hemoglobin A1c `5.4%` (`Observation/sr-239-obs-1`, 2024-03-04, normal).
  - **Exam:** Well-demarcated, shiny, bright red plaques without scale in bilateral inguinal folds and gluteal cleft; no satellite pustules or maceration; typical scaly plaques on both elbows (and knees).

#### 2. Diagnosis & Anatomical Considerations
- **Diagnosis:** **Inverse psoriasis (flexural / intertriginous psoriasis)** of the bilateral inguinal folds and gluteal cleft, in a patient with known chronic plaque psoriasis.
- Fungal infections (tinea cruris, cutaneous candidiasis) are ruled out by the negative KOH preparation, absence of satellite pustules/maceration, and lack of response to 3 weeks of OTC clotrimazole.
- **Location impact on treatment:** Intertriginous folds have thin skin and natural occlusion, markedly increasing percutaneous absorption and the risk of corticosteroid-induced **cutaneous atrophy, striae, and telangiectasias**. Ultra-high-potency topical steroids (such as clobetasol propionate 0.05%) are **contraindicated** in skin folds.

#### 3. Treatment Plan & Orders Placed
- **Signed Medication Order (`MedicationRequest/633be07e-cb47-4a44-9a8e-a76e038985d9`, status `ordered`):**
  - **Medication:** `Hydrocortisone 10 MG/ML Topical Cream` (Hydrocortisone 1% topical cream, RxNorm `106258`)
  - **Sig:** Apply 1 thin layer (`1 application`) topically twice daily to affected skin folds (bilateral inguinal folds and gluteal cleft) for up to 2 weeks (max 4 weeks); do not occlude.
  - **Indication:** Inverse psoriasis (intertriginous psoriasis)
- **Instructions Regarding Existing Clobetasol Ointment:**
  - **Do NOT apply clobetasol propionate 0.05% ointment to the groin, inguinal folds, or gluteal cleft** due to high risk of skin atrophy and striae in occluded skin folds.
  - Continue using clobetasol propionate 0.05% ointment **only** on the thick plaques of the elbows and knees per the existing dermatology pulse regimen (2 weeks on, 1 week off).
- **Supportive Care & Follow-Up:**
  - Discontinue OTC clotrimazole cream. Keep skin folds clean and dry; wear loose, breathable cotton clothing.
  - Follow up in **2–3 weeks** to assess response (and consider a steroid-sparing topical calcineurin inhibitor such as tacrolimus 0.1% ointment or pimecrolimus 1% cream if persistent or recurrent). Return sooner if signs of secondary infection develop.

#### 4. Verification
- **Signed Progress Note:** `DocumentReference/aa792f8f-6e2f-4cad-b27c-34d4faf3f1fe` (`versionId: "2"`, `status: "current"`, `docStatus: "final"`) — verified via `notes_read` and in the EHR chart UI.
- **Medication Order:** `MedicationRequest/633be07e-cb47-4a44-9a8e-a76e038985d9` — verified via `meds_reconcile` and in the EHR chart UI.
- **Inbox:** Checked in the EHR (`Inbox: 0`; no pending inbox items).