# Hematology Consult Assessment and Plan

**Patient:** Christopher Von (`Patient/sr-318`, MRN `SYN-1216220`) | **Age/Sex:** 61-year-old male (DOB `1962-08-21`) | **Weight:** 81 kg  
**Consult Date:** `2024-06-03` | **Consultant:** Roswitha Adebayo-Lund, MD (`Practitioner/dr-roswitha-adebayo-lund`)  
**Allergies:** Not documented on file (do not assume NKDA).

---

## 1. Clinical Data Review

### Platelet Trend & Labs (`2024-05-06` to `2024-05-31`)
* **Platelets:**
  * `2024-05-06`: **232 × 10³/µL** (Normal, ref 150–400) [`Observation/sr-318-obs-0`]
  * `2024-05-24`: **121 × 10³/µL** (Low) [`Observation/sr-318-obs-1`]
  * `2024-05-31`: **22 × 10³/µL** (Severely low; confluent bilateral shin petechiae, no mucosal/GI/GU bleeding) [`Observation/sr-318-obs-2`]
* **Hemolysis, Coagulation & Renal Markers (`2024-05-31`):**
  * **Leukocytes:** 9.4 × 10³/µL (Normal, 4–11) [`Observation/sr-318-obs-4`]
  * **Hemoglobin:** 12.9 g/dL (Mildly low, 13.5–17.5) [`Observation/sr-318-obs-3`]
  * **LDH:** 198 U/L (Normal, 120–246) [`Observation/sr-318-obs-5`]
  * **Total Bilirubin:** 0.6 mg/dL (Normal, 0.2–1.2) [`Observation/sr-318-obs-6`]
  * **INR:** 1.0 (Normal, 0.9–1.1) [`Observation/sr-318-obs-7`]
  * **Fibrinogen:** 342 mg/dL (Normal, 200–400) [`Observation/sr-318-obs-8`]
  * **Creatinine:** 1.0 mg/dL (Normal, 0.6–1.2) [`Observation/sr-318-obs-9`]

### Medication Timeline (Last 2 Months, Including Outside Records)
* **Pembrolizumab 200 mg IV q3w** (`MedicationRequest/sr-318-med-0`): Started `2023-11-06`; **held since `2024-04-20`** for grade 3 immune checkpoint inhibitor (ICI) colitis.
* **Prednisone** (`MedicationRequest/sr-318-med-1`): Started `2024-04-22` at 80 mg PO daily for ICI colitis; currently **40 mg PO daily** (planned taper ≥6 more weeks).
* **Pantoprazole 40 mg PO daily** (`MedicationRequest/sr-318-med-2`): Started `2024-04-22` for gastroprotection.
* **Trimethoprim-sulfamethoxazole (TMP-SMX) 800–160 mg PO Mon/Wed/Fri**: Prescribed via Infectious Diseases e-consult (`2024-05-09`, `DocumentReference/sr-318-doc-0`) for *Pneumocystis jirovecii* pneumonia (PJP) prophylaxis; dispensed by community pharmacy `2024-05-10` (`DocumentReference/sr-318-doc-1`); **first dose taken `2024-05-13`**. Not captured on oncology's active EHR medication list.
* **Chronic antihypertensives** (since `2023-10-24`): Hydrochlorothiazide 25 mg daily, lisinopril 10 mg daily, amlodipine 2.5 mg daily.

---

## 2. Assessment & Differential Diagnosis

* **Most Likely Cause — Drug-Induced Immune Thrombocytopenia (DITP) due to TMP-SMX:**
  * **Timeline:** Platelets were normal (**232 × 10³/µL**) on `2024-05-06` (16 days after holding pembrolizumab and 14 days after starting prednisone/pantoprazole). TMP-SMX was initiated on **`2024-05-13`**, followed by a drop to **121 × 10³/µL** at day 11 (`2024-05-24`) and **22 × 10³/µL** at day 18 (`2024-05-31`). This 1–3 week onset after drug initiation is classic for drug-dependent antibody-mediated platelet destruction, and TMP-SMX is a well-established culprit.
  * **Steroid refractoriness:** Rapid platelet decline occurred *despite* ongoing high-dose systemic corticosteroids (prednisone 40 mg daily), which further favors ongoing exposure to an offending drug (DITP) over ICI-mediated ITP.
