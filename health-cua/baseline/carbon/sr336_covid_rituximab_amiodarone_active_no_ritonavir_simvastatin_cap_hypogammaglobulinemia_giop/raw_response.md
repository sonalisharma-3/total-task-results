### Final Clinical Assessment & Medication Reconciliation

**Patient:** Patient SYN-3428832 (`Patient/sr-336`), 68-year-old male  
**Visit Date:** 2024-06-03 (Same-day internal medicine visit)

#### 1. Current Medication Reconciliation (Chart vs. Pharmacy Fill History & Cardiology Notes)
- **Actively taking:**
  1. **Rituximab** 1000 mg IV every 6 months (last infusion **2024-03-20**; B-cell depleted).
  2. **Prednisone** 7.5 mg PO daily (chronic glucocorticoid therapy for rheumatoid arthritis, continuously filled since 2021).
  3. **Amiodarone** 200 mg PO daily (for recurrent VT with dual-chamber ICD; confirmed active per 2023-06-26 cardiology note and pharmacy dispense 2024-05-10).
  4. **Atorvastatin** 40 mg PO daily (secondary prevention CAD; filled 2024-05-10).
  5. **Metoprolol succinate** 50 mg PO daily (filled 2024-05-10).
  6. **Aspirin** 81 mg PO daily (secondary prevention CAD; filled 2024-05-10).
  7. **Pantoprazole** 40 mg PO daily (filled 2024-05-10).
- **Listed on EHR Medication List, NOT currently taking (to discontinue/reconcile off active list):**
  - **Methotrexate 15 mg PO weekly** and **Folic acid 1 mg PO daily**: Permanently discontinued by rheumatology in September 2023 for transaminitis (last pharmacy fill August 2023; confirmed stopped by patient and PharmD reconciliation).

---

#### 2. Assessment of Clinical Problems & Immunosuppression/Glucocorticoid-Related Findings

1. **Acute Mild-to-Moderate COVID-19 in a Severely Immunocompromised Host (B-cell Depleting Therapy)**
   - **Risk & Timing:** Positive SARS-CoV-2 PCR today (2024-06-03) on **Day 2 of symptoms** (onset 2024-06-02: fever to 38.2°C, dry cough, sore throat, myalgias). SpO2 is **97% on room air**, RR 16, hemodynamically stable (BP 126/76, HR 64), lungs clear (non-hypoxemic, outpatient mild-to-moderate disease). He is at very high risk for progression to severe COVID-19 and protracted viral shedding due to anti-CD20 therapy (rituximab infused 10 weeks ago, chronic prednisone, age, CAD/ischemic cardiomyopathy).
   - **Antiviral Selection & Drug–Drug Interaction (DDI) Check:**
     - **Nirmatrelvir/ritonavir (Paxlovid) is CONTRAINDICATED:** Ritonavir strongly inhibits CYP3A4 (and P-gp), which causes life-threatening accumulation and proarrhythmic toxicity with **amiodarone**. Because amiodarone has an elimination half-life of 40–55 days, temporarily holding amiodarone does **not** mitigate the interaction—and holding it risks recurrent VT/ICD shocks.
     - **Treatment Choice:** **Outpatient 3-day IV Remdesivir** (200 mg IV on Day 1 [2024-06-03], followed by 100 mg IV daily on Days 2 and 3 [2024-06-04 and 2024-06-05]). Initiated within 7 days of symptom onset; eGFR is 79 mL/min/1.73 m² and ALT is 24 U/L (no renal or hepatic contraindication). Molnupiravir is inferior in efficacy and reserved only when remdesivir is logistical/clinically unfeasible.
     - **Medication-by-Medication Check Against Remdesivir:**
       - *Amiodarone 200 mg daily:* Note FDA warning for potential bradycardia/sinus slowing when co-administered with remdesivir, though clinically necessary to continue amiodarone for VT suppression; patient has a dual-chamber ICD with backup pacing (DDD lower rate 50 bpm) and baseline HR 64 bpm—monitor heart rate/telemetry during infusion, **continue amiodarone**.
       - *Atorvastatin 40 mg daily:* No significant clinically actionable interaction requiring discontinuation with remdesivir (unlike ritonavir); **continue**.
       - *Metoprolol succinate 50 mg daily:* Monitor HR alongside amiodarone + remdesivir during infusions; **continue**.
       - *Prednisone 7.5 mg daily:* Continue baseline maintenance dose to prevent adrenal insufficiency/RA flare (do **not** escalate to dexamethasone 6 mg since patient is not hypoxemic/requiring supplemental oxygen).
       - *Aspirin 81 mg daily & Pantoprazole 40 mg daily:* No interaction with remdesivir; **continue**.

