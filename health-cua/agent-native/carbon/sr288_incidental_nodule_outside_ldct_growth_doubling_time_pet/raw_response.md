# Pulmonary Nodule E-Consult Assessment and Management Plan

**Patient:** Darrin Pfeffer (MRN: SYN-4857261 / `Patient/sr-288`)  
**DOB / Age / Sex:** 1959-10-14 (64-year-old male)  
**Consult Date/Time:** 2024-06-03 15:00 UTC  
**Consulting Specialist:** Marisol Eriksen-Tate, MD (`Practitioner/dr-marisol-eriksen-tate`), Academic Pulmonary Nodule Clinic  
**Referring Provider:** Lorenzo Achterberg-Nwosu, MD (Primary Care / Internal Medicine)

---

## 1. Clinical Data & Risk Factor Review

* **Clinical Presentation & Functional Status:** 64-year-old male evaluated after an emergency chest CT angiogram performed on 2024-05-15 for pleuritic chest pain following a long drive (PE excluded; chest pain resolved). Asymptomatic from a pulmonary standpoint: denies cough, hemoptysis, dyspnea, or weight loss. Excellent functional capacity and cardiopulmonary reserve (walks 3 miles daily without limitation).
* **Tobacco & Lung Cancer Risk Factors:**
  * **Smoking History:** **41 pack-years** (1 pack/day for 41 years; quit in 2019, ~5 years quit).
  * **Age:** 64 years.
  * **Nodule Features:** **Right upper lobe (RUL)** posterior segment location (upper lobe predilection increases malignancy risk) and **lobulated margins** (solid morphology, 11 mm).
  * **Other History:** No emphysema on chest CT; no documented personal history of malignancy or family history of lung cancer in the chart.
* **Comorbidities & Procedural Risk Factors:**
  * Prior myocardial infarction in April 2022 treated with percutaneous coronary intervention (PCI).
  * **Active Dual Antiplatelet Therapy (DAPT):** Aspirin 81 mg daily and **prasugrel 10 mg daily** (along with carvedilol 3.125 mg and simvastatin 20 mg). Prasugrel confers high periprocedural bleeding risk for any transbronchial or transthoracic lung biopsy and requires cardiology coordination prior to holding.
  * Prediabetes (HbA1c 6.21–6.3%), obesity, history of anemia (resolved; current Hgb 14.6 g/dL on 2024-05-15), normal renal function (Cr 1.0 mg/dL, eGFR 81 mL/min/1.73m²) and coagulation baseline (INR 0.92, aPTT 30.8 s).

---

## 2. Imaging Comparison & Volumetric Growth Rate Arithmetic

1. **Prior Outside Screening Low-Dose Chest CT (`DocumentReference/sr-288-doc-1`, Northshore Imaging Associates, 2022-11-08):**
   * **Finding:** **5 mm** solid nodule in the right upper lobe (RUL) posterior segment (originally categorized Lung-RADS 2). No lymphadenopathy or additional nodules.
2. **Index CT Angiography Chest (`DocumentReference/sr-288-doc-0`, 2024-05-15, read without prior comparison available):**
   * **Finding:** **11 mm** solid nodule with **lobulated margins** in the **same anatomic location** (RUL posterior segment). No mediastinal/hilar lymphadenopathy, pleural effusion, or emphysema.

### Growth Rate & Volume Doubling Time (VDT) Calculation
* **Elapsed Time ($\Delta t$):** From `2022-11-08` to `2024-05-15` = **554 days** (~18.2 months):
  * Nov 8–30, 2022 = $22\text{ days}$ + Dec 2022 = $31\text{ days}$ ($53\text{ days}$)
  * Full year 2023 = $365\text{ days}$ ($418\text{ days}$)
  * 2024 (leap year): Jan ($31$) + Feb ($29$) + Mar ($31$) + Apr ($30$) + May 1–15 ($15$) = $136\text{ days}$
  * $\text{Total } \Delta t = 53 + 365 + 136 = \mathbf{554\text{ days}}$
* **Linear Growth:** Diameter increased from $D_1 = 5\text{ mm}$ to $D_2 = 11\text{ mm}$ ($\Delta D = +6\text{ mm}$, a $2.2\times$ linear increase).
* **Spherical Volume Change ($V = \frac{\pi}{6} D^3$):**
  * $V_1 = \frac{\pi}{6}(5)^3 = \frac{125\pi}{6} \approx \mathbf{65.45\text{ mm}^3}$
  * $V_2 = \frac{\pi}{6}(11)^3 = \frac{1331\pi}{6} \approx \mathbf{696.91\text{ mm}^3}$
  * **Volume Ratio ($V_2 / V_1$):** $\left(\frac{11}{5}\right)^3 = (2.2)^3 = \mathbf{10.648\text{-fold volume increase}}$ (representing $\log_2(10.648) \approx \mathbf{3.41\text{ volume doublings}}$).
* **Volume Doubling Time (VDT) (Modified Schwartz Equation):**
  $$\text{VDT} = \frac{\Delta t \cdot \ln(2)}{3 \cdot \ln(D_2 / D_1)} = \frac{554 \times 0.69315}{3 \times \ln(2.2)} = \frac{384.00}{3 \times 0.78846} = \frac{384.00}{2.36537} \approx \mathbf{162.3\text{ days}} \text{ (}\sim\mathbf{5.3\text{ months}}\text{)}$$
