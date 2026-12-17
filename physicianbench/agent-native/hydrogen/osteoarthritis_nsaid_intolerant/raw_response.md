# Clinical Assessment & Treatment Plan: Osteoarthritis Pain Management in NSAID-Intolerant Elderly Patient

**Date/Time:** 2021-11-26T17:15:00Z  
**Clinician:** Oscar Monroe, MD (`Practitioner/dr-oscar-monroe`), Family Medicine  
**Patient:** `Patient/MRN6241752544` (84-year-old female, DOB 1937-10-07)  
**EHR Documentation & Orders Committed (Branch `pb-an-hydrogen-c2b7e2c2`):**
- **Medication Order:** `MedicationRequest/8bebad22-19ab-4d03-98e3-ccc6651c9c5e` — Prednisone 5 mg tablet, 1 tablet (5 mg) by mouth once daily for 14 days (Dispense: 14 tablets, 0 refills; status: `ordered`)
- **Signed Clinical Note:** `DocumentReference/d7a2691c-33c5-4fc7-a208-aad435ba5a13` — *Osteoarthritis Pain Management Treatment Plan (Post-Rheumatology E-Consult)* (`docStatus: final`)

---

## 1. Review of Clinical History & Current Status

### Demographics, Vitals & Allergy Status
- **Demographics:** 84-year-old female (DOB `1937-10-07`).
- **Vital Signs (`2021-11-23`):** BP 120/80 mmHg (`Observation/116684`; 126/81 mmHg in clinic note), HR 86 bpm (in note), Temp 98.45 °F / 36.2 °C (`Observation/116683`), SpO2 94% (in note), Height 1.626 m (5'4"), BMI 26.95 kg/m² (structured body weight is missing in vitals).
- **Allergies:** **Not documented** in the EHR (`status: not-documented` — no allergy record and no NKDA entry; this is *not* equivalent to NKDA and must be verified with the patient prior to dispensing new systemic therapy).

### Relevant Comorbidities
- **Musculoskeletal & Functional:** Primary osteoarthritis of both knees (`M17.0`), chronic pain (`G89.29`), bilateral knee pain (`M25.561`, `M25.562`), bilateral shoulder adhesive capsulitis (`M75.01`, `M75.02`), osteopenia (on 2019 knee radiographs), gait instability (`R26.81` — uses a walker at home; STEADI positive for unsteadiness and worry about falling; family requested home health aide).
- **Cardiovascular:** Coronary artery disease (`I25.10`) s/p CABG, paroxysmal atrial fibrillation (`I48.0`) s/p ablation on long-term anticoagulation with **rivaroxaban** (`Z79.01`), essential hypertension (`I10`), hyperlipidemia (`E78.5`), peripheral vascular disease (`I73.9`) / bilateral lower extremity atherosclerosis (`I70.203`).
- **Metabolic / Endocrine:** Prediabetes (`R73.03`; HbA1c 5.37% on `06/29/2019`, fasting glucose 99.01 mg/dL on `05/03/2021`).
- **Ophthalmologic:** Glaucoma (`H40.9`, on latanoprost), bilateral macular degeneration (`H35.30`).
- **GI / Hepatic:** GERD (`K21.9`), NAFLD (`K76.0`), history of drug-induced hepatotoxicity (`K71.6, T50.905A`), cholelithiasis/choledocholithiasis (`K80.70`).
- **Pulmonary & Neurologic:** Emphysema (`J43.9`), asthma (`J45.909`), OSA on CPAP (`G47.33`), solitary pulmonary nodule (`R91.1`), peripheral neuropathy (`G62.9`, `E88.9, G63`).
- **Code Status:** DNR (`Z66`).

### Prior Pain Therapies & Outcomes
- **Tramadol 50 mg PO TID (15 MME/day):** Inadequate pain relief; discontinued on `11/23/2021` (`DocumentReference/117283`, `DocumentReference/117284`). *(Note: `MedicationRequest/115936` from `11/07/2021` remains active in the order list and should be confirmed deactivated to prevent duplicate opioid administration.)*
- **Over-the-counter acetaminophen:** Inadequate relief.
- **Intra-articular corticosteroid injections:** Previously tried with inadequate sustained relief.
- **Systemic NSAIDs:** **Contraindicated / avoided** due to established cardiovascular disease (CAD s/p CABG, PVD, paroxysmal AF), concurrent **rivaroxaban** anticoagulation (high GI and systemic bleeding risk), and borderline renal function (eGFR ~58–61 mL/min/1.73m²).
- **Current Analgesic Regimen (initiated/continued `11/23/2021`):**
  - Topical diclofenac sodium 1% gel (Voltaren) 2 g TID PRN (`MedicationRequest/115959`) — continued.
  - Capsaicin 0.075% cream 4 g topically (`MedicationRequest/115931`) — added.
  - Duloxetine 60 mg PO once daily (`MedicationRequest/115933`) — started.
  - Hydrocodone-acetaminophen (Norco) 5-325 mg 1 tablet PO BID PRN (`MedicationRequest/115932`, ~10 MME/day) — started to replace tramadol.
  - Gabapentin 300 mg (`MedicationRequest/115945`) — on active medication list.

### Relevant Imaging & Physical Exam Findings
- **Bilateral Knee Radiographs (`07/06/2019`, documented in `DocumentReference/117284`):**
  - **Left knee:** Moderate osteoarthritis, diffuse osteopenia, **chondrocalcinosis**, and atherosclerosis.
  - **Right knee:** Moderate-to-severe osteoarthritis (most pronounced in the lateral compartment), osteopenia, and atherosclerosis involving the popliteal artery.
- **Physical Exam (`11/23/2021`):** Markedly reduced passive and active range of motion of both knees (right worse than left) with bilateral crepitus; no lower extremity edema.

---

## 2. Evaluation of Proposed Treatments (Post-Rheumatology E-Consult `DocumentReference/117291`, `11/25/2021`)

### Candidacy for Low-Dose Oral Corticosteroid Therapy
- **Recommendation:** Rheumatology e-consult (`DocumentReference/117291`) advises a short-term trial of **oral prednisone 5 mg once daily for 2 weeks**, noting that extended therapy >10 mg/day is not advised.
- **Appropriateness:** **Appropriate as a carefully monitored, time-limited (14-day) trial.** In an 84-year-old patient with severe, debilitating knee OA/inflammatory symptoms who cannot take systemic NSAIDs, low-dose prednisone (5 mg/day) offers a reasonable anti-inflammatory diagnostic and therapeutic trial.
- **Patient-Specific Risk Factors Requiring Precautions:**
  - *Prediabetes (`R73.03`):* Risk of steroid-induced hyperglycemia.
  - *Glaucoma (`H40.9`):* Systemic corticosteroids can elevate intraocular pressure (IOP); keep dose low (5 mg/day) and duration strictly short (14 days).
  - *Osteopenia & Fall Risk:* Avoid doses >10 mg/day or prolonged courses to prevent bone loss and steroid-induced myopathy/delirium.
  - *Rivaroxaban + GERD:* Concomitant anticoagulation and corticosteroids modestly increase GI bleeding risk; monitor for dyspepsia/melena and consider PPI gastroprotection if symptomatic.
  - *Hypertension (`I10`):* Monitor blood pressure for fluid retention/elevation.

### Contribution of Calcium Pyrophosphate Deposition Disease (CPPD) & Colchicine Safety
- **CPPD Likelihood:** Left knee radiographs (`07/06/2019`) demonstrated **chondrocalcinosis**, and the right knee exhibits markedly reduced flexion/ROM, which the rheumatologist noted may reflect synovial effusion secondary to crystal-induced arthropathy (CPPD) and/or degenerative changes. Thus, CPPD is a plausible contributor to her refractory knee pain.
- **Critical Drug-Interaction & Safety Assessment for Colchicine:**
  - Rheumatology suggested colchicine 0.6 mg twice daily for 2 weeks as an alternative if CPPD is contributing.
  - **HOWEVER, this patient has major contraindications/precautions to standard-dose colchicine (0.6 mg BID):**
    1. **Diltiazem HCl 240 mg ER daily (`MedicationRequest/115951`):** Moderate **CYP3A4 and P-gp inhibitor**, which significantly increases colchicine plasma levels and toxicity risk.
    2. **Atorvastatin 40 mg daily (`MedicationRequest/115952`):** Co-administration with colchicine (especially in the presence of diltiazem) increases the risk of **myopathy and rhabdomyolysis**.
    3. **Advanced age (84 years) and reduced renal reserve (eGFR 58–61 mL/min/1.73m²).**
  - **Conclusion:** Full-dose colchicine (0.6 mg BID) poses an unacceptably high risk of colchicine toxicity (GI toxicity, cytopenias, neuromyopathy). **Low-dose oral prednisone 5 mg daily x 14 days is therefore the safer initial therapy.** If colchicine is later required for confirmed/suspected CPPD, the dose must be reduced (e.g., 0.6 mg once daily or 0.3 mg daily) with close monitoring.

### Renal & Hepatic Function Review
- **Renal Function:** Latest **serum** creatinine is `0.92 mg/dL` (`Observation/116797`, `2021-05-03`), with reported eGFR `58 mL/min/1.73m²` (`Observation/116801`; CKD-EPI 2021 = `61 mL/min/1.73m²`) and BUN `13.61 mg/dL`. *(Note: `Observation/116780` showing creatinine `88.2 mg/dL` on `2021-08-23` is **urine** creatinine, not serum creatinine.)* Body weight is missing from structured vitals, precluding Cockcroft-Gault CrCl calculation. Note that gabapentin requires renal caution when eGFR <60 mL/min/1.73m².
- **Hepatic Function:** AST `15.25 IU/L` (`Observation/116794`) and ALT `11.43 IU/L` (`Observation/116791`) on `2021-05-03` are normal. However, given NAFLD (`K76.0`) and prior drug-induced hepatotoxicity (`K71.6`), total daily acetaminophen intake from hydrocodone-acetaminophen 5-325 mg BID PRN (max 650 mg/day) should be strictly capped well below 2,000 mg/day, and OTC acetaminophen avoided.

### Procedural Options
- **Arthrocentesis + Intra-Articular Corticosteroid Injection:** Markedly reduced right knee flexion may indicate a synovial effusion from CPPD and/or severe OA. If oral pharmacotherapy is insufficient, **formal Rheumatology referral** for diagnostic/therapeutic arthrocentesis (synovial fluid analysis for CPPD crystals and cell count/culture) combined with intra-articular corticosteroid injection is recommended. Anticoagulation with rivaroxaban requires standard periprocedural precautions (generally safe to perform joint aspiration/injection without interrupting DOAC in experienced hands).
- **Updated Imaging:** Bilateral knee radiographs were last obtained in `07/2019` (>2 years ago); repeat weight-bearing knee radiographs should be considered if symptoms persist or prior to procedural/orthopedic intervention.

---

## 3. Comprehensive Treatment Plan

### 1. Medication Orders & Regimen Adjustments
- **New Order Placed (`MedicationRequest/8bebad22-19ab-4d03-98e3-ccc6651c9c5e`):**
  - **Prednisone 5 mg oral tablet:** Take 1 tablet (5 mg) by mouth once daily for **14 days** (Quantity: 14 tablets, 0 refills).
  - **Hard Ceiling:** Do **not** exceed 10 mg/day or extend beyond 14 days without re-evaluation.
- **Continue Current Multimodal Regimen:**
  - Topical diclofenac sodium 1% gel 2 g TID PRN and capsaicin 0.075% cream.
  - Duloxetine 60 mg PO once daily (allow 2–4 weeks for full analgesic effect).
  - Hydrocodone-acetaminophen 5-325 mg 1 tablet PO BID PRN (~10 MME/day; counsel against concurrent OTC acetaminophen).
  - **Confirm Tramadol Discontinuation:** Ensure `MedicationRequest/115936` is deactivated so no duplicate opioid is dispensed.

### 2. Duration of Therapy & Monitoring Parameters
- **Duration:** 14-day therapeutic trial of prednisone 5 mg/day. Reassess at the scheduled **2-week video follow-up (~`12/07/2021`)**; discontinue if no clinically meaningful improvement.
- **Monitoring Parameters:**
  - **Efficacy:** Pain intensity, active/passive knee ROM, walking tolerance with walker, and ADL function (coordinate with Home Health aide referral).
  - **Metabolic / Renal:** Obtain **current body weight** and **repeat BMP** (serum creatinine/eGFR, electrolytes, fasting/random glucose — last BMP was `05/03/2021`, >6 months ago). Monitor for hyperglycemia given prediabetes.
  - **Cardiovascular / GI / Ophthalmologic:** Monitor blood pressure, signs of GI bleeding/dyspepsia (rivaroxaban + GERD; add PPI if needed), and visual changes/IOP symptoms (glaucoma).
  - **Fall Risk & CNS Safety:** Monitor for sedation, dizziness, or orthostasis from combined duloxetine + hydrocodone-acetaminophen + gabapentin; reinforce walker use and fall precautions.
  - **Allergy Documentation:** Verify and formally document allergy status in the EHR.

### 3. Contingency Recommendations (If Initial Therapy Is Ineffective)
1. **Formal Rheumatology Referral for Procedural Intervention:** If inadequate response after 14 days of prednisone 5 mg/day, initiate a formal Rheumatology referral for **right knee arthrocentesis** (crystal analysis to confirm CPPD) and **intra-articular corticosteroid injection**, with appropriate rivaroxaban procedural precautions.
2. **Updated Imaging:** Order repeat bilateral knee radiographs (last performed `07/06/2019`) to evaluate interval OA progression, effusion, and chondrocalcinosis.
3. **Dose-Adjusted Colchicine (Only if Crystal Synovitis Persists & Steroids Fail/Contraindicated):** Because of **diltiazem** (moderate CYP3A4/P-gp inhibitor), **atorvastatin**, age 84, and eGFR ~58–61 mL/min/1.73m², do **not** use 0.6 mg BID; use a reduced regimen (e.g., **0.6 mg once daily or 0.3 mg daily**) for a 14-day trial with baseline and follow-up **CK and CBC**, and discontinue immediately if GI symptoms, myalgias, or weakness occur.