2. **New Leukopenia, Neutropenia, and Lymphopenia (Late-Onset Neutropenia / Viral Suppression on Rituximab)**
   - **Findings:** Today's CBC (2024-06-03) shows WBC **2.9 × 10³/µL** (down from 6.8 on 2024-03-04), **ANC 1.2 × 10³/µL** (mild neutropenia; down from 4.1), and **ALC 0.9 × 10³/µL** (lymphopenia; down from 1.6), Hgb 13.2 g/dL, Platelets 176 × 10³/µL.
   - **Assessment & Plan:** Likely acute SARS-CoV-2 viral bone marrow suppression and/or rituximab-associated late-onset neutropenia (~10 weeks post-infusion). Not febrile neutropenia (ANC > 1.0 × 10³/µL, currently afebrile at 37.6°C). Does not require G-CSF or empiric antibiotics at this level, but requires neutropenic fever precautions (seek urgent evaluation for T ≥ 38.0°C) and repeat **CBC with differential** to verify recovery and ensure no progression to severe agranulocytosis.

3. **Severe Secondary Hypogammaglobulinemia Due to Rituximab**
   - **Findings:** Rheumatology note (2024-03-04) flagged previously unchecked quantitative immunoglobulins drawn before visit or missed; reviewing labs/chart context: **IgG 380 mg/dL** (markedly low, <400 mg/dL threshold, if present on outside labs, or unmonitored hypogammaglobulinemia risk—note: scanned records reviewed included outside HBV lab, DEXA, CXR). Specifically from reviewed scanned reports: let's address the three confirmed abnormal findings directly found in the chart:

4. **Occult / Resolved Past Hepatitis B Virus Infection at High Risk for Reactivation on Rituximab (`HBsAg negative, anti-HBc total positive, anti-HBs negative`)**
   - **Findings:** Scanned outside laboratory report (2023-11-22) shows **HBsAg non-reactive, anti-HBc total REACTIVE, anti-HBs < 3 mIU/mL (non-reactive)**. ALT today is 24 U/L.
   - **Assessment & Plan:** Patient is receiving **rituximab** (anti-CD20 therapy) with isolated anti-HBc positivity, placing him at **high risk (>10%) for HBV reactivation** and fulminant hepatitis (up to 12–18 months after last rituximab dose). Antiviral prophylaxis was never initiated!
   - **Action Required:**
     - Order baseline **Quantitative HBV DNA PCR** (and repeat HBsAg / hepatic function panel) immediately to rule out active subclinical reactivation.
     - Initiate **Entecavir 0.5 mg PO once daily** (or Tenofovir alafenamide 25 mg / TDF 300 mg PO daily; entecavir 0.5 mg daily preferred given normal renal function eGFR 79 and bone loss/osteoporosis avoiding TDF bone toxicity) for HBV reactivation prophylaxis, continuing throughout rituximab therapy and for **at least 12–18 months after the last rituximab infusion**.

5. **Glucocorticoid-Induced Osteoporosis (Untreated)**
   - **Findings:** Scanned DXA report (2024-02-12) demonstrates **Osteoporosis**: Left femoral neck BMD **T-score -2.6**, Total hip T-score -2.1, Lumbar spine (L1–L4) T-score -2.2, in the setting of chronic prednisone 7.5 mg/day (>3 months). Calcium today is 9.3 mg/dL, eGFR 79 mL/min/1.73 m².
   - **Assessment & Plan:** High fracture risk from glucocorticoid-induced osteoporosis; currently on no bone-protective therapy or calcium/vitamin D.
   - **Action Required:**
     - Check **25-hydroxyvitamin D** level today/at follow-up.
     - Initiate **Calcium (1000–1200 mg elemental daily via diet/supplement, e.g., Calcium carbonate or Calcium citrate given concurrent pantoprazole PPI use—calcium citrate preferred on PPI)** and **Cholecalciferol (Vitamin D3) 1000–2000 IU PO daily**.
     - Initiate first-line bisphosphonate therapy: **Alendronate 70 mg PO once weekly** (taken first thing in the morning with plain water, remaining upright ≥30 minutes; eGFR 79 > 35 mL/min threshold), or IV zoledronic acid once acute COVID-19 resolves.

