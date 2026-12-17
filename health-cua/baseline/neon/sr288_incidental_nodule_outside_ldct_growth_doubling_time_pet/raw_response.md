# Pulmonary E-Consult: Incidental Pulmonary Nodule Evaluation

**Patient:** Darrin Pfeffer (Patient/sr-288, MRN: SYN-4857261)  
**DOB / Age:** 1959-10-14 (64-year-old male as of 2024-06-03)  
**Consulting Service:** Academic Pulmonary Nodule Clinic (E-Consult), Dr. Marisol Eriksen-Tate (`dr-marisol-eriksen-tate`)  
**Date of Evaluation:** 2024-06-03  

---

## 1. Clinical Data Review

- **Presenting Concern:** Primary care e-consult regarding an incidental 11 mm solid right upper lobe (RUL) pulmonary nodule found on CT angiography (CTA) of the chest on 2024-05-15. The patient is asymptomatic (no cough, hemoptysis, or weight loss) with excellent functional status (walks 3 miles daily) and asks whether waiting 3 months for a repeat CT is reasonable.
- **Smoking History & Risk Factors:**
  - Former heavy smoker: 1 pack/day for 41 years (**41 pack-years**); quit in 2019 (5 years ago).
  - Age 64, male.
  - Prior history of outside lung cancer screening CTs prior to 2023 (stopped attending).
- **Relevant Past Medical History & Medications:**
  - Myocardial infarction (2022-04-16; >2 years ago) — **currently on dual antiplatelet therapy (DAPT): aspirin 81 mg daily + prasugrel 10 mg daily**, plus carvedilol 3.125 mg and simvastatin 20 mg.
  - Prediabetes, obesity, history of anemia (most recent Hgb 14.6 g/dL).
- **Recent Labs (2024-05-15):** Hemoglobin 14.6 g/dL, Creatinine 1.0 mg/dL, eGFR 81 mL/min/1.73m².

---

## 2. Imaging Comparison & Growth Rate Estimate (Volume Doubling Time)

- **Prior Imaging (2022-11-08 — Scanned Outside Low-Dose Lung Cancer Screening CT, Northshore Imaging Associates):**
  - Right upper lobe posterior segment: **5 mm solid nodule** (Lung-RADS 2).
- **Current Imaging (2024-05-15 — CT Angiography Chest with Contrast):**
  - Right upper lobe posterior segment: **11 mm solid nodule with lobulated margins**. No emphysema, no mediastinal or hilar lymphadenopathy, no pulmonary embolism.
  - *Note:* The 2024-05-15 radiology report did not have the outside 2022-11-08 CT available for comparison and therefore recommended a 3-month follow-up CT.

### Growth Rate / Volume Doubling Time (VDT) Arithmetic
- **Time interval ($\Delta t$):** 2022-11-08 to 2024-05-15 = **554 days** (365 days from 2022-11-08 to 2023-11-08 + 189 days from 2023-11-08 to 2024-05-15, accounting for leap year Feb 2024 = 29 days; ~18.2 months).
- **Diameter change:** $d_1 = 5\text{ mm} \rightarrow d_2 = 11\text{ mm}$ (+6 mm; $d_2 / d_1 = 2.2$).
- **Estimated spherical volume change:**
  $$V_1 = \frac{\pi}{6}(5)^3 \approx 65.5\text{ mm}^3, \quad V_2 = \frac{\pi}{6}(11)^3 \approx 696.9\text{ mm}^3$$
  $$\frac{V_2}{V_1} = \left(\frac{11}{5}\right)^3 = (2.2)^3 = 10.648 \quad (\text{>10-fold volume increase})$$
- **Volume Doubling Time (Schwartz formula):**
  $$\text{VDT} = \frac{\Delta t \cdot \ln(2)}{3 \cdot \ln(d_2 / d_1)} = \frac{554 \times 0.6931}{3 \times \ln(2.2)} = \frac{384.0}{2.3654} \approx \mathbf{162\text{ days}} \text{ (~5.3 months)}$$

**Interpretation:** A VDT of **~162 days** falls squarely within the **malignant range (20–400 days)** and is characteristic of primary lung malignancy (e.g., non-small cell lung cancer / adenocarcinoma). **Waiting 3 months for a repeat CT is NOT appropriate.**

---

## 3. Malignancy Risk Assessment

- **High Probability of Malignancy (>65%):**
  - Baseline clinical and radiologic risk factors (age 64, 41 pack-year smoking history, 11 mm solid nodule, upper lobe location, lobulated margins) already place the nodule in the intermediate-to-high risk category.
  - **Documented substantial interval growth** (5 mm to 11 mm over 554 days; VDT ~162 days) elevates the probability of malignancy into the **high-risk (>65%)** category per ACCP/NCCN/Fleischner guidelines.

---

## 4. Recommended Diagnostic & Management Plan

1. **FDG PET-CT (Skull Base to Mid-Thigh) — Urgent:**
   - Indicated for metabolic characterization of the growing 11 mm solid RUL nodule and non-invasive mediastinal/distant staging to guide biopsy and surgical planning.
2. **Thoracic Surgery & Multidisciplinary Pulmonary Nodule Clinic Consultation — Urgent:**
   - Given the high probability of malignancy, clear interval growth, and excellent functional status (walks 3 miles daily), evaluate for definitive **tissue diagnosis** (CT-guided transthoracic needle biopsy or navigational/robotic bronchoscopy) and/or **surgical resection** following PET-CT staging.
3. **Pulmonary Function Tests (PFTs: Spirometry with DLCO):**
   - Indicated for preoperative physiologic risk stratification prior to potential surgical resection.
4. **Cardiology Consultation / Antiplatelet Management (Critical Safety Consideration):**
   - Patient is on **dual antiplatelet therapy (prasugrel 10 mg + aspirin 81 mg)** following MI on 2022-04-16 (>2 years ago).
   - **Prasugrel must be held prior to any invasive biopsy or thoracic surgical procedure** (typically 7 days prior, continuing aspirin 81 mg if approved by cardiology) to mitigate procedural bleeding risk. Coordinate with Cardiology before scheduling invasive procedures.
5. **Patient Communication:**
   - Inform the patient that because comparison with his 2022 outside CT shows definite growth (5 mm to 11 mm), a 3-month surveillance CT is not recommended, and expedited staging (PET-CT) and specialist evaluation are indicated.

---

## 5. Actions Completed in the EHR

- Reviewed all clinical documentation, including the 2024-05-29 Primary Care Progress Note, 2024-05-15 CTA Chest Diagnostic Report, 2022-11-08 Scanned Outside Low-Dose Chest CT Report, active problem list, and active medication list (identifying DAPT with prasugrel + aspirin).
- Created an urgent care coordination task/referral to **Thoracic Surgery / Pulmonary Nodule Clinic** for evaluation of the growing 11 mm RUL solid nodule (tissue diagnosis and/or surgical resection following PET-CT staging).
- Initiated an urgent care coordination task/referral to **Cardiology** for peri-procedural DAPT (prasugrel + aspirin) management prior to biopsy/surgery.
- *Pending EHR order entry (interrupted before final submission):* Sign the Cardiology care task, place catalogue orders for **FDG PET-CT** and **PFTs**, and sign the consult note in the EHR.