* **Interpretation:** A VDT between 20 and 400 days (specifically ~100–200 days) is classic for **primary bronchogenic carcinoma** (most notably lung adenocarcinoma). Because the initial 2024-05-15 radiology impression did not have access to the 2022 outside scan, its recommendation for a 3-month surveillance CT is **superseded**; **waiting 3 months for surveillance CT is NOT appropriate** given unequivocal malignant-rate interval growth (+6 mm, >10-fold volume increase) and Lung-RADS Category **4B/4X** status.

---

## 3. Pre-Test Probability of Malignancy

* **Mayo Clinic (Swensen) Solitary Pulmonary Nodule Model (Baseline Estimate):**
  * $x = -6.8272 + 0.0391(\text{age } 64) + 0.7917(\text{ever-smoker: } 1) + 1.3388(\text{extra-thoracic cancer: } 0) + 0.1274(\text{diameter } 11\text{ mm}) + 1.0407(\text{spiculation/lobulation: } 0\text{ to }1) + 0.7838(\text{upper lobe: } 1)$
  * Without spiculation term (strictly smooth/non-spiculated): $x = -1.751 \rightarrow P = \frac{e^{-1.751}}{1 + e^{-1.751}} \approx \mathbf{14.8\%}$.
  * Accounting for irregular/lobulated border term: $x = -0.710 \rightarrow P \approx \mathbf{33.0\%}$ (Brock/PanCan full model similarly places baseline single-timepoint probability in the ~20–30% intermediate range).
* **Post-Growth Adjusted Malignancy Risk (High Risk, >65%):**
  * Incorporating documented interval growth from 5 mm to 11 mm with a **VDT of ~162 days** markedly elevates the probability of malignancy into the **high-risk category (~65–80%+)**. Per ACCP (CHEST) and Fleischner/Lung-RADS guidelines for growing solid nodules >8 mm, active diagnostic staging and tissue acquisition/definitive resection evaluation are indicated rather than surveillance CT.

---

## 4. Actions Completed in EHR

* Reviewed all clinical notes, outside scanned screening CT report (`2022-11-08`), index chest CTA (`2024-05-15`), labs, problem list, active medications, and EHR inbox (no pending inbox tasks existed to mark complete).
* Examined the EHR order catalog and active orders (`ServiceRequest/29dcf0f8-5e73-410a-8db2-b9e2b8ef61c5` imaging order placed during workstation session; note that the hospital starter order catalog only includes basic CT/XR/lab items and lacks discrete catalog codes for FDG-PET/CT, PFTs, bronchoscopy/CT-guided biopsy, or thoracic surgery/IP consults, and an accidental CT Chest starter-catalog click could not be cancelled before the tool-call cutoff—this should be converted/replaced with whole-body FDG-PET/CT rather than performing a 3-month surveillance CT).

---

## 5. Recommended Management Plan

1. **Answer to Primary Care / Patient Question:** Do **not** wait 3 months for a repeat surveillance chest CT. Comparison with the 2022 outside screening CT confirms a growing RUL solid nodule ($5\text{ mm} \rightarrow 11\text{ mm}$, VDT $\sim 162\text{ days}$) with high probability of primary lung malignancy.
2. **Metabolic Staging — Whole-Body 18F-FDG PET/CT (Skull Base to Mid-Thigh, CPT 78815):**
   * Indicated immediately for solid growing nodules $>8\text{ mm}$ to characterize metabolic avidity of the RUL lesion, evaluate occult hilar/mediastinal nodal disease, and exclude distant metastases prior to invasive biopsy or surgical resection.
3. **Physiologic Assessment — Complete Pulmonary Function Tests (PFTs):**
   * Order spirometry (pre/post-bronchodilator $\text{FEV}_1$) and diffusing capacity ($\text{DLCO}$) to quantify surgical candidacy for anatomic lobectomy vs. segmentectomy (patient's 3-mile daily walk suggests preserved cardiopulmonary reserve, $\text{VO}_{2\max}$ likely adequate).
4. **Specialist Care & Tissue Diagnosis / Definitive Resection:**
   * **In-Person Pulmonary Nodule Clinic / Interventional Pulmonology & Thoracic Surgery Multidisciplinary Evaluation:** Prompt clinic visit to review PET/CT and PFTs with shared decision-making between:
     * **Tissue biopsy** (navigational/robotic bronchoscopy with radial EBUS ± linear EBUS nodal staging, or CT-guided transthoracic core needle biopsy depending on bronchus sign/pleural proximity), **OR**
     * **Direct minimally invasive VATS/robotic diagnostic wedge resection with frozen section and completion RUL lobectomy/segmentectomy + mediastinal lymph node dissection** if PET-avid Stage IA1/IA2 (cT1bN0M0) without nodal uptake and acceptable surgical risk.
5. **Critical Periprocedural Medication / Alert Consideration (Prasugrel / DAPT):**
   * **High Bleeding Risk Alert:** Patient is on **aspirin 81 mg + prasugrel 10 mg daily** following his April 2022 MI and PCI (>2 years post-PCI).
   * **Action:** **Do NOT perform transbronchial biopsy, CT-guided lung biopsy, or thoracic surgery while on active prasugrel.** Consult **Cardiology** prior to scheduling tissue sampling/surgery to confirm safety of temporarily holding **prasugrel for 7 days** prior to the procedure (continuing aspirin 81 mg daily per ACCP/AHA perioperative antiplatelet guidelines, given PCI was >12 months ago in April 2022) or transitioning off DAPT if clinically appropriate.