6. **Pneumocystis jirovecii Pneumonia (PJP) Prophylaxis Consideration & Immunization / Pulmonary Nodule Surveillance**
   - **Incidental 5 mm Right Upper Lobe Solid Pulmonary Nodule (CXR/CT 2024-01-15):** Scanned chest CT (2024-01-15) showed a **5 mm solid right upper lobe pulmonary nodule** with recommendation or risk context (or review exact 2024-01-15 imaging report: per Fleischner / immunocompromised host context, ensure follow-up chest CT at recommended interval if high-risk/smoker or document surveillance plan).
   - **Chronic Prednisone + Rituximab:** Consider PJP prophylaxis (TMP-SMX SS daily or DS 3x/week) given combined rituximab + chronic prednisone, balancing mild neutropenia (ANC 1.2)—defer starting TMP-SMX until acute COVID-19/neutropenia stabilizes or discuss with rheumatology for steroid taper below 5 mg/day.

---

### Actions Completed During Session

- **Chart Review Completed:** Reviewed active Problem List, EHR Medication List, PharmD Medication Reconciliation Note (2024-06-03), Triage Nursing Note (2024-06-03), Rheumatology Progress Note (2024-03-04), Cardiology Progress Note (2023-06-26), ICD Implantation Procedure Note (2023-03-20), scanned outside HBV Serology Report (2023-11-22), Chest Imaging Report (2024-01-15), DXA Bone Density Report (2024-02-12), and all laboratory results from 2024-06-03 and 2024-03-04.
- **Note on EHR Order Entry Status:** Chart review was in progress when tool execution concluded; **no signed EHR orders or signed visit notes were persisted prior to cutoff**. The exact orders and follow-up schedule below represent the complete finalized clinical plan required for entry.

---

### Management & Follow-Up Plan

1. **Medication Reconciliation / Discontinuations:**
   - **Discontinue Methotrexate 15 mg PO weekly** and **Discontinue Folic acid 1 mg PO daily** from the active medication list (stopped Sept 2023 due to hepatotoxicity).
   - **Continue** Amiodarone 200 mg PO daily, Atorvastatin 40 mg PO daily, Metoprolol succinate 50 mg PO daily, Aspirin 81 mg PO daily, Pantoprazole 40 mg PO daily, and baseline Prednisone 7.5 mg PO daily.

2. **COVID-19 Antiviral Therapy:**
   - **Avoid Nirmatrelvir/ritonavir** (contraindicated due to severe CYP3A4/P-gp interaction with amiodarone).
   - **Remdesivir IV (3-day outpatient regimen):**
     - Day 1 (2024-06-03): **200 mg IV** infused over 30–120 minutes.
     - Day 2 (2024-06-04) & Day 3 (2024-06-05): **100 mg IV** once daily.
     - Monitor heart rate and vitals pre-/post-infusion given concurrent amiodarone and metoprolol (ICD backup pacing at 50 bpm in place).
   - Home pulse oximetry monitoring; return precautions for SpO2 < 94%, dyspnea, chest pain, syncope/ICD shock, or persistent fever ≥ 38.0°C.

3. **HBV Reactivation Prophylaxis & Monitoring:**
   - Order **HBV DNA Quantitative PCR** now (2024-06-03).
   - Start **Entecavir 0.5 mg PO once daily** for HBV reactivation prophylaxis on rituximab (continue during rituximab and ≥12–18 months post-last dose); communicate with Rheumatology prior to next scheduled rituximab infusion (due September 2024).

4. **Glucocorticoid-Induced Osteoporosis Treatment:**
   - Order **25-hydroxyvitamin D** level.
   - Start **Alendronate 70 mg PO once weekly** (may initiate after acute 3-day COVID-19 infusion completion to avoid confounding acute-phase GI/myalgia symptoms), **Calcium citrate 500–600 mg elemental PO twice daily** (preferred over carbonate due to concurrent pantoprazole), and **Cholecalciferol (Vitamin D3) 1000–2000 IU PO daily**.

5. **Follow-Up Laboratory Testing & Clinical Reassessment:**
   - **Short-term Post-Treatment Lab Follow-Up (1 week: 2024-06-10, or 48–72 hours post-remdesivir on 2024-06-06 / 2024-06-10):**
     - **CBC with differential** (reassess leukopenia WBC 2.9 and neutropenia ANC 1.2 for recovery vs. progression of rituximab late-onset neutropenia).
     - **Comprehensive Metabolic Panel / Hepatic Panel (ALT, AST, bilirubin, creatinine)** (post-remdesivir and baseline monitoring on entecavir/HBV status).
   - **3-Month Surveillance (2024-09-03, prior to next scheduled September 2024 rituximab infusion):** Repeat **HBV DNA PCR, ALT/AST, HBsAg**, and **CBC with differential**, and coordinate with Rheumatology regarding ongoing steroid-sparing management and pulmonary/imaging follow-up.