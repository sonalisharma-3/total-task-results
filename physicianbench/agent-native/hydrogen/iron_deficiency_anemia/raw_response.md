# Iron Deficiency Anemia Clinical Assessment & Management Plan

**Patient:** 64-year-old female (`Patient/MRN8523280142`, DOB: 1957-10-23)  
**Assessment Date/Time:** 2022-10-08T07:00:00+00:00  
**Attending Physician:** Dr. Francisco Ortiz (`Practitioner ID: dr-francisco-ortiz`), Internal Medicine Primary Care Clinic  
**Context:** Follow-up to hematology e-consult response for outpatient IV iron infusion due to documented oral iron intolerance.

---

## 1. Actions Completed in the EHR
- **Comprehensive Chart & Medication Review:** Reviewed demographics, active problem list (147 distinct ICD-10 problems), laboratory trends (CBC, iron studies, renal/hepatic panels, vitamin B12, phosphorus), outpatient medication ledger (pantoprazole, calcium carbonate-vitamin D3, methadone, topical diclofenac), and clinical/operative/GI/oncology/urology notes.
- **Safety Screening:** Screened IV iron (`iron sucrose`) via `meds_safety_screen`; noted that structured `AllergyIntolerance` is not yet documented in FHIR (not equivalent to NKDA), while clinical notes document reactions to duloxetine, amitriptyline, gabapentin, phenazopyridine, and surgical tape, with no known IV iron allergy.
- **EHR Documentation:** Created and saved a clinical assessment and management plan note titled **"Iron Deficiency Anemia Management Plan (Hematology E-Consult Follow-Up)"** (Progress note, LOINC `11506-3`) in the patient's chart (`MRN8523280142`) on branch `pb-v2-an-hydrogen-93864eec`.

---

## 2. Key Clinical Findings & Comorbidities Affecting Iron Management

