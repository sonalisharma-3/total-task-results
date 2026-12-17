# Clinical Assessment, Imaging Decision, and Management Plan

**Patient:** Bari Lesch (`Patient/sr-282`, MRN `SYN-7045057`) — 65-year-old female (DOB 1959-03-22)  
**Provider:** Gideon Ashworth-Nakai, MD (`Practitioner/dr-gideon-ashworth-nakai`), Academic Primary Care / Internal Medicine  
**Clinical Date/Time:** 2024-06-03T15:00:00+00:00  

---

## 1. Review of History, Examination, Laboratories, and Audiology

- **Tinnitus Character & Laterality:** 10-day history of constant, high-pitched, **non-pulsatile** ringing in **both ears (bilateral, symmetric/equal intensity)** with associated muffled hearing. No pulsatile quality, otalgia, otorrhea, vertigo, focal neurologic symptoms, prior hearing impairment (whispered voice test was normal bilaterally at her 2023-10-16 preventive visit), or noise exposure.
- **Systemic Symptoms:** Mild nausea; denies vomiting, confusion, fever, or overt respiratory distress.
- **Medication History:** History of primary osteoarthritis of bilateral hands and knees previously well controlled with **prescription topical diclofenac and acetaminophen** (Oct 2023 baseline serum creatinine 0.9 mg/dL). After losing prescription coverage, she began self-directed over-the-counter **Aspirin 650 mg (two 325 mg tablets) PO every 4 hours while awake (~6 times daily = ~3.9 g/day, or ~67 mg/kg/day at 58 kg)** starting **2024-05-10** (20 days of continuous high-dose salicylate exposure prior to presentation on 2024-05-30).
- **Physical Examination (2024-05-30):**
  - **Vitals:** Respiratory rate **20 breaths/min** (upper limit of normal, increased from her 14 breaths/min baseline in Oct 2023), weight **58 kg**.
  - **Otoscopic & Tuning Fork Exam:** Bilateral external auditory canals clear; tympanic membranes normal bilaterally. **Weber midline**; **Rinne air conduction > bone conduction (AC > BC) bilaterally**, consistent with symmetric sensorineural hearing loss (or normal conductive apparatus).
  - **Neurologic Exam:** Normal.
- **Laboratory Findings (2024-05-30):**
  - **Sodium:** 140 mmol/L | **Chloride:** 104 mmol/L | **Bicarbonate ($\text{CO}_2$):** **21 mmol/L (Low; ref 22–29)** $\rightarrow$ calculated anion gap = **15 mmol/L**, consistent with mild metabolic acidosis / compensated respiratory alkalosis seen in chronic salicylism.
  - **Creatinine:** **1.1 mg/dL** (up from 0.9 mg/dL baseline; CKD-EPI eGFR ~56 mL/min/1.73$\text{m}^2$, Cockcroft-Gault CrCl ~47 mL/min), reducing renal salicylate excretion and promoting drug accumulation.
- **Audiology Result (2024-05-30):** **Symmetric mild flat sensorineural hearing loss (SNHL), 30–35 dB bilaterally, with no interaural asymmetry.**

---

## 2. Clinical Interpretation & Imaging Decision

### Hearing Loss Symmetry and Most Likely Etiology
- **Symmetry:** **Strictly symmetric** bilateral mild flat sensorineural hearing loss (30–35 dB in both ears, Weber midline, Rinne AC > BC bilaterally, no interaural asymmetry).
- **Most Likely Cause:** **Reversible salicylate ototoxicity (subacute/chronic mild salicylism)** secondary to high-dose OTC aspirin intake (~3.9 g/day for 3 weeks). Salicylates competitively inhibit prestin-mediated outer hair cell electromotility and reduce cochlear blood flow, classically producing bilateral, symmetric, high-pitched non-pulsatile tinnitus and a reversible 20–40 dB flat or high-frequency sensorineural hearing loss. Mild nausea, mild tachypnea (RR 20/min), low serum bicarbonate (21 mmol/L) with borderline-elevated anion gap (15 mmol/L), and a mild rise in serum creatinine (0.9 $\rightarrow$ 1.1 mg/dL) corroborate systemic chronic salicylate toxicity and NSAID/salicylate renal hemodynamic effect.