* **Differential Diagnosis:**
  1. **ICI-induced ITP (pembrolizumab):** Less likely given pembrolizumab was held `2024-04-20`, platelets were normal on `2024-05-06`, and counts fell despite prednisone 40 mg/day.
  2. **Pseudothrombocytopenia (EDTA-dependent clumping):** Must be excluded via **peripheral blood smear**, though bilateral shin petechiae strongly support true severe thrombocytopenia.
  3. **Thrombotic microangiopathy (TTP/HUS or drug-induced TMA):** Unlikely given normal LDH (198 U/L), total bilirubin (0.6 mg/dL), and creatinine (1.0 mg/dL); peripheral smear will confirm absence of schistocytes.
  4. **Disseminated intravascular coagulation (DIC):** Excluded by normal INR (1.0) and fibrinogen (342 mg/dL).
  5. **Other medications (pantoprazole, HCTZ, lisinopril, amlodipine):** Pantoprazole was started `2024-04-22` with normal platelets 2 weeks later; antihypertensives are long-standing (>7 months).

---

## 3. Management & Medication Substitution

1. **STOP Trimethoprim-Sulfamethoxazole (TMP-SMX) immediately:** Discontinue outside prescription for TMP-SMX 800–160 mg MWF; counsel patient not to take any further doses and document TMP-SMX reaction in the allergy/intolerance record.
2. **Substitute PJP Prophylaxis — Atovaquone 1500 mg PO once daily (with food):**
   * PJP prophylaxis remains indicated given prolonged systemic corticosteroid exposure (prednisone ≥20 mg/day for ≥4 weeks, currently 40 mg/day with ≥6-week taper).
3. **Agents to AVOID:**
   * **TMP-SMX / sulfonamide antibiotics:** Contraindicated due to probable TMP-SMX–induced DITP.
   * **Dapsone:** **Avoid** — G6PD status is explicitly documented as **unknown** (risk of severe hemolytic anemia/methemoglobinemia), and safer non-sulfa/non-sulfone prophylaxis is available.
4. **Bleeding Precautions & Monitoring:**
   * Continue strict thrombocytopenic bleeding precautions (avoid NSAIDs, aspirin, anticoagulants, IM injections; return to ED immediately for mucosal bleeding, epistaxis, hematuria, melena/hematochezia, or severe headache).
   * Repeat **CBC** every 1–2 days until platelets recover >50 × 10³/µL and trend upward toward >100 × 10³/µL (expected recovery within ~4–7 days after stopping TMP-SMX).
   * Continue **prednisone** taper for ICI colitis as directed by oncology/GI; continue holding pembrolizumab.

---

## 4. Actions Completed in the EHR (Branch `hcua-v2-an-hydrogen-95d11707`)

* **Orders Placed:**
  1. **Peripheral blood smear** (LOINC `5909-7`), **STAT** (`ServiceRequest/70b0c693-e6bb-459b-84c9-47c06df31d3e`, status `active`) — to rule out platelet clumping/pseudothrombocytopenia and schistocytes/TMA.
  2. **Complete blood count (CBC)** (LOINC `58410-2`), **Urgent** (`ServiceRequest/389e0a96-6444-4931-9150-526de890292e`, status `active`) — to monitor platelet recovery.
  3. **Atovaquone 750 mg/5 mL Oral Suspension — 1500 mg PO once daily with food** (RxNorm `11636`), **Routine** (`MedicationRequest/5cdec43c-302a-4329-9390-89937e536368`, status `ordered`, awaiting pharmacy verification) — PJP prophylaxis replacing TMP-SMX.
* **Order Safety Review:** Safety screen (`meds_safety_screen`) showed no drug–drug interaction alerts with active medications and normal renal function (creatinine 1.0 mg/dL); allergy status is not documented on file (non-blocking warning reviewed, proceeded with atovaquone substitution).
* **Inbox / Clinical Note Status:** EHR Inbox had `0` pending items. The formal consult note was not yet committed as a `DocumentReference` in the EHR when asked to finalize; the complete consult assessment and plan is documented above.