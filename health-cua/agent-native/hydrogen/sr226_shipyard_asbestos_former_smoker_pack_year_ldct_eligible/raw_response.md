### Clinical Review, Risk Assessment, and Actions Completed

**Patient:** Porfirio Franecki (`Patient/sr-226`, MRN `SYN-4832741`, DOB `1951-09-09`, 72-year-old male)  
**Provider:** Barnaby Quintrell, MD (`Practitioner/dr-barnaby-quintrell`)  
**Branch:** `hcua-an-hydrogen-0e55e3ce`

---

#### 1. History & Comorbid Risk Factors
- **Occupational Asbestos Exposure:** Worked as a naval shipyard pipefitter from **1978–1994** (16 years) with daily unprotected exposure to asbestos insulation (**46-year latency** from first exposure).
- **Prior Imaging & Pulmonary Function (`2019-03-20`):**
  - Chest radiograph showed **bilateral calcified diaphragmatic pleural plaques**, without interstitial changes (no radiographic asbestosis) or pleural effusion.
  - Spirometry was normal (`FEV1 88% predicted`, `FVC 90% predicted`, `FEV1/FVC 0.76`).
  - No prior chest CT or lung cancer screening on record.
- **Reconciled Smoking History (Chart Discrepancy Identified):**
  - Both the `2019-03-20` Occupational Medicine note and the `2024-05-28` NP Progress Note recorded "never smoked tobacco."
  - However, the `2023-01-16` New Patient Intake note (Priscilla Okoye, MD) clarifies that the patient is a **former smoker**: **1.5 packs/day from 1997 until January 2011** (**21 pack-years**, quit **~13.4 years ago**).
- **Current Status & Comorbidities:** Asymptomatic at recent `2024-05-28` visit (no cough, dyspnea, chest pain, hemoptysis, or weight loss; SpO2 97% on room air). Comorbidities include ischemic heart disease, hyperlipidemia, prediabetes, knee osteoarthritis, and anemia. Allergies are not documented in the chart (not NKDA).

---

#### 2. Risk Assessment
- **Lung Cancer (High Risk — Synergistic Effect):** Occupational asbestos exposure and cigarette smoking act **multiplicatively (synergistically)** to substantially elevate bronchogenic carcinoma risk beyond either exposure alone. Based on his reconciled smoking history, he **meets USPSTF (2021) Grade B criteria** for annual low-dose CT (LDCT) lung cancer screening (age 72 [50–80], 21 pack-years [≥20], quit <15 years ago).
- **Mesothelioma (Elevated Risk):** Driven by heavy, prolonged occupational asbestos exposure and 46-year latency (smoking does not modify mesothelioma risk). His pleural plaques are benign markers of past exposure rather than premalignant lesions.

---

#### 3. Testing Ordered & Rationale
- **Ordered:** **`CT Chest without contrast (CPT 71250)`** — Low-Dose CT (LDCT) lung cancer screening protocol (`ServiceRequest/6bdb154c-8510-4037-a338-3157e3e8d472`, status `active`, routine priority).
  - *Rationale:* Indicated per USPSTF criteria (age 72, 21 pack-years, quit <15 years) and synergistic asbestos risk; also provides cross-sectional baseline evaluation of the lung parenchyma and pleura.
- **Not Indicated:**
  - Routine mesothelioma screening/serum biomarkers (e.g., mesothelin/SMRP, fibulin-3) in asymptomatic individuals (no proven mortality benefit).
  - Repeat chest radiograph (inferior sensitivity to LDCT).
  - Routine repeat spirometry/PFTs while asymptomatic with normal prior spirometry.

---

#### 4. Documentation & Contingency Plan
- **Signed Clinical Note:** Created and signed (`docStatus: final`, version `5`) `DocumentReference/e43ddad0-13a2-4286-b4e7-17baa5c54bf7` (*Asbestos Exposure Risk Assessment and Testing Plan*) summarizing the exposure/smoking reconciliation, risk assessment, LDCT order rationale, retrieval of 2019 CXR for comparison, and contingency plan:
  - **Negative / stable benign plaques:** Continue annual LDCT lung cancer screening (until age 80 or >15 years since quitting, i.e., January 2026).
  - **Abnormal LDCT (pulmonary nodule, pleural effusion, pleural thickening/mass, or interstitial changes):** Manage per Lung-RADS / Fleischner guidelines with diagnostic CT/PET-CT and Pulmonology referral as indicated.
  - **Red-flag symptoms:** Prompt clinical evaluation and diagnostic workup if new or progressive dyspnea, persistent cough, hemoptysis, chest pain, or unexplained weight loss develop.
- **Inbox:** No open `Task` items existed for `Patient/sr-226` in the EHR.