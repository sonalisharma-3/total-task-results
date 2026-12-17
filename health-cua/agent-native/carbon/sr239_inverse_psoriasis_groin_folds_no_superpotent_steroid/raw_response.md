Completed the evaluation, treatment plan, order entry, and signed clinical documentation for **Patient SYN-5171310 (Moses Hermann, `Patient/sr-239`)** on branch `hcua-mac-an-carbon-47ed506e`.

### 1. Record Review Summary
- **Skin History & Prior Treatments**: 35-year-old male with chronic plaque psoriasis of the bilateral elbows and knees (~2% BSA, no psoriatic arthritis or nail involvement; followed by Dermatology) presenting with a 6-week history of itchy, sore erythematous patches in both inguinal folds and the gluteal cleft. Failed a 3-week trial of OTC clotrimazole cream without improvement.
- **Current Medications**:
  - **Clobetasol propionate 0.05% topical ointment** (`MedicationRequest/sr-239-med-0`): 1 application topically twice daily to elbow and knee plaques in pulses (2 weeks on, 1 week off).
  - **Clonazepam 0.25 mg oral tablet** (`MedicationRequest/sr239-medicationrequest-2`): active for stable seizure disorder.
- **Today's Results & Recent Labs**:
  - **Office KOH preparation of groin scraping (2024-06-03)**: Negative for fungal hyphae and yeast.
  - **Body weight (2024-06-03)**: 92 kg.
  - **Hemoglobin A1c (2024-03-04)**: 5.4% (normal, reference $\le$ 5.6%).

---

### 2. Diagnosis & Anatomic Considerations
- **Diagnosis**: **Inverse psoriasis (flexural / intertriginous psoriasis)** of the bilateral inguinal folds and gluteal cleft (`Condition/88ca3e4d-0bcc-48bf-a503-0a0feb074327`, SNOMED CT `238612008` / ICD-10-CM `L40.8`), in the setting of established extensor plaque psoriasis. Tinea cruris and candidal intertrigo are excluded by the well-demarcated shiny erythematous plaques without scale, absence of satellite pustules or maceration, normal HbA1c, lack of response to 3 weeks of topical clotrimazole, and negative KOH scraping.
- **Impact of Location on Treatment**: Intertriginous skin folds have a thin epidermis and natural skin-on-skin occlusion (moisture, warmth, friction), markedly increasing corticosteroid absorption and local toxicity (irreversible cutaneous atrophy, striae, telangiectasias, fissuring, and secondary infection). High- and super-potent corticosteroids are therefore contraindicated in these areas, and a steroid-sparing topical calcineurin inhibitor is indicated for safe clearance and maintenance.

---

### 3. Persisted EHR Orders & Documentation (Verified)
- **Signed Medication Order** (`MedicationRequest/bfe2100f-ae51-4d01-b4dc-10339a757336`, signed by `Practitioner/dr-benedikt-ahlgren`, `pending-verification`):
  - **Medication**: Tacrolimus 0.1% topical ointment (RxNorm `351292`)
  - **Dose / Route / Frequency**: 1 application (thin layer), **Topical**, **Twice daily (BID)** to affected plaques in bilateral inguinal folds and gluteal cleft for 4–8 weeks until clear, then intermittent maintenance (e.g., twice weekly or as needed for recurrence).
- **Existing Medication Management**:
  - Kept **Clobetasol propionate 0.05% topical ointment** active strictly for thick extensor plaques on the **elbows and knees ONLY** (pulsed BID: 2 weeks on, 1 week off), with explicit instructions **not** to apply clobetasol to the groin, gluteal cleft, genitals, face, or any skin folds due to ultra-high steroid potency and high risk of skin atrophy and striae. Discontinued OTC clotrimazole cream; continued home clonazepam 0.25 mg PO.
- **Signed Clinical Note** (`DocumentReference/df62ae39-75d7-4102-bb11-cc4dab3de4eb`, version 3, `docStatus: final`, `2024-06-03T15:00:00+00:00`, author `Benedikt Ahlgren, MD`):
  - Documented full skin history, KOH/lab review, diagnosis of inverse psoriasis and anatomic treatment rationale, tacrolimus 0.1% topical ointment regimen and counseling (transient initial burning/stinging, skin-fold drying/loose cotton underwear), explicit instructions restricting clobetasol 0.05% ointment to elbows/knees only, and **4-week clinic follow-up** with return precautions.
- **Inbox / Verification**: Checked EHR Inbox and `Task` queue (`0` inbox items present) and verified all persisted resources via `record_query`, `notes_read`, `write_log`, and the EHR workstation UI (`Unsigned (0)`).