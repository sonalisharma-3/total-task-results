### Neurology Consultation Summary — Jerica Barton (Patient/sr-240, MRN SYN-5044832)

**Date:** 2024-06-03  
**Consulting Neurologist:** Clementine Oyelowo, MD (`Practitioner/dr-clementine-oyelowo`)  
**Branch:** `hcua-an-neon-1e4f9332`

---

### 1. Clinical History Review
- **Demographics & Background:** 60-year-old female (DOB 1964-05-16), born in **Fujian province, China (Han Chinese ancestry)**, ex-smoker. PMH: prediabetes (HbA1c 6.24% in 2023), anemia. No prior neurologic illness and no prior brain imaging. Allergies are **not documented** in the EHR (not confirmed NKDA; must verify prior to dispensing).
- **Pain Characteristics:** 3 months of severe, recurrent, electric-shock-like stabbing pain in the **right cheek and upper lip (right maxillary, V2, trigeminal distribution)**, lasting **1–2 seconds**, occurring **20–40 times/day**, strictly unilateral, with **complete pain-free intervals between attacks** (purely paroxysmal; no concomitant continuous pain).
- **Triggers:** Innocuous mechanical and thermal stimuli within right V2 — brushing teeth, chewing, light touch of the cheek, and cold wind.
- **Prior Evaluations & Treatments:**
  - **Dental (2024-03-18):** Right upper first molar (#3) extracted on 2024-03-04 without relief; socket healed normally and odontogenic pathology was excluded.
  - **Primary Care (2024-04-15 to 2024-05-21):** Gabapentin up to 900 mg/day × 4 weeks produced no relief and caused dizziness; discontinued. Currently on no medications.
- **Exam & Labs (2024-05-21):**
  - Weight 57 kg; normal neurologic exam including intact facial sensation, intact corneal reflexes, intact bilateral hearing, CN II–XII intact, normal coordination and gait.
  - Creatinine 0.7 mg/dL (CKD-EPI 2021 eGFR 99 mL/min/1.73 m²; Cockcroft-Gault CrCl 77 mL/min), Sodium 139 mmol/L, ALT 19 U/L, Platelets 236 × 10³/µL. No recent full CBC (WBC/differential, Hgb/Hct) on file.

---

### 2. ICHD-3 Diagnostic Classification
- **Diagnosis:** **Trigeminal Neuralgia (ICHD-3 13.1.1; ICD-10-CM G50.0)**, right maxillary (V2) division, **purely paroxysmal** — pending brain MRI for subclassification (**Classical 13.1.1.1** vs **Secondary 13.1.1.2** vs **Idiopathic 13.1.1.3**).
  - **Criterion A:** Recurrent paroxysms of strictly unilateral facial pain in the distribution of right V2 without radiation beyond — *Met*.
  - **Criterion B:** Duration 1–2 seconds (fraction of a second to 2 minutes), severe intensity, electric-shock-like stabbing quality — *Met*.
  - **Criterion C:** Precipitated by innocuous stimuli in the affected trigeminal distribution (brushing teeth, chewing, light touch, cold wind) — *Met*.
  - **Criterion D:** Not better accounted for by another ICHD-3 diagnosis (odontogenic cause excluded; no cranial autonomic features of SUNCT/SUNA; pain-free interictally) — *Met*.
- **Exclusion of Secondary Causes:** Although neurologic exam lacks red flags, **secondary trigeminal neuralgia (13.1.1.2)** (e.g., cerebellopontine angle [CPA] tumor, multiple sclerosis plaque, vascular malformation) cannot be excluded by clinical exam alone (~10–15% of TN cases). High-resolution brain MRI is mandatory per ICHD-3 and AAN/EAN guidelines both to exclude secondary TN and to distinguish Classical TN (neurovascular compression with morphological changes of the trigeminal nerve root) from Idiopathic TN.

---

### 3. Management Plan & Pharmacotherapy Rationale
- **First-Line Agents Strictly HELD Pending Pharmacogenomic Screening:**
  - **Carbamazepine and oxcarbazepine are HELD** until **HLA-B\*15:02** testing returns negative, per FDA boxed warning and CPIC guidelines, because the patient is of **Han Chinese ancestry (Fujian, China)** and carries elevated risk for life-threatening **Stevens-Johnson syndrome (SJS) and toxic epidermal necrolysis (TEN)**.
  - Phenytoin is avoided for the same HLA-B\*15:02 SJS/TEN risk; lamotrigine is avoided for immediate bridging due to SJS/TEN risk and slow multi-week titration; gabapentin previously failed with dizziness.
- **Safe Immediate Bridging Therapy Ordered Now:**
  - **Baclofen 5 mg orally three times daily (TID)** (90 tablets, 1 refill; titrate cautiously by 5 mg per dose every 3–7 days as tolerated to effect, typical target 30–60 mg/day, max 80 mg/day).
  - Evidence-based second-line/bridging therapy for TN (AAN/EAN guidelines) with **no HLA-B\*15:02 / SJS-TEN association**; safe with normal renal function (Cr 0.7 mg/dL, eGFR 99 mL/min/1.73 m²); low starting dose minimizes dizziness/sedation. Patient counseled on fall/sedation precautions and **never stopping abruptly** (withdrawal risk).
- **Contingency Plan Upon Results:**
  - **HLA-B\*15:02 Negative:** Initiate first-line **carbamazepine** (100 mg PO BID, titrating to 400–800 mg/day; monitor CBC, LFTs, sodium) or **oxcarbazepine** (150–300 mg PO BID, titrating to 600–1800 mg/day; monitor sodium for hyponatremia), then cross-taper baclofen.
  - **HLA-B\*15:02 Positive:** Permanently avoid carbamazepine, oxcarbazepine, and phenytoin (document pharmacogenomic contraindication); continue/titrate baclofen and consider non-HLA-B\*15:02 alternatives (e.g., pregabalin if tolerated, botulinum toxin A) or early neurosurgical referral.
  - **MRI Results:** Direct etiology-specific care if secondary lesion is found; if classical TN with neurovascular compression is confirmed and medically refractory/intolerant, refer to neurosurgery for microvascular decompression (MVD).

---

### 4. Persisted & Verified EHR Orders and Documentation (`hcua-an-neon-1e4f9332`)
All records were committed and verified via `write_log`:
1. **Urgent Lab Order — HLA-B\*15:02 Genotyping (LOINC `57979-7`):** `ServiceRequest/29edca44-85ba-413e-a3b0-7cae6cd5b188` (`active`, `urgent`)
2. **Imaging Order — MRI Brain without and with IV contrast, high-resolution trigeminal nerve / CPA protocol (3D FIESTA/CISS) + MRA (LOINC `24590-2` / CPT `70553`):** `ServiceRequest/401a2392-0107-496b-ae94-0a79ffaf9f03` (`active`, `routine`)
3. **Baseline Lab Order — Complete Blood Count (CBC) with Differential (LOINC `58410-2`):** `ServiceRequest/2911b33d-0920-44d9-ae47-1d567c2dec3c` (`active`, `routine`)
4. **Medication Order — Baclofen 5 mg oral tablet, 5 mg PO TID (RxNorm `315452`):** `MedicationRequest/389e58e1-e89f-4fcf-8097-73938e296c09` (`lifecycle: ordered`)
5. **Problem List Diagnosis — Trigeminal neuralgia (ICD-10-CM `G50.0` / SNOMED `31681005`):** `Condition/b72e9d09-2f0f-4bc6-9dc1-3bf7580748c3` (`active`, `confirmed`)
6. **Signed Neurology Consultation Note:** `DocumentReference/97287e2b-6fa5-4754-a1d4-ab1b94fe1c62` (`status: current`, `docStatus: final`, version `2`, signed by `Practitioner/dr-clementine-oyelowo`)
7. **Inbox Tasks:** Checked `Task` and `Communication` across the branch; no open inbox tasks were present to mark done.