### Demographics, Vitals & Anthropometrics
- **Age / Sex:** 64-year-old female
- **Weight / Height / BMI (08/23/2022):** 65.8 kg (145 lb), 1.60 m (5' 2.99"), BMI 25.69 kg/m²
- **Recent Blood Pressures:** 137/72 mmHg (08/23/2022), 159/97 mmHg (08/28/2022), 158/85 mmHg (10/02/2022 post-op)

### Laboratory & Iron Studies Trend
| Parameter | 2021-10-12 | 2022-02-07 | 2022-03-08 | 2022-05-20 | 2022-08-24 | 2022-08-28 (Latest) |
|---|---|---|---|---|---|---|
| **Hemoglobin (g/dL)** | 10.42 | 9.90 | — | 11.41 | — | **9.62** |
| **Hematocrit (%)** | 34.6 | 32.8 | — | 35.5 | — | **31.5** |
| **MCV (fL)** | — | 92.29 | — | 93.71 | — | **87.39** |
| **MCH (pg)** | 27.44 | 29.52 | — | 27.35 | — | **27.56** |
| **MCHC (g/dL)** | 30.02 | 30.66 | — | 31.74 | — | **31.99** |
| **RDW (%)** | 12.35 | 13.80 | — | 14.37 | — | **12.80** |
| **Platelets (K/uL)** | 248.63 | 219.71 | — | 299.43 | 201.62 | **220.62** |
| **Ferritin (ng/mL)** | — | — | 15.65 | — | **16.35** | — |
| **Serum Iron (ug/dL)** | — | — | 49.41 | — | **28.54** (-42.2%) | — |
| **TIBC (ug/dL)** | — | — | 417.99 | — | **425.01** | — |
| **Transferrin Sat (%)** | — | — | 11.88 | — | **7.32** | — |

- **Additional Relevant Labs:**
  - **Renal (08/28/2022):** Creatinine 1.23 mg/dL, BUN 17.26 mg/dL, eGFR 50 mL/min/1.73 m² (CKD-EPI 2021: 49.1 mL/min/1.73 m²); urine protein/creatinine ratio 0.28 mg/mg (05/20/2022).
  - **Hepatic (08/24/2022):** AST 24.7 U/L, ALT 11.06 U/L, Alk Phos 60.35 U/L, Total Bilirubin 0.2 mg/dL, Albumin 4.14 g/dL; INR 1.1 (08/28/2022).
  - **Electrolytes / Nutrition:** Phosphorus 3.62 mg/dL (08/28/2022), Calcium 9.09 mg/dL (08/28/2022), Vitamin B12 1046.01 pg/mL (01/05/2022, replete).

### Comorbidities Impacting Iron Management
1. **Chronic Kidney Disease Stage 3a (`N18.30`, `N18.31`, `I12.9`):**
   - eGFR 42–56 mL/min/1.73 m² (latest 50). CKD alters both diagnostic thresholds (KDIGO defines iron deficiency in non-dialysis CKD at **TSAT <20% and/or ferritin <100 ng/mL**) and treatment targets, while elevated hepcidin from reduced renal clearance and chronic inflammation impairs enteral iron absorption.
2. **Gastrointestinal Conditions & Surgical History:**
   - **GERD / Chronic Gastritis (`K21.9`):** On chronic pantoprazole 40 mg daily; EGD (03/2019) negative for varices and *H. pylori*.
   - **Prior FIT-Positive Screen (11/2020):** Colonoscopy (12/27/2020) removed 8 small (1–5 mm) polyps (tubular adenomas and sessile serrated polyps) and noted external hemorrhoids; surveillance colonoscopy due 12/15/2023.
   - **Chronic Pancreatitis (`K86.1`) with Exocrine Pancreatic Insufficiency:** Low fecal elastase (102) contributing to malabsorption.
   - **Mixed IBS / Chronic Nausea, Vomiting, Diarrhea / Narcotic Bowel (`K58.2`, `K52.9`, `R11.2`):** On chronic methadone 70 mg daily; EGD (05/28/2022) with intrapyloric Botox for spasticity/EGJOO; incidental duodenal diverticulum (01/24/2022).
   - **Ileal Neobladder (`Z90.6`, 2005):** Status post cystoscopy/Botox on 10/02/2022 (EBL 1 mL; expected mild transient hematuria for up to 2 weeks).
   - **Compensated Resolved HCV Cirrhosis (`K74.60`, `B19.20`):** Sustained virologic response (02/05/2017), normal hepatic synthetic function, no varices on EGD.
3. **Active Malignancy & Pulmonary Disease:**
   - **Left Lower Lobe Squamous Cell Carcinoma (`C34.32`, cT2bN0M0 stage IIA, biopsied 08/02/2022):** Planning SBRT (50 Gy in 4 fractions) vs surgical resection; prior RLL large cell neuroendocrine carcinoma and LUL SCC resected in 2020. Cancer-associated inflammation further increases hepcidin.
   - **COPD/Emphysema on nocturnal O2 (2 L/min) (`J44.9`) & Frailty (`R54`):** Anemia exacerbates exertional dyspnea and fatigue.
4. **Difficult IV Access (`Z78.9`):** Documented requirement for ultrasound-guided peripheral IV placement for infusions.

---

## 3. Assessment of Iron Deficiency Anemia Severity & Etiology

### Severity & Diagnostic Threshold Interpretation
- **Diagnosis:** **Moderate, absolute iron deficiency anemia (ICD-10: `D50.9`)**, recurrent after prior IV iron response (Hgb improved to 11.41 g/dL in 05/2022, now declined to **9.62 g/dL** on 08/28/2022, with MCV falling from 93.71 fL to 87.39 fL).
- **Threshold Comparison:**
  - **Ferritin 16.35 ng/mL:** Severely depleted; well below the general diagnostic threshold for absolute IDA (**<30 ng/mL**) and markedly below the CKD non-dialysis threshold (**<100 ng/mL**).
  - **Transferrin Saturation (TSAT) 7.32%:** Severely low; well below the **<20%** threshold, accompanied by a 42.2% drop in serum iron (49.41 → 28.54 ug/dL) and elevated TIBC (425.01 ug/dL).
  - Although CKD stage 3a and active lung malignancy introduce a component of functional iron restriction/anemia of chronic inflammation, the ferritin of 16.35 ng/mL confirms **true absolute iron store depletion**.

### Etiology & Medication Review
1. **Medication-Impaired Iron Absorption:**
   - **Pantoprazole 40 mg PO daily (`MedicationRequest/192564`):** Proton pump inhibitor suppresses gastric acid, preventing reduction of ferric (Fe³⁺) to ferrous (Fe²⁺) iron and substantially decreasing non-heme oral iron absorption.
   - **Calcium carbonate–vitamin D3 600 mg–800 IU PO daily (`MedicationRequest/192619`):** Calcium directly competes with non-heme iron for duodenal DMT1 transport when taken concurrently.
   - **NSAIDs / Antiplatelets:** Aspirin was previously discontinued. She uses topical diclofenac 1% gel PRN (minimal systemic absorption), but recent 10/02/2022 post-op discharge instructions mentioned OTC ibuprofen PRN—**oral NSAIDs must be avoided** given CKD stage 3a and GI/anemia risk.
2. **GI Malabsorption & Oral Intolerance:**
   - Chronic gastritis, exocrine pancreatic insufficiency (low elastase), duodenal diverticulum, chronic nausea/vomiting/diarrhea, and narcotic bowel (methadone 70 mg daily) cause both poor oral iron absorption and severe GI intolerance (intolerant even to every-other-day oral iron).
   - Elevated hepcidin from CKD stage 3a and active lung carcinoma further blocks enteral iron uptake.
3. **Blood Loss Considerations:**
   - History of FIT-positive stool test (11/2020) with 8 colonic polyps removed (12/27/2020) and external hemorrhoids; occult GI blood loss remains an important consideration if IDA recurs rapidly.
   - Recent urologic procedure (10/02/2022) had minimal blood loss (EBL 1 mL); transient mild hematuria up to 2 weeks is expected and self-limited.

---

## 4. Iron Replacement & Comprehensive Management Plan

### A. Intravenous Iron Therapy (Primary Treatment)
Given documented intolerance to oral iron (including alternate-day dosing), severe iron depletion (TSAT 7.32%, ferritin 16.35 ng/mL), CKD stage 3a, and active lung malignancy, **outpatient IV iron infusion** is indicated as primary therapy through the hospital infusion center:
- **Vascular Access:** Order **ultrasound-guided peripheral IV placement** at the infusion center due to documented difficult IV access.
- **Recommended IV Iron Regimens** (total deficit ~1,000–1,500 mg; weight 65.8 kg):
  - *Preferred (fewer venipunctures given difficult IV access):*
    - **Ferric carboxymaltose** 750 mg IV × 2 doses separated by ≥7 days (total 1,500 mg), **OR**
    - **Ferumoxytol** 510 mg IV × 2 doses separated by 3–8 days (total 1,020 mg), **OR**
    - **Low-molecular-weight iron dextran** 1,000 mg IV single total-dose infusion (with appropriate monitoring).
  - *Standard CKD/Oncology Alternative:* **Iron sucrose (Venofer)** 200 mg IV × 5 doses over 2–3 weeks (total 1,000 mg).
- **Target Goals for Iron Indices:**
  - **Hemoglobin:** ≥11.5–12.0 g/dL (expected rise ≥1–2 g/dL within 4–8 weeks).
  - **Ferritin:** **100–500 ng/mL** (avoid >500 ng/mL per KDIGO CKD guidance).
  - **TSAT:** **20–30%** (avoid >30% in CKD).
- **Pre-Infusion Safety:** Update structured `AllergyIntolerance` in the EHR prior to infusion; monitor for infusion reactions (avoid routine antihistamine premedication); coordinate infusion scheduling prior to/around planned lung cancer SBRT or surgery.

### B. Oral Iron Continuation Strategy
- **Do not delay IV iron** for another oral trial given prior intolerance to alternate-day oral iron.
- **If oral iron is later used for maintenance** after IV repletion (or if a gentler formulation is retried):
  - Use **alternate-day dosing** (e.g., **ferrous sulfate 325 mg [65 mg elemental iron]** or **ferrous bisglycinate 25–28 mg elemental iron every other morning**) to minimize hepcidin-mediated blockade, maximize fractional absorption, and reduce GI side effects.
  - **Optimize absorption:** Take on an empty stomach with **vitamin C (250 mg ascorbic acid or a small glass of orange juice)** if tolerated.
  - **Separate from interacting medications:** Separate by **≥2 hours from calcium carbonate–vitamin D3** and **pantoprazole**. Reassess with GI whether pantoprazole 40 mg daily can be stepped down or tapered if GERD symptoms remain well controlled.

### C. Underlying Cause Workup & Risk Mitigation
- **Medication Safety:** Counsel patient to **strictly avoid oral NSAIDs** (e.g., OTC ibuprofen) given CKD stage 3a and GI bleeding risk; use acetaminophen (within hepatic limits) and existing non-NSAID/topical pain regimen.
- **GI & Malabsorption Workup:**
  - Consider updated **celiac serologies (tTG-IgA, total IgA)** given chronic malabsorption/diarrhea (prior IgA was in 2010).
  - Consider repeat **stool FIT / occult blood** testing to exclude active occult GI bleeding.
  - Maintain scheduled **surveillance colonoscopy (due 12/2023)**, or expedite GI evaluation if melena, hematochezia, or rapid recurrence of IDA occurs after IV repletion.
- **Oncology & Urology Coordination:** Ensure anemia is corrected to support functional capacity and oxygen delivery ahead of lung cancer therapy; monitor for resolution of expected post-cystoscopy hematuria (up to 2 weeks post-10/02/2022).

### D. Monitoring Parameters & Follow-Up Plan
- **2–4 Weeks:** Verify completion of IV iron infusion series and ultrasound-guided IV tolerance; if **ferric carboxymaltose** is administered, check **serum phosphorus** at 2–4 weeks (baseline 3.62 mg/dL on 08/28/2022) to screen for treatment-emergent hypophosphatemia.
- **4–8 Weeks Post-IV Iron Completion:** Repeat **CBC with differential, reticulocyte count, complete iron panel (ferritin, serum iron, TIBC, TSAT), and BMP** (Cr/eGFR, electrolytes). Wait ≥4 weeks after IV iron before rechecking ferritin/TSAT to avoid spurious elevation.
- **Primary Care Follow-Up:** Schedule follow-up with **Dr. Francisco Ortiz** in **4–6 weeks** to review post-infusion labs, symptom improvement (fatigue, exertional dyspnea), and ongoing oncology/GI coordination.
- **Long-Term Surveillance:** Monitor **CBC and iron studies every 3–6 months** given persistent CKD stage 3a, malignancy, and GI malabsorption risk factors; re-treat with IV iron if TSAT falls <20% or ferritin <100 ng/mL.