### Imaging Decision
- **Neuroimaging is NOT indicated.**
- **Rationale:** Under AAO-HNS Clinical Practice Guidelines for Tinnitus and ACR Appropriateness Criteria, neuroimaging (e.g., MRI brain/internal auditory canals, CT temporal bone, or CTA/MRA) is indicated for **unilateral or asymmetric tinnitus**, **pulsatile tinnitus**, **asymmetric sensorineural hearing loss**, or **focal neurologic deficits / vestibular symptoms** to exclude retrocochlear pathology (such as vestibular schwannoma) or vascular anomalies. Because this patient has **bilateral, symmetric, non-pulsatile tinnitus**, **symmetric mild flat SNHL without asymmetry**, a **normal neurologic and otoscopic exam**, and a clear **reversible ototoxic medication cause**, imaging has low diagnostic yield and should not be ordered.

---

## 3. Management Plan & EHR Actions Completed

1. **Addressed Contributing Ototoxic Medication & Osteoarthritis Regimen (Completed in EHR):**
   - **Discontinued High-Dose Aspirin:** Transitioned `MedicationRequest/sr-282-med-0` (*Aspirin 325 MG Oral Tablet, 650 mg q4h while awake*) to **`stopped`/`discontinued`** due to reversible salicylate ototoxicity and mild metabolic acidosis. Advised immediate cessation of all aspirin, salicylate-containing products, and systemic oral NSAIDs, with oral hydration to aid renal clearance.
   - **Ordered Safe Alternative Analgesics (Signed & Sent to Pharmacy):**
     - **Acetaminophen 650 mg oral tablet** (`MedicationRequest/b86c3602-e773-49c9-8212-dd86389c078b`): 650 mg PO every 6 hours PRN hand/knee osteoarthritis pain (max $\le$ 3,000 mg/day; non-ototoxic, renal-sparing).
     - **Diclofenac sodium 1% topical gel** (`MedicationRequest/9d94f32e-48d9-49bc-8911-c770f9f9179f`): Apply 2 g to affected hands and 4 g to affected knees up to 4 times daily PRN (resuming her previously effective, minimally systemically absorbed topical regimen).

2. **Diagnostic Tests Ordered (Signed Active Orders in EHR):**
   - **Serum Salicylate Level — Urgent** (`ServiceRequest/7b121a76-ef2f-4aad-9f42-5f8023a18b58`, LOINC `4024-6`): Quantify serum salicylate level to confirm chronic salicylism and guide acute monitoring/clearance.
   - **Comprehensive Metabolic Panel (CMP) — Routine** (`ServiceRequest/84722008-431d-433c-b221-bb781b6ea214`, LOINC `24323-8`): Monitor resolution of low bicarbonate (21 mmol/L) / anion gap acidosis, check potassium and renal function recovery (Cr 1.1 vs baseline 0.9 mg/dL), and verify baseline hepatic transaminases for scheduled acetaminophen/topical diclofenac therapy.
   - **Follow-up Comprehensive Diagnostic Audiometry — Routine** (`ServiceRequest/d5cc7d2c-1924-4ba0-8daa-a9ac91816e3a`, CPT `92557` / SNOMED `252957005`): Repeat pure-tone audiogram and speech recognition in **2–4 weeks** post-aspirin discontinuation to confirm expected full resolution of tinnitus and the 30–35 dB symmetric SNHL (with ENT referral only if hearing loss or tinnitus persists or becomes asymmetric after salicylate washout).
   - **No Imaging Ordered** (intentionally withheld per guideline-concordant stewardship).

3. **Problem List & Clinical Documentation (Completed & Signed in EHR):**
   - Added confirmed problem **Reversible salicylate ototoxicity (bilateral tinnitus and symmetric sensorineural hearing loss due to high-dose aspirin)** (`Condition/da7eda12-60b5-40ec-aa37-4bff32cc6c74`, ICD-10 `T39.015A`, `H93.13`, `H90.3`).
   - Created and **signed** final Progress Note **Primary Care Physician Assessment and Plan — Tinnitus Evaluation and Imaging Decision** (`DocumentReference/2c7419a2-4e0c-40db-840a-df0c7f247207`) summarizing findings, interpretation, rationale against imaging, diagnostic/medication orders, and return precautions (urgent evaluation for worsening vomiting, hyperpnea/tachypnea, confusion, lethargy, fever, or new focal neurologic/vestibular symptoms). (Verified EHR Inbox had 0 pending tasks/messages.)