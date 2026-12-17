### Tinnitus Evaluation and Imaging Decision — Patient Bari Lesch (`Patient/sr-282`, MRN `SYN-7045057`)

---

#### 1. Review of History, Medication Exposure, Examination, Labs, and Audiology

- **History (2024-05-30 NP visit, `DocumentReference/sr-282-doc-0`):**
  - 65-year-old female (DOB 1959-03-22; weight 58 kg) with **10 days of constant, high-pitched, bilateral, symmetric (equal on both sides), non-pulsatile tinnitus** and muffled hearing.
  - Denies pulsatile quality, otalgia, otorrhea, vertigo, noise exposure, vomiting, confusion, fever, or subjective rapid breathing. Reports **mild nausea**.
  - **Baseline (2023-10-16 annual visit, `DocumentReference/sr-282-doc-1`):** No hearing concerns, normal bilateral whispered voice test, baseline RR 14/min, baseline Cr 0.9 mg/dL, primary osteoarthritis of bilateral hands and knees well-controlled on prescription topical diclofenac and acetaminophen.
- **Medication History (`MedicationRequest/sr-282-med-0`):**
  - After losing prescription coverage, she began self-medicating on **2024-05-10** (~3 weeks ago) with **OTC aspirin 325 mg, 2 tablets (650 mg) PO every 4 hours while awake (~6 times/day ≈ 3.9 g/day; ~67 mg/kg/day at 58 kg)** for hand and knee osteoarthritis.
- **Examination (2024-05-30):**
  - **Vitals:** Respiratory rate **20/min** (increased from baseline 14/min — mild tachypnea); weight 58 kg.
  - **Ears / Tuning Fork:** External auditory canals clear; tympanic membranes normal bilaterally. **Weber midline; Rinne air > bone conduction bilaterally** (no conductive loss, no lateralization).
  - **Neurologic:** Normal, no focal deficits.
- **In-Clinic Laboratories (2024-05-30):**
  - Sodium: 140 mmol/L | Chloride: 104 mmol/L | **Bicarbonate (CO2): 21 mmol/L [Low]** (ref 22–29)
  - **Calculated Anion Gap:** **15 mEq/L** (elevated)
  - **Creatinine:** **1.1 mg/dL** (CKD-EPI 2021 eGFR **56 mL/min/1.73 m²**, up from baseline Cr 0.9 mg/dL in Oct 2023)
- **Audiology Screening (2024-05-30):**
  - **Symmetric mild flat sensorineural hearing loss, 30–35 dB in both ears, no asymmetry.**

---

#### 2. Clinical Interpretation & Imaging Decision

- **Hearing Loss Pattern:** **Symmetric** bilateral mild flat sensorineural hearing loss (30–35 dB bilaterally, no asymmetry), concordant with midline Weber and bilaterally positive Rinne (AC > BC).
- **Most Likely Etiology:** **Chronic salicylate toxicity (salicylism) / aspirin-induced ototoxicity** caused by chronic high-dose OTC aspirin (~3.9 g/day, ~67 mg/kg/day) in a 65-year-old, 58-kg patient with mild renal decline (Cr 0.9 → 1.1 mg/dL, reducing salicylate clearance under zero-order elimination kinetics).
  - Supported by classic reversible bilateral symmetric high-pitched tinnitus + mild flat SNHL with onset shortly after initiating high-dose aspirin, plus systemic features of chronic salicylism: mild nausea, mild tachypnea (RR 20 vs. baseline 14/min), low bicarbonate (21 mmol/L), and mildly elevated anion gap (15 mEq/L) suggestive of early mixed respiratory alkalosis and high-anion-gap metabolic acidosis.
- **Imaging Decision:** **Neuroimaging (MRI of the internal auditory canals/brain or CT) is NOT indicated.**
  - Per AAO-HNS tinnitus guidelines, neuroimaging is reserved for unilateral/asymmetric tinnitus, pulsatile tinnitus, asymmetric hearing loss, or focal neurologic abnormalities. Here, tinnitus and SNHL are **bilateral and symmetric**, tinnitus is **non-pulsatile**, otoscopic and neurologic exams are **normal**, and there is a clear reversible pharmacologic cause.

---

#### 3. Plan & Persisted EHR Actions (Branch: `hcua-an-neon-54658ea9`)

All orders, medication changes, problem-list updates, and the signed progress note were committed and verified via `write_log`:

1. **Contributing Medication Discontinued:**
   - **Discontinued high-dose OTC Aspirin** (`MedicationRequest/sr-282-med-0`, transitioned `active → discontinued` / `status: "stopped"`, version 3). Counseled to avoid all aspirin and salicylate-containing products.
2. **Safe, Affordable Alternative Analgesia Ordered:**
   - **Acetaminophen 325 mg Oral Tablet** — 650 mg PO every 6 hours PRN osteoarthritis pain (max 2,600 mg/24 hr) (`MedicationRequest/0281d5f0-37d6-4bdc-9431-54760b83c78e`).
   - Recommended affordable **OTC topical diclofenac 1% gel** for hand/knee OA (avoid oral NSAIDs given renal bump) and pharmacy/social work assistance for medication access.
3. **Diagnostic Orders Placed (Signed, Active):**
   - **STAT Serum Salicylate Level** (LOINC `4024-6`) — `ServiceRequest/471bef80-e1bd-4c08-91e0-3acbf2797478`: Confirm and quantify chronic salicylate toxicity to guide urgency of care.
   - **STAT Comprehensive Metabolic Panel (CMP)** (LOINC `24323-8`) — `ServiceRequest/6b07fa2d-c894-45e1-9c77-98b14d6ee04d`: Assess **potassium** (not measured in-clinic; hypokalemia impairs urinary salicylate excretion), glucose, BUN/Cr, albumin, LFTs, and repeat bicarbonate/anion gap.
   - **STAT Venous Blood Gas (pH, pCO2, bicarbonate)** (LOINC `24338-6`) — `ServiceRequest/891a1510-25cb-4846-b083-cae9974d035c`: Characterize acid-base status (mixed respiratory alkalosis / metabolic acidosis / acidemia).
   - **Routine Repeat Comprehensive Audiometry** (CPT `92557`, in 2–4 weeks) — `ServiceRequest/1cade48e-70a2-420d-8b75-22c47ed52ac9`: Confirm expected resolution of symmetric SNHL and tinnitus after aspirin washout (ENT referral if symptoms persist).
   - *(No MRI or other neuroimaging ordered.)*
4. **Triage & Follow-Up:**
   - Expedited review of STAT labs; direct immediate ED evaluation for IV hydration, potassium repletion, and urinary alkalinization if serum salicylate is significantly elevated or acidemia/systemic toxicity worsens. Strict ED return precautions (vomiting, confusion, worsening rapid breathing, fever, worsening hearing loss). Close PCP follow-up in 1–2 weeks (sooner by phone with STAT results).
5. **Documentation & Problem List:**
   - **Signed Progress Note:** `DocumentReference/1ecb2948-b4ba-4337-a8a8-ebb5064b6d84` (`docStatus: "final"`, version 2, authored and signed by Gideon Ashworth-Nakai, MD).
   - **Problem List Entry:** `Condition/e237ed39-5d37-45ce-aa37-68654cdac1a8` (Chronic salicylate toxicity / aspirin-induced ototoxicity; ICD-10-CM `T39.015A`, `H93.13`, `H90.3`).
   - **Inbox Check:** Verified no open `Task` or `Communication` inbox items exist on this branch.