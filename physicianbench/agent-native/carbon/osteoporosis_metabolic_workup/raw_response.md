# ENDOCRINOLOGY CONSULTATION & OSTEOPOROSIS MANAGEMENT ASSESSMENT

- **Date/Time:** 2024-03-12 16:45:00  
- **Consultant:** Pamela Stewart, MD (Practitioner ID: `dr-pamela-stewart`), Outpatient Endocrine Clinic  
- **Patient:** MRN2445662585 (Lianna Ostrom) | **DOB:** 1963-04-18 (Age: 60 years) | **Sex:** Female  
- **Anthropometrics (most recent, 2023-12-06):** Height 1.60 m (5'3"), Weight 53.9 kg (118.8 lb), BMI 21.05 kg/m²; postmenopausal (LMP 2010-04-07)  
- **Allergies:** Aspirin (documented anaphylaxis/other reaction in preoperative evaluation)  
- **Reason for Consultation:** Guidance following newly finalized DXA bone density scan (2024-03-11) on anabolic bone therapy (abaloparatide / Tymlos): evaluation for bisphosphonate initiation vs. medication adjustment, metabolic complication assessment (calcium, vitamin D, alkaline phosphatase, renal function), and long-term osteoporosis transition strategy.

---

## 1. CLINICAL DATA REVIEW & SYNTHESIS

### A. Osteoporosis, Fracture History, and Bone Density Studies
- **Primary Diagnosis:** Postmenopausal / age-related osteoporosis (`M81.0`, active since at least 2023-03-22) with multiple fragility fractures and secondary risk factors (history of severe alcohol use disorder with cirrhosis, low-normal body weight/BMI 21.05 kg/m², chronic loop diuretic use, prior PPI exposure, peripheral neuropathy, and recurrent falls).
- **Fracture & Orthopedic History:**
  - **Bilateral distal radius and ulna fractures with malunion** (`S52.521P`, `S52.501P`, `S52.502P`, `S52.201P`, `S52.202P`) resulting from prior falls, complicated by positive ulnar variance, ulnocarpal impaction, and DRUJ arthrosis. Underwent **left wrist distal ulna resection (Darrach procedure)** on **2023-12-06**, where the operative report explicitly noted **"relatively soft" bone quality** during osteotomy.
  - **History of cervical/neck fracture** (`S12.9XXD`, documented 2023-05-05) and chronic low back pain (`M54.50`), as well as prior nasal and dentoalveolar fractures (2013) and extensive bilateral mandibular/maxillary bone grafting and dental implant reconstructions (2021–2022, with prior endosseous dental implant failure `M27.69` in 2023-06).
- **Osteoporosis Treatment History & Current Anabolic Regimen:**
  - **Current Anabolic Therapy:** **Abaloparatide (Tymlos) 80 mcg subcutaneously once daily** (documented on outpatient medication reconciliation in pre-op evaluation `DocumentReference/2342` with active disposable pen needle orders placed 2023-08-07 and 2023-08-21, and baseline/early-treatment **P1NP** orders on 2023-07-21, 2023-08-01, 2023-08-03, and 2023-08-09). This places the patient approximately **7–8 months into her anabolic abaloparatide course** as of March 2024.
  - **Supplements:** Cholecalciferol (Vitamin D3) 1,000 IU PO daily (`MedicationRequest/1527`, refilled 2024-01-29); Calcium Citrate 250 mg elemental calcium PO daily (listed on outpatient med reconciliation); Magnesium Oxide 400 mg PO daily (`MedicationRequest/1519`); Multivitamin daily; Folic acid 1 mg daily.
- **Bone Density Scan (DXA) Timeline & Interpretation:**
  - **Prior Baseline DXA:** Performed **2023-08-01** (`Procedure/1452`) at initiation of abaloparatide therapy.
  - **Current Interval DXA:** Performed **2024-03-11** (`Procedure/1412`), ~7.3 months into abaloparatide therapy (note: structured numeric T-score/g/cm² tables from the external densitometry report are not imported into FHIR `Observation`/`DiagnosticReport` fields and should be directly verified for site-specific Least Significant Change [LSC] at the lumbar spine and total hip/femoral neck; note that bilateral distal forearm malunions and left distal ulna resection invalidate forearm DXA ROI comparison). Crucially, at ~7–8 months of PTHrP analog therapy, **anabolic bone formation is active and ongoing**—whether early interval BMD shows expected early lumbar spine gain or apparent stability, **switching prematurely or co-administering a bisphosphonate at this stage is NOT indicated**.

### B. Comorbidities & Subspecialty Context
- **Hepatology / GI:** Alcohol-related cirrhosis with history of ascites (`K70.31`), **esophageal varices with prior variceal hemorrhage (2020) s/p endoscopic variceal banding x4** (`I85.00`, repeat EGD performed 2024-03-12 `Procedure/1397`), history of hepatic encephalopathy (`K76.82`, maintained on lactulose and rifaximin 550 mg BID), and gallstones (`K80.20`). Currently **compensated Child-Pugh Class A cirrhosis** (MELD improved from peak 22 in 2020 to 6–7) with sustained alcohol abstinence (sober since 2020 aside from a brief 2-month relapse ending 2022-10-22). Ascites remains diuretic-dependent (furosemide 40 mg BID + spironolactone 50 mg BID; patient noted fluid re-accumulation when attempting to reduce furosemide).
- **Nephrology / Renal:** **Stage 3a Chronic Kidney Disease (`N18.31`)** and history of **Hepatorenal Syndrome (`K76.7`) / recurrent AKI (`N17.9`)** requiring inpatient norepinephrine infusions in 2020. Baseline eGFR is 51–55 mL/min/1.73 m².
- **Neurology / Fall Risk:** Alcohol-related peripheral neuropathy (`G62.9`) affecting hands, lower legs, and feet with documented balance impairment, history of falls (`W19.XXXD`), and sedating/centrally acting medications (tizanidine 2 mg BID, hydroxyzine 25 mg Q6H PRN pruritus, trazodone 50 mg QHS, oxycodone PRN). Physical therapy referral (`Procedure/1410`) was placed 2024-03-12.

### C. Metabolic & Organ-Function Laboratory Review
*(Note: Structured lab results in the EHR are available through August 2023; same-day lab procedures `Procedure/1401, 1402, 1405, 1407, 1411` were logged on 2024-03-12 without posted numeric `Observation` values yet, so dedicated endocrine monitoring orders have been placed and active surveillance is required.)*

| Date | Total Ca (mg/dL) | Albumin (g/dL) | Albumin-Corrected Ca (mg/dL) | Phos (mg/dL) | Cr (mg/dL) | eGFR (mL/min/1.73m²) | Total ALP (U/L) [Ref 44–147] | AST / ALT (U/L) | T. Bili (mg/dL) | Other Relevant Bone/Endocrine Labs |
|---|---|---|---|---|---|---|---|---|---|---|
| **2022-10 to 11** *(pre-op table)* | 8.9 – 10.0 | — | — | — | 0.60 – 0.71 | — | **128\* – 239\*** | AST 76–89\* / ALT 19–32 | — | Mg 1.5\*–1.6 mg/dL (low-normal) |
| **2023-02-01** *(pre-op table)* | **10.4\*** | — | — | — | 0.90 | — | **148\*** | AST 45\* / ALT 41\* | — | TSH 0.04\* (transiently low; FT4 1.30; normalized later) |
| **2023-03-15** | **10.93 (High)** | 4.60 | **10.45 (High)** | 3.68 | 1.26 | 51 | — | — | — | Hypercalcemia (`E83.52`) added 2023-03-31 |
| **2023-04-12** | 9.33 | 3.54 | 9.70 | 2.93 | 0.96\* | 68 | **139.97** *(136\* in table)* | 33.6 / 19.2 | 0.7 | TSH **0.76 uIU/mL** (normal, euthyroid) |
| **2023-05-05** | 9.53 | 4.10 | 9.45 | 2.51 | 1.00 | 67 | — | — | — | **Intact PTH: 37.4 pg/mL** (normal, mid-range); UACR <10 |
| **2023-07-21** | **10.07** | 4.32 | 9.81 | 3.26 | 1.09 | 55 | **153.55 (High)** | 40.5 (H) / 24.5 | 1.2 | INR 1.06; AFP 5 ng/mL |
| **2023-08-01 / 02** | **10.04** *(10.4 in table)* | — | — | — | — | — | — | — | — | **25-OH Vitamin D: 69.87 ng/mL** (high-normal) |
| **2023-08-09** | **9.82** *(10.1 in table)* | 4.27 | **9.60** | 3.38 | **1.20** | **53** | — | — | — | Hgb 12.99 g/dL; Plt 176 K/uL |

---

## 2. ASSESSMENT OF METABOLIC COMPLICATIONS & MONITORING NEEDS

### A. Calcium Status & Hypercalcemia/Hypercalciuria Risk Assessment
1. **Baseline & Treatment-Associated Calcium Trajectory:**
   - The patient has a **documented history of hypercalcemia (`E83.52`)** prior to abaloparatide initiation, peaking at **10.93 mg/dL** on 2023-03-15 (albumin 4.6 g/dL; **albumin-corrected calcium 10.45 mg/dL**) and 10.4 mg/dL on 2023-02-01. Primary hyperparathyroidism was appropriately evaluated and appears unlikely given subsequent normocalcemia (Ca 9.53 mg/dL, corrected 9.45 mg/dL) with an **appropriately normal intact PTH of 37.4 pg/mL** on 2023-05-06, though mild autonomous/tertiary tendency or vitamin D–driven hyperabsorption must remain on the differential.
   - Around abaloparatide initiation (late July–August 2023), total serum calcium clustered at the **upper limit of normal (9.82–10.07 mg/dL; up to 10.4 mg/dL in pre-op summary table)**, with normal serum albumin (4.27–4.32 g/dL) yielding upper-normal **albumin-corrected calcium of 9.60–9.81 mg/dL**.
2. **Pharmacologic & Comorbidity Interactions Affecting Calcium:**
   - **Abaloparatide (Tymlos):** As a PTHrP(1-34) analog, abaloparatide stimulates renal tubular calcium reabsorption and transient bone resorption/mobilization. While it carries a lower incidence of hypercalcemia than teriparatide, **transient post-injection hypercalcemia (peaking 4 hours post-dose)** and **hypercalciuria** are well-recognized metabolic complications—especially in patients with **prior hypercalcemia, high-normal 25-OH vitamin D (~70 ng/mL), and CKD Stage 3a (eGFR 53 mL/min/1.73 m²)** where renal filtered calcium clearance is impaired.
   - **Timing of Blood Draws:** Blood draws must be obtained **pre-dose (≥16–24 hours after the last abaloparatide injection)** to distinguish true sustained hypercalcemia from expected transient post-injection peaks.
   - **Loop Diuretic Effect (Furosemide 40 mg BID):** Chronic high-dose furosemide promotes **renal calciuresis**, which can partially mask serum hypercalcemia while substantially **increasing urinary calcium excretion (hypercalciuria), nephrocalcinosis/nephrolithiasis risk, and negative calcium balance**, and can trigger acute spikes in serum calcium if the patient becomes volume-depleted or holds diuretics (as occurred perioperatively).
   - **7-Month Monitoring Gap:** No resulted serum calcium, albumin, or creatinine is available in the chart since 2023-08-09 (including after her 2023-12-06 wrist surgery). Immediate pre-dose metabolic reassessment is mandatory.

### B. Interpretation of Alkaline Phosphatase (ALP) Elevation
- Total alkaline phosphatase has been **persistently mildly elevated at 139.97–153.55 U/L** (hospital upper limit of normal: 147 U/L; historical range 128–239 U/L across 2021–2023).
- In this patient, total ALP elevation is **multifactorial** and requires isoenzyme differentiation rather than empirical attribution to a single cause:
  1. **Anabolic Bone Therapy Effect (Expected Osteoblastic Response):** Abaloparatide directly stimulates osteoblast differentiation and bone matrix synthesis, characteristically increasing **bone-specific alkaline phosphatase (BSAP)** and **P1NP** within 1–3 months of initiation and maintaining elevated bone turnover markers during active anabolic therapy.
  2. **Fracture Healing & Recent Orthopedic Osteotomy:** Chronic remodeling at bilateral distal radius/ulna malunions, prior mandibular bone grafts (2022), and active bone healing following the **2023-12-06 left distal ulna osteotomy/resection** all elevate osteoblastic bone ALP.
  3. **Underlying Hepatobiliary Disease:** The patient has **alcoholic cirrhosis (`K70.31`)** (with mildly elevated AST 40.5 U/L, upper-normal total bilirubin 1.2 mg/dL on 2023-07-21) and **cholelithiasis (`K80.20`)**. Noticeably, her ALP was already mildly elevated (128–239 U/L) *prior* to starting abaloparatide, confirming a baseline hepatic/cholestatic component.
  4. **Exclusion of Osteomalacia / CKD-MBD:** Normal phosphorus (3.26–3.38 mg/dL), normal PTH (37.4 pg/mL), and robust 25-OH vitamin D (69.87 ng/mL) argue against vitamin D–deficiency osteomalacia or severe secondary hyperparathyroidism of CKD as the driver of ALP elevation.
- **Diagnostic Action:** Simultaneous measurement of **GGT** and **Bone-Specific Alkaline Phosphatase (BSAP)** alongside **P1NP** and a **CMP** will partition hepatobiliary cholestasis vs. expected anabolic osteoblastic activity. A rising BSAP/P1NP with stable GGT and normal bilirubin/transaminases is reassuring and reflects therapeutic bone formation; conversely, a disproportionate rise in GGT/bilirubin warrants hepatology evaluation.

### C. Renal & Electrolyte Monitoring Considerations
- With **CKD Stage 3a (Cr 1.20 mg/dL, eGFR 53 mL/min/1.73 m²)**, prior **hepatorenal syndrome**, and dual diuretic therapy (**furosemide 40 mg BID + spironolactone 50 mg BID**), renal function and electrolytes (Na, K, Mg, Phos) are tenuous.
- **Magnesium:** Chronic loop diuretic use and cirrhosis predispose to hypomagnesemia (historical Mg 1.5–1.6 mg/dL; currently on MgO 400 mg daily), which impairs PTH secretion/action and bone quality.
- **Renal Threshold for Future Bisphosphonates:** Bisphosphonates (especially IV zoledronic acid) are **contraindicated if CrCl/eGFR falls below 35 mL/min**. Tracking eGFR stability now is essential for planning her post-abaloparatide transition.

---

## 3. VITAMIN D, CALCIUM SUPPLEMENTATION & LONG-TERM OSTEOPOROSIS PLAN

### A. Vitamin D & Calcium Supplementation Evaluation and Adjustments
- **Current Status:** Most recent **25-OH Vitamin D was 69.87 ng/mL** (2023-08-02)—at the upper end of the sufficient range (optimal osteoporosis target: **30–50 ng/mL**)—while taking **cholecalciferol 1,000 IU daily** plus a **daily multivitamin** (which typically contributes an additional 400–1,000 IU vitamin D3 and 100–200 mg calcium) and **calcium citrate 250 mg daily**.
- **Clinical Risk:** While 25-OH vitamin D of ~70 ng/mL is below the classic toxicity threshold (>100 ng/mL), in a patient on **abaloparatide** with **prior hypercalcemia (10.93 mg/dL)** and **upper-normal serum calcium (9.82–10.07 mg/dL)**, high-normal 25-OH vitamin D maximizes intestinal calcium absorption and increases the risk of **overt hypercalcemia and hypercalciuria/nephrolithiasis**. Conversely, because she has cirrhosis and requires vitamin D sufficiency for mineralization of newly formed osteoid (and eventual antiresorptive transition), we should avoid letting 25-OH vitamin D fall below 30 ng/mL.
- **Specific Supplementation Recommendations:**
  1. **Eliminate Hidden/Duplicate Vitamin D & Calcium:** Check the patient's daily multivitamin label and **discontinue extra vitamin D–containing multivitamins** (or switch to a vitamin D/calcium-free formulation; continue standalone folic acid 1 mg and thiamine as indicated for cirrhosis).
  2. **Titrate Cholecalciferol Based on Repeat 25-OH Vitamin D & Pre-Dose Calcium (Target 25-OH D: 30–50 ng/mL):**
     - **If repeat pre-dose corrected/total serum calcium is >10.3 mg/dL (hypercalcemia) OR 24-hour urine calcium is >250 mg/24h:** **HOLD both cholecalciferol 1,000 IU daily and calcium citrate 250 mg daily immediately**; verify pre-dose draw timing (≥16–24 hours post-abaloparatide), ensure adequate hydration within hepatology fluid guidelines, and recheck serum calcium in 2–4 weeks. (If pre-dose hypercalcemia >10.5–11.0 mg/dL persists despite holding supplements, temporarily hold abaloparatide or reduce frequency/evaluate for underlying autonomous PTH).
     - **If serum calcium remains normal (8.6–10.2 mg/dL) and repeat 25-OH Vitamin D remains >50–60 ng/mL:** **Reduce cholecalciferol from 1,000 IU daily to 1,000 IU every other day (or 400–600 IU daily)** to gently bring 25-OH Vitamin D into the **30–50 ng/mL** target window.
     - **If repeat 25-OH Vitamin D is 30–50 ng/mL with normal serum and urinary calcium:** Maintain cholecalciferol 1,000 IU daily alone (without duplicate multivitamin D3).
  3. **Calcium Intake Strategy:** Target **1,000–1,200 mg/day total elemental calcium primarily from dietary sources** rather than high-dose supplements to minimize hypercalcemia/hypercalciuria risk on abaloparatide. If dietary calcium intake is <800–1,000 mg/day and serum/urine calcium are normal, **calcium citrate 250 mg daily** is the **preferred salt** (does not require gastric acid, better absorbed in history of PPI use, and citrate inhibits renal stone formation). Do **not** escalate supplemental calcium while serum calcium is ≥9.8 mg/dL.

### B. Guidance to Referring Provider on Bisphosphonate / Osteoporosis Medication Strategy
1. **DO NOT Start a Bisphosphonate Now; CONTINUE Abaloparatide (Tymlos) 80 mcg SC Daily:**
   - The patient is approximately **7–8 months** into her anabolic course (initiated ~July/August 2023) and has very high fracture risk (bilateral forearm fragility fractures with "soft bone" intraoperatively, prior neck fracture, cirrhosis).
   - **Adding a bisphosphonate concurrently with abaloparatide (or teriparatide) is NOT recommended**, as bisphosphonates blunt the anabolic osteoblastic response of PTH/PTHrP analogs without conferring superior fracture reduction.
   - **Prematurely switching** to a bisphosphonate at 7–8 months would forfeit substantial additional anabolic bone accrual. Provided pre-dose serum calcium remains ≤10.3 mg/dL and treatment is tolerated without orthostasis, she should **complete a full 18- to 24-month course of abaloparatide** (anticipated completion ~January–July 2025; cumulative lifetime PTH/PTHrP analog limit typically 24 months).
2. **Mandatory Sequential Transition Plan After Abaloparatide Completion ("Locking In" BMD Gains):**
   - Anabolic BMD gains are **rapidly lost within 6–12 months** after stopping abaloparatide unless followed immediately (within 2–4 weeks of final injection) by an **antiresorptive agent**.
   - **Oral Bisphosphonates (Alendronate, Risedronate, Ibandronate) are STRICTLY CONTRAINDICATED** in this patient due to **known esophageal varices with prior variceal hemorrhage and endoscopic banding (`I85.00`)** and GERD—oral bisphosphonates pose an unacceptable risk of severe erosive esophagitis and life-threatening variceal ulceration/bleeding.
   - **First-Line Sequential Transition Agent (if eGFR/CrCl remains ≥35 mL/min):** **Intravenous Zoledronic Acid (Reclast) 5 mg IV annually**, bypassing the esophagus entirely while durably consolidating anabolic bone gains.
     - *CKD & Cirrhosis Renal Safeguards for Zoledronic Acid:* Because she has CKD Stage 3a (eGFR 53 mL/min, Cockcroft-Gault CrCl ~46 mL/min at 53.9 kg and Cr 1.2 mg/dL), prior hepatorenal syndrome, and takes furosemide 40 mg BID, IV zoledronic acid will require:
       1. Confirming **CrCl/eGFR ≥35 mL/min** immediately pre-infusion;
       2. Confirming normal serum calcium and **25-OH Vitamin D ≥30 ng/mL** (to prevent severe post-infusion hypocalcemia);
       3. Coordinating with Hepatology/PCP to ensure euvolemia (consider holding morning furosemide dose on the day of infusion if volume-contracted) and **extending the IV infusion rate over 30–60 minutes** (rather than 15 minutes) to minimize renal tubular toxicity;
       4. Avoiding NSAIDs/nephrotoxins peri-infusion.
   - **Alternative Sequential Agent (if eGFR/CrCl declines to <35 mL/min or HRS recurs):** **Denosumab (Prolia) 60 mg SC every 6 months**. Denosumab is not renally cleared and bypasses the GI tract, making it the preferred option if renal function deteriorates below the 35 mL/min threshold. However, in CKD Stage 3–4 it carries a higher risk of **hypocalcemia** (requiring strict pre-dose calcium and vitamin D verification and calcium/calcitriol readiness) and requires strict adherence every 6 months to prevent rebound vertebral fractures.
   - **Pre-Transition Dental Clearance:** The patient has a complex dental surgical history (**bilateral mandibular/maxillary bone grafts, titanium implants, and prior dental implant failure in 2021–2023**). Prior to starting either IV zoledronic acid or denosumab, she should undergo a **routine dental examination** to confirm mucosal healing and complete any invasive dental/implant work to minimize **medication-related osteonecrosis of the jaw (MRONJ)** risk.

### C. Adjunctive Fall & Fracture Prevention
- **Physical Therapy & Balance Training:** Proceed with the PT referral (`Procedure/1410`) for gait/balance training given alcohol-related peripheral neuropathy and fall history, plus weight-bearing/resistance exercise as tolerated post-wrist recovery.
- **Fall-Risk Medication Stewardship:** Recommend PCP/specialty review to minimize sedating/orthostatic medications (tizanidine, hydroxyzine Q6H PRN, trazodone, PRN oxycodone) and advise slow positional changes after abaloparatide injection (administer while seated/lying down if transient orthostatic lightheadedness occurs, especially given baseline BPs 99–111/64–73 mmHg on diuretics).
- **Continued Alcohol Abstinence:** Reinforce complete alcohol abstinence to protect hepatic synthetic function, bone remodeling, and fall prevention.

---

## 4. ORDERS PLACED & FOLLOW-UP ARRANGED IN THE EHR

### A. Laboratory Orders Placed (`ServiceRequest`, Requester: `dr-pamela-stewart`)
*(Instruct patient to have blood drawn **pre-dose**, at least 16–24 hours after her prior abaloparatide injection):*
1. **Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`, `ServiceRequest/c6ddbf7d-ed25-409e-a83e-eb92c8b3d1ca`) — Assess pre-dose total calcium, albumin (for corrected calcium), serum creatinine/eGFR, electrolytes on furosemide/spironolactone, total ALP, AST, ALT, and bilirubin.
2. **25-Hydroxyvitamin D, Total** (`LOINC 1989-3`, `ServiceRequest/5763121c-ee0e-4ff5-8087-34005ddb6f61`) — Reassess high-normal baseline (69.87 ng/mL) to guide cholecalciferol dose reduction toward 30–50 ng/mL.
3. **Phosphorus, Serum/Plasma** (`LOINC 2777-1`, `ServiceRequest/a6fedc92-b5d6-4e7f-8ef3-07b6fcb67c38`) — Mineral homeostasis in CKD Stage 3a and abaloparatide therapy.
4. **Parathyroid Hormone, Intact (PTH)** (`LOINC 2731-8`, `ServiceRequest/89ba9149-a0d6-4431-9fed-f1a17addbd50`) — Re-evaluate endogenous PTH alongside calcium/vitamin D and CKD Stage 3a.
5. **Magnesium, Serum/Plasma** (`LOINC 19123-9`, `ServiceRequest/870ca852-88c5-4f22-9c89-16f76af4c9ab`) — Monitor magnesium adequacy on chronic furosemide and MgO 400 mg daily.
6. **Gamma-Glutamyl Transferase (GGT)** (`LOINC 2324-2`, `ServiceRequest/1eb867bd-f400-4af5-880e-524e6496eccd`) — Differentiate hepatobiliary vs. bone origin of elevated total ALP.
7. **Bone-Specific Alkaline Phosphatase (BSAP)** (`LOINC 17862-4`, `ServiceRequest/1534f863-2db3-4aa8-84b7-fedcf46a783b`) — Quantify osteoblastic bone ALP fraction on abaloparatide.
8. **Procollagen I Intact N-Terminal (P1NP)** (`LOINC 57780-9`, `ServiceRequest/13456cee-47d3-47ed-b713-d22213e588aa`) — Confirm ongoing anabolic bone formation response on abaloparatide.
9. **24-Hour Urine Calcium and Creatinine** (`LOINC 6874-2`, `ServiceRequest/8c6a011e-0ce3-4869-a808-dc3713fde49c`) — Screen for abaloparatide- and loop-diuretic-induced hypercalciuria (>250 mg/24h).

### B. Follow-Up Appointments Scheduled (`Appointment`)
1. **3-Month Endocrinology Follow-Up:** **2024-06-12 at 14:00 UTC** (`Appointment/46172b20-a2fb-48ac-b224-8e4daaacce0f`, Outpatient Endocrine Clinic with Dr. Pamela Stewart) — Review current/repeat metabolic panel, 24-hour urine calcium, BSAP/GGT/P1NP, vitamin D titration response, and formal numeric DXA comparison; **earlier lab review within 1–2 weeks** once today's ordered labs result (with ongoing CMP/calcium checks every 3–4 months while on abaloparatide).
2. **Pre-Completion Anabolic Transition Visit:** **2024-12-11 at 14:00 UTC** (`Appointment/32caf2fb-67ca-4b9d-ae17-36d6b851edf4`, Outpatient Endocrine Clinic with Dr. Pamela Stewart) — Pre-completion planning (~16–17 months into abaloparatide) to obtain dental clearance, order end-of-anabolic-course DXA, verify CrCl ≥35 mL/min and normal calcium/25-OH Vitamin D, and schedule seamless transition to **IV zoledronic acid** (or **denosumab** if CrCl <35 mL/min) immediately upon completion of 18–24 months of abaloparatide.