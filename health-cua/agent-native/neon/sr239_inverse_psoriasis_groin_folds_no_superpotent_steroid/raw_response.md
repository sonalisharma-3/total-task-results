### Clinical Evaluation and Management Summary

**Patient:** Moses Hermann (`Patient/sr-239`, MRN `SYN-5171310`), 35-year-old male (DOB 1988-12-13, Weight 92 kg)  
**Provider:** Benedikt Ahlgren, MD (`Practitioner/dr-benedikt-ahlgren`)  
**Date:** 2024-06-03T15:00:00+00:00  

---

### 1. Record Review & Clinical Findings
- **History:** Established chronic plaque psoriasis of bilateral elbows and knees (~2% BSA, diagnosed 2016-09-12; followed by Dermatology—Dr. Rosalind Kettleborough, last seen 2023-11-06, no psoriatic arthritis or nail disease) and seizure disorder (stable on clonazepam 0.25 mg PO).
- **Current Medications:**
  - `Clobetasol propionate 0.05% topical ointment` (`MedicationRequest/sr-239-med-0`): 1 application twice daily to elbow and knee plaques in pulses (2 weeks on / 1 week off).
  - `clonazePAM 0.25 MG Oral Tablet` (`MedicationRequest/sr239-medicationrequest-2`).
- **Allergies:** Not documented in chart (verify with patient and update; do not assume NKDA).
- **Prior Rash Treatment:** 3 weeks of OTC clotrimazole cream with no improvement.
- **Diagnostics:**
  - **Today's office KOH preparation (groin scraping):** Negative for hyphae and yeast.
  - **Hemoglobin A1c (2024-03-04):** 5.4% (normal; `Observation/sr-239-obs-1`).
- **Exam:** Well-demarcated, shiny, bright red plaques without scale in bilateral inguinal folds and the intergluteal cleft; no satellite pustules or maceration; typical chronic scaly plaques on bilateral elbows (and knees).

---

### 2. Diagnosis & Anatomic Treatment Considerations
- **Diagnosis:** **Inverse psoriasis (intertriginous / flexural psoriasis)** (SNOMED CT `200975009`, ICD-10-CM `L40.8`) of the bilateral inguinal folds and gluteal cleft.
  - Classic presentation in a patient with known plaque psoriasis; scale is absent due to friction and moisture in skin folds.
  - **Tinea cruris** and **candidal intertrigo** are ruled out by today's negative KOH prep, absence of satellite pustules/maceration, normal HbA1c, and lack of response to 3 weeks of OTC clotrimazole.
- **How Location Affects Treatment:** Intertriginous areas have **thin skin** and **natural occlusion** (warmth, moisture, skin-on-skin contact), which markedly increases percutaneous absorption and creates a high risk of topical corticosteroid toxicity.

---

### 3. Treatment Plan & Addressing Existing Clobetasol Request
- **New Medication Ordered:**
  - **Tacrolimus 0.1% topical ointment** — **1 thin application topically twice daily (BID)** to affected areas in bilateral inguinal folds and gluteal cleft until clear (30 g tube, 2 refills).
  - First-line, steroid-sparing topical calcineurin inhibitor (AAD-NPF guideline-recommended for intertriginous psoriasis) that avoids skin atrophy, striae, and HPA-axis suppression. Counseled on possible transient mild burning/stinging during the first few days of use.
  - Discontinue OTC clotrimazole cream; maintain gentle skin-fold hygiene (keep clean/dry, loose breathable cotton clothing).
- **Instructions on Existing Clobetasol 0.05% Ointment:**
  - **Do NOT apply clobetasol propionate 0.05% ointment to the groin, inguinal folds, or gluteal cleft.** As an ultra-high-potency (Class I) topical steroid, use in thin, occluded folds risks **skin atrophy, irreversible striae, telangiectasias, ulceration, secondary infection, rebound flares, and systemic absorption (HPA-axis suppression)**.
  - **Continue** clobetasol 0.05% ointment **only on the thick-skinned elbow and knee plaques** per Dermatology's pulsed regimen (twice daily, 2 weeks on / 1 week off), and wash hands thoroughly after application.
- **Follow-Up:** Reassess in **4 weeks** (primary care or coordinated with Dermatology) for clearance, tolerability, and maintenance planning (or transition to a short-term low-potency steroid/alternative non-steroidal agent if intolerant or refractory). Return sooner for worsening erythema, spreading rash, purulence, skin breakdown, satellite pustules, or fever.

---

### 4. Persisted EHR Records Verified (Branch `hcua-an-neon-ecd2cf23`)
- **Problem List Entry:** `Condition/2c9d914a-b590-4f21-86a6-749dba0260ce` — *Inverse psoriasis (intertriginous psoriasis)* (`active` / `confirmed`).
- **Signed Medication Order:** `MedicationRequest/d4631a5e-6e94-49cf-a6b2-6810cfe78183` — *Tacrolimus 0.1% topical ointment*, 1 application topical BID (`lifecycle: ordered`).
- **Signed Clinical Progress Note:** `DocumentReference/673a3e99-fdfe-4021-875f-670c198f47ed` — *Outpatient Internal Medicine Progress Note* (`current/final`, version 2, signed by Benedikt Ahlgren, MD).
- **Inbox / Tasks:** Checked; no open `Task` records exist on this branch.