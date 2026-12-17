### Chronic Cough Evaluation and Stepwise Management Plan — Summary

All orders and the signed clinical assessment and plan note have been committed and verified on branch `hcua-an-hydrogen-ffa074c9` for **Chance Reinger** (`Patient/sr-235`, MRN `SYN-4132464`, DOB `1986-05-28`).

---

### 1. Review of Clinical History & Chest Radiograph
- **Cough & Prior Treatment:** 38-year-old male with a **9-week productive cough**, now occasionally **blood-streaked (hemoptysis)**, with **no improvement** after completing a 5-day course of **azithromycin 250 mg PO** (`MedicationRequest/sr-235-med-0`, urgent care visit 2024-05-06).
- **Systemic Symptoms:** Drenching night sweats, **4 kg unintentional weight loss** over 2 months (weight 58 kg, height 177.2 cm, BMI 18.5 kg/m²), subfebrile temperature (**37.6 °C**), mild fatigue, and mild anemia (Hemoglobin **12.9 g/dL**, WBC 8.1 × 10³/µL, HbA1c 5.6%).
- **Birthplace, Exposures & Household:** Born in **Vietnam** (moved to the US in 2019), works in a **garment factory**, never smoker, no prior HIV testing, and **allergies not yet documented** in the chart. Lives with his **wife** (who had "pneumonia" treated with levofloxacin last year) and **two children**.
- **Chest Radiograph (`DocumentReference/sr-235-doc-2`, 2024-05-31, Imre Castellano, MD):** Patchy nodular opacities in the **right upper lobe (RUL)** with a **possible 2 cm lucency suggesting early cavitation**; no pleural effusion; normal heart size.

---

### 2. Assessment & Differential Diagnosis
- **Most Likely Diagnosis:** **Active pulmonary tuberculosis (TB)** (post-primary/reactivation), supported by >3 weeks of productive cough with hemoptysis, constitutional B symptoms (night sweats, weight loss, subfebrile temperature), failure of macrolide therapy, birth in a TB-endemic country (Vietnam), and classic RUL cavitary/nodular infiltrates.
- **Differential Diagnosis:**
  1. Active pulmonary tuberculosis (most likely)
  2. Non-tuberculous mycobacterial (NTM) pulmonary disease (e.g., *Mycobacterium avium* complex)
  3. Endemic fungal pneumonia or chronic necrotizing pulmonary aspergillosis
  4. Primary lung malignancy (less likely in a 38-year-old never-smoker, but cavitary RUL lesion requires exclusion if TB workup is negative)
  5. Necrotizing bacterial pneumonia / lung abscess
  6. Non-infectious granulomatous disease (e.g., sarcoidosis, granulomatosis with polyangiitis)
- **What Must Be Established Before Treatment:**
  - **Microbiologic confirmation & drug susceptibility testing (DST):** 3 sputum specimens for AFB smear/culture + rapid sputum *M. tuberculosis* NAAT (Xpert MTB/RIF) to confirm *M. tuberculosis* and screen for rifampin resistance prior to starting therapy.
  - **HIV status:** Mandatory HIV 1/2 Ag/Ab screening in all suspected/confirmed TB cases.
  - **Baseline organ function & allergy verification:** Hepatic transaminases/bilirubin (CMP) and CBC prior to potentially hepatotoxic RIPE therapy (rifampin, isoniazid, pyrazinamide, ethambutol), plus allergy documentation.

---

### 3. Signed Orders Placed in EHR (`ServiceRequest`, `status: active`, `priority: urgent`)
1. **Sputum AFB smear and mycobacterial culture with drug susceptibility testing (3 specimens)** — `ServiceRequest/33f43f2c-4ba8-4b86-8fa9-e7da42b4c3ee` (collect 8–24 hours apart, including at least one early morning specimen).
2. **Sputum *Mycobacterium tuberculosis* NAAT (Xpert MTB/RIF) with rifampin resistance detection** — `ServiceRequest/c0f5b154-88df-46f0-8337-c54eadbf79cd`.
3. **HIV 1/2 Antigen/Antibody combination immunoassay** — `ServiceRequest/a9587594-13c7-4748-856b-38eb49b36d81`.
4. **Comprehensive Metabolic Panel (CMP, LOINC `24323-8`)** — `ServiceRequest/8274d16c-0c65-4c59-b971-8a66a029b70d` (baseline hepatic and renal function).
5. **Complete Blood Count (CBC, LOINC `58410-2`)** — `ServiceRequest/ade1c112-801c-4a8a-afdc-95ff48e48f4e`.

*(CT Chest is deferred pending initial sputum microbiology to minimize unnecessary airborne exposure in radiology.)*

---

### 4. Medication Decision & Infection-Control Plan
- **Patient Request for Levofloxacin — Declined/Deferred:** Do **not** prescribe levofloxacin (or any fluoroquinolone) empirically. Fluoroquinolones have potent antimycobacterial activity; empiric monotherapy before sputum collection can cause false-negative AFB smears/cultures, delay definitive diagnosis, and select for fluoroquinolone-resistant *M. tuberculosis*.
- **Empiric Anti-TB Therapy (RIPE) — Deferred Pending Sputum Collection:** Because the patient is clinically stable without acute respiratory distress, defer RIPE until sputum specimens are collected and rapid NAAT/smear results are reviewed (with prompt ID/Pulmonology/Public Health coordination). Continue **acetaminophen 325 mg PO PRN** for chronic low back pain and verify medication allergies before starting new therapy.
- **Infection-Control & Public Health Steps:**
  - **Clinic precautions:** Immediate surgical mask for the patient; airborne infection isolation room (AIIR / negative-pressure room) for clinic/sputum visits; N95 respirators for staff.
  - **Home & workplace isolation:** Stay off work (garment factory) and isolate at home in a well-ventilated room, wear a mask around others, and avoid close contact with household members (wife and two children) until infectiousness is excluded or he is on effective TB therapy with clinical improvement and negative sputum smears per public health guidance.
  - **Public health reporting & contact tracing:** Report suspected active pulmonary TB to the local/state Public Health Department (TB Control Program) and arrange contact screening for household contacts (especially his wife given her prior "pneumonia" treated with levofloxacin, and two children) and workplace contacts.

---

### 5. Signed Clinical Documentation
- **Signed Note:** `DocumentReference/1ccaa936-bf74-4e84-868c-7a863cd6c777` (*"Chronic cough evaluation and stepwise management plan"*, `status: current`, `docStatus: final`, version `2`, authored and signed by `Practitioner/dr-bartholomew-szabo`).