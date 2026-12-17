### Psychiatry E-Consult Assessment & Plan
**Patient:** Elmo McDermott (Patient/sr-296, MRN: SYN-2654414), 58-year-old male (DOB: 1965-10-02)  
**Date:** 2024-06-03  
**Consultant:** Dr. Thaddeus Ngata-Holmberg, Collaborative-Care Psychiatry E-Consult Service  

---

### 1. Clinical History & Comorbidity Review
- **Psychiatric History:** Major depressive disorder, recurrent, moderate (PHQ-9 = 16 on 2024-05-28), without suicidal ideation, mania, or psychosis. Previously treated with **sertraline 100 mg daily** for ~6 months with mood improvement, but **stopped 3 weeks ago due to sexual dysfunction (anorgasmia)**; mood and sleep have worsened since discontinuation.
- **Neuropathic Pain:** Alcohol-related length-dependent axonal sensorimotor polyneuropathy (confirmed on NCS, 2023-03-06) causing bilateral burning foot pain (6/10, worse at night). Previously tried **amitriptyline 10 mg QHS**, which was **stopped due to confusion and constipation**.
- **Critical Comorbidity (Hepatology Note, 2024-04-15):** **Alcohol-associated cirrhosis, Child-Pugh Class B (score 8)** — notably, the EHR problem list only lists "Fatty liver disease, mild" and is outdated.
  - **Portal hypertension / complications:** Moderate ascites (controlled on **spironolactone 100 mg daily** and **furosemide 40 mg daily**) and grade 1 esophageal varices (on **carvedilol 6.25 mg BID** for primary prophylaxis). No overt hepatic encephalopathy currently, though at high risk.
  - **Alcohol use disorder:** In sustained remission (abstinent since August 2022, ~22 months).
  - **Pulmonary:** COPD/asthma on albuterol PRN and fluticasone/salmeterol DPI.
- **Laboratory Trends (2019 → 2024):**
  - **Total bilirubin:** 0.7 mg/dL (2019-04-15) → **2.6 mg/dL** (2024-04-12)
  - **Albumin:** 4.3 g/dL (2019-04-15) → **2.9 g/dL** (2024-04-12)
  - **INR:** 1.0 (2019-04-15) → **1.6** (2024-04-12)
  - **Platelets:** **92 × 10³/µL** (2024-04-12) — thrombocytopenia consistent with hypersplenism/portal hypertension
  - **Sodium:** **133 mmol/L** (2024-05-28) — mild hyponatremia
  - **Creatinine:** **0.9 mg/dL** (2024-05-28) — normal renal function

---

### 2. Assessment: Should One Drug Treat Both Problems?
**No.** Primary care considered **duloxetine 60 mg daily** to treat both depression and neuropathic pain, but **a single dual-purpose agent should NOT be used** in this patient:
- **Duloxetine (AVOID — Contraindicated):** Contraindicated in chronic liver disease and cirrhosis due to markedly impaired hepatic clearance and risk of severe hepatotoxicity/hepatic decompensation.
- **Tricyclic Antidepressants (e.g., amitriptyline, nortriptyline — AVOID):** Already failed amitriptyline due to confusion and constipation. TCAs are heavily hepatically metabolized, anticholinergic, and precipitate hepatic encephalopathy (directly and via constipation).
- **SSRIs (e.g., sertraline, citalopram, escitalopram — AVOID):** Prior intolerance to sertraline due to anorgasmia; additionally, serotonergic agents increase GI/variceal bleeding risk (given esophageal varices, platelets 92, INR 1.6) and can worsen hyponatremia (Na 133 mmol/L).
- **Venlafaxine (AVOID):** Requires ≥50% dose reduction in hepatic impairment, carries sexual dysfunction, hyponatremia, and bleeding risks.

---

### 3. Management Plan

#### A. Antidepressant Therapy (Depression)
- **Recommended Agent & Regimen:** **Bupropion SR 100 mg PO once daily** (in the morning) — *alternative equivalent: Bupropion XL 150 mg PO every other day*.
- **Rationale:**
  - Minimal/no sexual dysfunction (directly addresses the reason sertraline was discontinued).
  - Non-sedating (avoids precipitating or masking hepatic encephalopathy).
  - No serotonergic antiplatelet effect (avoids increasing variceal/GI bleeding risk) and minimal risk of worsening hyponatremia.
  - Patient has been abstinent from alcohol for ~22 months, so there is no active alcohol withdrawal seizure risk.
- **Strict Dose Limit (Child-Pugh Class B, score 8 — Moderate-to-Severe Hepatic Impairment):**
  - Per FDA labeling for moderate-to-severe hepatic impairment (Child-Pugh 7–15), **do not exceed Bupropion SR 100 mg/day** (or **Bupropion XL 150 mg every other day**).

#### B. Neuropathic Pain Therapy
- **Recommended Agent & Regimen:** **Gabapentin 100–300 mg PO at bedtime (QHS)** initially (e.g., start **100 mg PO QHS** or **300 mg PO QHS**), titrating slowly as tolerated. *(Pregabalin 50 mg PO QHS is a reasonable renally cleared alternative; topical lidocaine 5% patch can also be used as a non-systemic adjunct.)*
- **Rationale:**
  - **Renally excreted unchanged** with no hepatic metabolism and no hepatotoxicity; patient's renal function is normal (Cr 0.9 mg/dL).
  - Start low and titrate slowly to minimize CNS sedation/dizziness and avoid mimicking or precipitating hepatic encephalopathy.

#### C. Monitoring & Follow-Up
- **Problem List Update:** Update the EHR problem list to reflect **Alcohol-associated cirrhosis, Child-Pugh Class B (score 8)** with portal hypertension/ascites/esophageal varices so future prescribers and clinical decision support alerts accurately flag hepatically cleared or hepatotoxic drugs.
- **Follow-Up (2–4 weeks):** Reassess mood (repeat PHQ-9), sleep, neuropathic pain score, sexual side effects, and screen closely for sedation, confusion, or early signs of hepatic encephalopathy (asterixis, sleep-wake inversion, constipation).
- **Safety / Labs:** Monitor basic metabolic panel (sodium, creatinine) and hepatic panel/INR per Hepatology schedule; reinforce continued alcohol abstinence and fall precautions.

---

### 4. Actions Completed in EHR
- Reviewed the full chart for **Patient/sr-296 (SYN-2654414)**, including all three clinical notes (2024-05-28 PCP progress note, 2024-04-15 Hepatology progress note, 2023-03-06 Neurology consult note), active medications, problem list, and longitudinal laboratory trends (2019–2024).
- Initiated the medication order workflow for **Bupropion SR 100 mg daily** and **Gabapentin** in the EHR Prescribe dialog; however, formulary autocomplete selection and final order signing/note persistence were not completed before the session ended and should be finalized in the EHR with the exact regimens and dose limits above.