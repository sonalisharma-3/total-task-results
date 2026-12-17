### Dermatology E-Consult: Generalized Blistering Eruption — Clinical Assessment, Actions Completed, and Management Plan

**Patient:** Israel Tremblay (`Patient/sr-348`, MRN: `SYN-8722168`, DOB: `1948-04-21`, 76-year-old male)  
**Consulting Dermatologist:** Thandiwe Albrecht, MD (`Practitioner/dr-thandiwe-albrecht`)  
**Consult Date:** `2024-06-03T15:00:00+00:00`  
**Requesting Provider:** Augustin Pellegrino-Oduya, MD (Internal Medicine / Primary Care)

---

### 1. Chart Review Summary

- **Problem List:** Type 2 diabetes mellitus (2011), age-related osteoporosis with L1 vertebral compression fracture (2022), essential hypertension (2009), ischemic heart disease (1990), hyperlipidemia (2010), chronic pain / chronic low back pain (2014), severe bilateral shoulder osteoarthritis (per Social Work assessment), and history of anemia (1979).
- **Allergies:** Not documented in the chart (cannot assume NKDA; confirm allergy history prior to dispensing/initiating new medications).
- **Medications & Start Dates:**
  - `24 HR metoprolol succinate 100 MG Extended Release Oral Tablet` (started `1990-05-09`) — active
  - `Nitroglycerin 0.4 MG/ACTUAT Mucosal Spray` (started `1990-05-09`) — active
  - `Lisinopril 10 MG Oral Tablet`, 10 mg PO once daily (started `2009-04-20`) — active
  - `Metformin hydrochloride 1000 MG Oral Tablet`, 1000 mg PO twice daily with meals (started `2011-05-02`) — active
  - `Alendronate sodium 70 MG Oral Tablet`, 70 mg PO once weekly (started `2022-06-13`) [also legacy `Alendronic acid 10 MG Oral Tablet` entry from `2023-09-13`] — active
  - `Simvastatin 10 MG Oral Tablet`, 10 mg PO once daily (started `2023-09-14`) — active
  - **`Sitagliptin 100 MG Oral Tablet`, 100 mg PO once daily (started `2023-10-02`)** — **discontinued today (`2024-06-03`)**
  - `Triamcinolone acetonide 0.1% Topical Cream`, 1 application BID (started `2024-04-15`) — ineffective
  - `Cephalexin 500 MG Oral Capsule`, 500 mg PO QID × 7 days (started `2024-05-20`) — completed, ineffective
- **Relevant Labs (`2024-04-15`):**
  - **Absolute eosinophils:** `0.9 × 10³/µL` (**High**, ref `0–0.5`) — peripheral eosinophilia
  - **Hemoglobin A1c:** `7.4%` (**High**, ref `–5.6%`)
  - **WBC:** `8.1 × 10³/µL`, **Hemoglobin:** `13.8 g/dL`, **Platelets:** `240 × 10³/µL`, **Creatinine:** `1.1 mg/dL`, **eGFR:** `64 mL/min/1.73m²`, **ALT:** `22 U/L`
- **Clinical Course:**
  - `2023-10-02`: Sitagliptin 100 mg daily initiated for T2DM (skin intact/clear).
  - `~Early March 2024` (~5 months post-sitagliptin): Generalized intense pruritus with erythematous urticarial plaques on trunk and thighs (`2024-04-15` PCP visit); triamcinolone 0.1% cream started without relief.
  - `~2024-05-01` (`2024-05-20` PCP visit): Tense, fluid-filled blisters (0.5–2 cm) on erythematous, hive-like bases over forearms, inner thighs, abdomen, and upper back (~15% BSA) with scattered erosions/crusting, **negative Nikolsky sign**, and **mucosal sparing** (mouth, eyes, genitals spared). Unresponsive to 7 days of cephalexin.
  - `2024-06-01` (RN telephone note): New blisters daily on arms/thighs, severe sleep-disrupting pruritus, afebrile, no oral lesions, home BG `140–190 mg/dL`, weight `74 kg`.
- **Social Work Home Assessment (`2024-05-29`):**
  - Widowed, lives alone; daughter lives out of state; no local caregivers.
  - **Severe bilateral shoulder osteoarthritis** with markedly decreased upper extremity ROM — **cannot reach his back or apply creams to his back or legs**.
  - **Home health nursing denied by insurer**; no community nursing available for topical application.
  - **Intact cognition** and **reliably takes oral tablets from a weekly pill organizer**.

---

### 2. Clinical Assessment

- **Most Likely Diagnosis:** **Bullous pemphigoid (BP), suspected DPP-4 inhibitor–associated (sitagliptin-induced)**.
  - Supported by advanced age (76 years), months-long pruritic urticarial prodrome evolving into tense subepidermal bullae on erythematous/urticarial bases, negative Nikolsky sign, mucosal sparing, peripheral eosinophilia (`0.9 × 10³/µL`), and classic ~5-month latency after initiating sitagliptin (`2023-10-02`).
