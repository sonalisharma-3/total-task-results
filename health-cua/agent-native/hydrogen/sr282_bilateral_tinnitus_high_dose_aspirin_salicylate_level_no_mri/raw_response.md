### Tinnitus Evaluation and Imaging Decision — Patient `Patient/sr-282` (Bari Lesch, MRN `SYN-7045057`)

#### 1. History, Examination, and Audiology Review
- **Presentation (`DocumentReference/sr-282-doc-0`, 2024-05-30):** 65-year-old female (58 kg) with primary osteoarthritis of both hands and knees presenting with 10 days of constant, high-pitched, **bilateral, symmetric** ringing in both ears and muffled hearing. Denies pulsatile quality, otalgia, otorrhea, vertigo, prior hearing loss (baseline whispered voice test normal on `2023-10-16`), or noise exposure. Reports mild nausea; denies vomiting, fever, confusion, or rapid breathing.
- **Medication History (`MedicationRequest/sr-282-med-0`):** After losing prescription coverage, she began taking over-the-counter **aspirin 650 mg (two 325 mg tablets) every 4 hours while awake (~3.9 g/day; ~67 mg/kg/day)** since `2024-05-10`. Previously managed on topical diclofenac and acetaminophen (`DocumentReference/sr-282-doc-1`).
- **Examination (`2024-05-30`):** Respiratory rate **20 /min**, weight 58 kg. External auditory canals clear and tympanic membranes normal bilaterally. **Weber midline; Rinne air > bone conduction bilaterally.** Neurologic exam normal.
- **In-Clinic Labs (`2024-05-30`):** Sodium 140 mmol/L, Chloride 104 mmol/L, **Bicarbonate (CO2) 21 mmol/L [Low]** (ref 22–29), **Creatinine 1.1 mg/dL** (up from 0.9 mg/dL on `2023-10-16`).
- **Audiology Screening (`2024-05-30`):** **Symmetric mild flat sensorineural hearing loss (SNHL), 30–35 dB in both ears, no asymmetry.**

---

#### 2. Interpretation and Imaging Decision
- **Hearing Loss Classification:** **Symmetric** bilateral mild flat sensorineural hearing loss.
- **Most Likely Cause:** **Salicylate (aspirin) ototoxicity / mild chronic salicylism.** High-dose aspirin (~3.9 g/day) started 20 days prior to the visit (10 days before symptom onset) explains the classic reversible triad of bilateral high-pitched tinnitus, symmetric flat SNHL, and mild nausea, alongside borderline tachypnea (RR 20/min), low serum bicarbonate (21 mmol/L), and mild creatinine elevation (1.1 mg/dL).
- **Imaging Decision:** **Neuroimaging (e.g., MRI brain/IAC) is NOT indicated.** Per AAO-HNS clinical practice guidelines for tinnitus, neuroimaging is not recommended for **bilateral, symmetric, non-pulsatile** tinnitus with symmetric hearing loss and a normal neurologic examination—especially when a clear, reversible pharmacologic etiology is present.

---

#### 3. Plan and Persisted EHR Actions (Branch `hcua-an-hydrogen-9344ec80`)
All orders and medication changes were signed/committed on branch `hcua-an-hydrogen-9344ec80` and verified via `write_log`:

1. **Medication Management:**
   - **Discontinued high-dose OTC aspirin:** `MedicationRequest/sr-282-med-0` transitioned from `active` → `discontinued` (`stopped`, version 3) due to suspected salicylate ototoxicity and mild metabolic acidosis.
   - **Alternative OA analgesia:** Ordered `MedicationRequest/0c697937-2ba8-489b-b26e-4e15ad624649` for **Acetaminophen 325 mg Oral Tablet, 650 mg PO Q6H PRN** (max 2,600 mg/day, pending hepatic panel), and recommended resuming **OTC topical diclofenac** gel.
2. **Diagnostic Orders (`ServiceRequest`):**
   - **STAT Serum Salicylate Level** (`LOINC 4024-6`) — `ServiceRequest/2aa65eca-1853-4fc6-a63d-78083f18ac27`
   - **Urgent Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`) — `ServiceRequest/44fc7554-2f0b-4e71-88fc-5887a56e1706` (to assess potassium, anion gap, glucose, renal function, and hepatic transaminases)
   - **Urgent Venous Blood Gas (VBG)** (`LOINC 24338-6`) — `ServiceRequest/ee9e16c4-d7ad-45bd-b14a-0b1c258cc1e3` (to characterize acid-base status)
   - **Routine Follow-up Audiology Evaluation in 4 weeks** (`LOINC 28675-7`) — `ServiceRequest/848c4b41-2157-40c2-b163-183ac3d8b086` (to confirm resolution of SNHL and tinnitus after aspirin cessation)
3. **Signed Clinical Note:**
   - **Progress Note (`DocumentReference/d114d9e6-4ddf-4666-84dd-c735cb42a5c5`, `docStatus: final`, version 2):** Summarizes history, exam, audiology interpretation, imaging decision, and plan.
4. **Inbox Item:** No `Task` or inbox item existed in `Patient/sr-282`'s chart inventory (`Observation`, `DocumentReference`, `Condition`, `MedicationRequest`, `Patient` only).