- **Differential Diagnosis:**
  - *Pemphigus vulgaris* (less likely: flaccid bullae, positive Nikolsky sign, prominent mucosal erosions)
  - *Epidermolysis bullosa acquisita (EBA)* or *linear IgA bullous dermatosis*
  - *Bullous drug eruption / Stevens-Johnson syndrome* (less likely: subacute/chronic course, afebrile, mucosal sparing, tense bullae)
  - *Bullous impetigo* (unlikely: afebrile, generalized/symmetric, refractory to cephalexin)
  - *Urticarial vasculitis / contact dermatitis* (less likely given tense bullae and lack of new exposures)

---

### 3. Actions Completed in the EHR

1. **Medication Discontinued:**
   - **Sitagliptin 100 MG Oral Tablet** (`MedicationRequest/sr-348-med-1`): Transitioned from `active` to `discontinued` (`status: stopped`, reason: *Suspected DPP-4 inhibitor-induced bullous pemphigoid*).
2. **Signed Confirmatory Diagnostic Orders (`ServiceRequest`, `status: active`, `Practitioner/dr-thandiwe-albrecht`):**
   - **Skin punch biopsy for H&E histopathology** (`ServiceRequest/12dfe1e7-2b4e-4911-becd-7c094968ae56`): 4-mm punch biopsy from the edge of an intact tense blister.
   - **Skin punch biopsy for Direct Immunofluorescence (DIF)** (`ServiceRequest/524ea437-10a4-4e2a-8f62-ae0ad488b814`): 4-mm punch biopsy from perilesional normal-appearing skin (~1–2 cm from blister) in Michel's transport medium for IgG, IgA, IgM, and C3.
   - **Serum anti-BP180 and anti-BP230 ELISA antibodies (with Indirect Immunofluorescence on salt-split skin)** (`ServiceRequest/d5d19978-6c39-43b7-8c26-4f6d428b8765`).
3. **Signed Treatment Medication Orders (`MedicationRequest`, submitted for pharmacy verification, `Practitioner/dr-thandiwe-albrecht`):**
   - **Doxycycline hyclate 100 MG Oral Tablet** (`MedicationRequest/0bcf0516-35b2-4fe3-a6a3-7829bd969df5`):
     - **Strength:** 100 mg | **Dose:** 100 | **Unit:** mg | **Frequency:** Twice daily | **Route:** Oral
     - *Instructions:* 100 mg Oral Twice daily with food and a full glass of water; remain upright for 30 minutes after taking.
   - **Cetirizine hydrochloride 10 MG Oral Tablet** (`MedicationRequest/83ad5edb-be14-4488-8bf2-ad47c49da034`):
     - **Strength:** 10 mg | **Dose:** 10 | **Unit:** mg | **Frequency:** Once daily | **Route:** Oral
     - *Instructions:* 10 mg Oral Once daily for pruritus.
4. **Follow-Up Appointment Scheduled (`Appointment/11e70988-6265-4270-8678-b76b99a7a90e`):**
   - **Date/Time:** `2024-06-10T14:00:00.000Z` (Monday, June 10, 2024 — 1 week follow-up, 30 minutes)
   - **Provider / Location:** Dr. Thandiwe Albrecht, Outpatient Dermatology Clinic

*(Note: The EHR e-consult note was opened in the Notes tab and still needs to be finalized/signed in the chart if not yet saved, and allergies should be verified with the patient prior to dispensing.)*

---

### 4. Management Plan & Clinical Reasoning

- **Discontinuation of Culprit Drug & Glycemic Coordination:** Stopping sitagliptin is essential for remission of DPP-4i–associated BP. Coordinate with primary care to avoid all DPP-4 inhibitors (gliptins) and select a non-DPP-4i alternative if additional glycemic control is needed.
- **Why Oral Doxycycline + Cetirizine (Instead of Topical Clobetasol or High-Dose Oral Prednisone):**
  - *Whole-body potent topical corticosteroids (e.g., clobetasol 0.05%)* are **not feasible** at home: Mr. Tremblay lives alone with severe bilateral shoulder osteoarthritis, cannot reach his back or legs, has no local caregivers, and was denied home health nursing by his insurer.
  - *High-dose systemic corticosteroids (e.g., prednisone 0.5–1 mg/kg/day)* carry high risk of severe hyperglycemia (T2DM, HbA1c 7.4%), osteoporotic vertebral fractures (prior L1 compression fracture), hypertension, and cardiac complications (ischemic heart disease).
  - *Oral doxycycline 100 mg BID* provides effective, steroid-sparing, non-immunosuppressive blister control (BLISTER trial) with a favorable safety profile and can be taken reliably from his weekly pill organizer. *Cetirizine 10 mg daily* addresses sleep-disrupting pruritus while avoiding the fall/anticholinergic risks of sedating antihistamines in a 76-year-old.
- **Wound Care, Precautions, and Follow-Up:**
  - Avoid unroofing intact blisters; gently cleanse erosions and cover with non-adherent dressings if needed.
  - Return/ED precautions for fever, spreading warmth/purulence, new mucosal lesions (mouth, eyes, genitals), or inability to tolerate oral intake.
  - Re-evaluate in Dermatology Clinic on **2024-06-10** (1 week) to perform/review skin biopsies (H&E, DIF) and BP180/BP230 serologies, and assess blister control and pruritus response.