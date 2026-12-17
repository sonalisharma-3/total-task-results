# Hematology E-Consultation Note: MGUS Assessment and Cryoglobulinemia Workup

- **Date/Time:** 2024-01-31 00:25 UTC
- **Consulting Hematologist:** Elena Campbell, MD (`Practitioner/dr-elena-campbell`)
- **Patient:** MRN5951406973 (70-year-old female; DOB: 1953-11-11)
- **EHR Documentation:** Signed & finalized Consult Note (`DocumentReference/5f1088b1-01be-4ff5-aae2-962258350d19`, status: `final`) on branch `pb-v2-an-neon-b3c90145`
- **Reason for E-Consult:** Long-standing IgG lambda MGUS with new-onset dynamic balance disturbance, markedly elevated ESR and rheumatoid factor (>100), high-titer speckled ANA (1:640), and non-blanching lower-extremity red macules; referring oncologist asks whether additional hematologic workup (e.g., bone marrow biopsy, PET/CT) is warranted.

---

## Executive Summary

1. **MGUS Status & Risk Stratification:** The patient has **long-standing, biologically stable, Low-Intermediate Risk IgG lambda MGUS** (1 Mayo Clinic risk factor: M-spike ≥1.5 g/dL; IgG isotype; normal sFLC ratio), with a remarkably stable M-protein (**1.8–2.0 g/dL**) over ~19 years (2005–2024), **no immunoparesis**, **negative urine immunofixation**, and **no CRAB criteria**. **Bone marrow biopsy and PET/CT are NOT indicated at this time.**
2. **MGUS Contribution to Balance Symptoms:** Direct MGUS-associated peripheral neuropathy is **unlikely** to be causing her balance disturbance, given (a) **IgG isotype** (paraproteinemic sensory-ataxic neuropathy is classically IgM/anti-MAG), (b) a **completely normal EMG/NCS** (11/16/2023) ruling out large-fiber demyelinating/axonal neuropathy and POEMS syndrome, and (c) lack of organ features or light-chain abnormalities suggesting AL amyloidosis.
3. **Critical Autoimmune & Cryoglobulinemia Finding:** Rheumatology last evaluated the patient on **12/11/2023—prior to the January 2024 serologies**. The new triad of **RF >100 with negative anti-CCP**, **high-titer speckled ANA (1:640)**, **chronic bilateral dry eyes**, and **multiyear non-blanching red macules on the shins** strongly warrants evaluation for **primary Sjögren's syndrome** and **false-negative cryoglobulinemia** (Type II/III mixed or Type I IgG), as well as **benign hypergammaglobulinemic purpura of Waldenström** or small-vessel vasculitis. Her **marked ESR/CRP discordance (ESR 123.83 mm/hr vs. CRP <0.3)**—which was identically elevated in 2007 (123.04 mm/hr)—is predominantly a **paraprotein/rouleaux artifact** from her monoclonal IgG rather than acute systemic inflammation.
4. **Orders Placed:** Complement C3/C4, repeat cryoglobulins with strict 37°C warm-handling protocol, ENA panel (anti-SSA/Ro, anti-SSB/La, anti-Sm, anti-RNP, anti-dsDNA), updated quantitative immunoglobulins (IgG/IgA/IgM), CBC with differential, CMP, urinalysis with microscopy and urine protein-to-creatinine ratio, repeat HCV antibody (reflex RNA), and urgent Rheumatology re-evaluation.

---

## 1. Review of MGUS History, Laboratory Trends & CRAB Evaluation

### A. Serum Protein Electrophoresis (SPIE/SPEP) & M-Spike Trend
Initially identified in **2005** (prior hematology evaluation 2005–2006), the patient's monoclonal **IgG lambda** band has remained remarkably stable for nearly two decades:

| Date | M-Spike (g/dL) | Immunofixation / Interpretation | Source |
|---|---|---|---|
| 2012-01-11 | 2.0 | Monoclonal IgG, unchanged (per oncology note) | `DocumentReference/88911` |
| 2020-12-22 | 1.8 | Monoclonal **IgG lambda** (quantitated by densitometry) | `Observation/88128`, `88125` |
| 2021-12-21 | 1.9 | Monoclonal IgG; no significant change | `Observation/88001`, `88000` |
| 2022-10-31 | 1.9 | Monoclonal IgG; no significant change | `Observation/87938`, `87936` |
| 2023-07-27 | 1.9 | Monoclonal IgG; no significant change | `Observation/87869`, `87870` |
| 2023-11-06 | 1.8 | Monoclonal IgG; no significant change | `Observation/87803`, `87805` |
| **2024-01-17** | **1.8** | **Monoclonal IgG; no significant change compared to prior** | `Observation/87770`, `87768` |

- **2024-01-17 SPEP Protein Fractions:** Total Protein **8.97 g/dL**, Albumin **4.76 g/dL**, Alpha-1 **0.20 g/dL**, Alpha-2 **0.69 g/dL**, Beta-1 **0.41 g/dL**, Beta-2 **0.21 g/dL**, Gamma **2.35 g/dL**.
- **Urine Protein Electrophoresis / Immunofixation (2024-01-11):** **Negative** — no significant protein in concentrated urine and no monoclonal immunoglobulin (Bence Jones protein) detected (`Observation/87787`).

### B. Serum Free Light Chains (sFLC) & Ratio

| Date | Free Kappa (mg/dL) | Free Lambda (mg/dL) | Kappa/Lambda Ratio | Interpretation |
|---|---|---|---|---|
| 2006-02-07 | 0.70 | 1.62 | ~0.43 | Normal ratio |
| 2021-12-19 | 0.86 | 3.66 | 0.31 | Normal ratio (0.26–1.65); mild lambda elevation |
| **2024-01-09** | **1.05** | **3.15** | **0.39** | **Normal ratio (0.26–1.65); free lambda slightly decreased from 2021** |

- Involved/uninvolved sFLC ratio (lambda/kappa) = **3.0** (far below the myeloma-defining threshold of ≥100). No evidence of light-chain escape.

### C. Quantitative Immunoglobulins (Immunoparesis Assessment)
Most recent measurement on file is **2021-12-16** (>2 years ago):
- **IgG:** **2,443.98 mg/dL** (elevated, reflecting the monoclonal IgG spike; `Observation/88006`)
- **IgA:** **84.88 mg/dL** (normal — **no suppression**; `Observation/88005`)
- **IgM:** **127.23 mg/dL** (normal — **no suppression**; `Observation/88007`)
- **Assessment:** **No immunoparesis** as of 12/2021. Because >2 years have elapsed, repeat quantitative IgG, IgA, and IgM have been ordered today to confirm ongoing absence of uninvolved immunoglobulin suppression and evaluate polyclonal immunoglobulin burden.

### D. CRAB Criteria Evaluation (All NEGATIVE)
- **C — Hypercalcemia: ABSENT.** Most recent serum Calcium (2023-10-31) = **10.07 mg/dL** with Albumin **5.0 g/dL** → **albumin-corrected calcium = 9.27 mg/dL** (`Observation/87851`, `87841`). Prior intermittently borderline unadjusted values (10.51 mg/dL in 07/2023; 10.53 mg/dL in 10/2022) occurred in the context of high-normal albumin and daily **hydrochlorothiazide 25 mg** (thiazide-associated mild calcium elevation), never approaching CRAB thresholds (>11.0–11.5 mg/dL or >1 mg/dL above ULN).
- **R — Renal Insufficiency: ABSENT.** Most recent Creatinine (2023-10-31) = **0.57 mg/dL**, eGFR = **97 mL/min/1.73 m²** (CKD-EPI 2021; `Observation/87843`, `87833`). Consistently normal over years (Cr 0.56–0.68 mg/dL, 2021–2023).
- **A — Anemia: ABSENT.** Most recent Hemoglobin (2023-10-31) = **12.18 g/dL**, Hct 38.8%, MCV 97.09 fL, WBC 5.89 K/µL, Platelets 180.08 K/µL (`Observation/87820`, `87816`, `87813`). While still within normal female limits (≥12.0 g/dL and well above the CRAB threshold of <10 g/dL or ≥2 g/dL drop below LLN), hemoglobin dipped modestly from 13.48–13.61 g/dL (2022–07/2023) to 12.18 g/dL (10/2023); repeat CBC is ordered today to verify stability.
- **B — Bone Lesions: ABSENT.** Recent cross-sectional neuroimaging—**Brain MRI (08/01/2023)**, **Thoracic/Lumbar Spine MRI (08/01/2023)**, and **Cervical Spine MRI (09/18/2023)**—demonstrated **no lytic bone lesions, no focal marrow-replacing lesions, no pathologic fractures, and no metastatic disease** (only multilevel degenerative spondylosis and benign vertebral body hemangiomas/focal fat). Baseline DEXA (2019/02/2020) showed normal bone mineral density.

### E. MGUS Risk Stratification (Mayo Clinic Model)
| Risk Factor | Patient Value | Points |
|---|---|---|
| Serum M-protein ≥ 1.5 g/dL | **1.8 g/dL** (Yes) | **1** |
| Non-IgG isotype (IgA or IgM) | **IgG lambda** (No) | **0** |
| Abnormal sFLC ratio (<0.26 or >1.65) | **0.39** (No) | **0** |
| **Total Score** | **Low-Intermediate Risk MGUS** | **1 / 3** |

- **Modeled Progression Risk:** ~21% at 20 years (~1% per year). However, **19 years of documented stability** without M-protein rise, light-chain escape, immunoparesis, or CRAB features strongly supports an indolent clinical course.

---

## 2. Assessment of Whether MGUS Contributes to Balance Symptoms

### Clinical Presentation & Diagnostic Workup to Date
- **Symptoms:** Subacute onset of **dynamic gait imbalance** ("wobbles" / rocking boat-like sensation **only when taking a step**, completely absent when sitting, lying down, or standing still), beginning 1–2 weeks after a 10-day viral URI in April–June 2023. Uses a single-point cane; no falls. Associated mild cognitive fog/fatigue, subjective "sponginess/jello" sensation in the feet and altered thigh sensation, diminished vibratory sensation on PT exam, and absent bilateral Achilles and right patellar reflexes with reduced left foot thermal sensation on neuromuscular exam (11/16/2023).
- **Electrodiagnostic Testing (EMG/NCS, 2023-11-16, `DocumentReference/88929`):** **Completely normal.** Normal bilateral radial, median, ulnar, and right sural sensory nerve conduction studies; normal motor conduction and F-waves; normal L2–S2 needle EMG. **No electrophysiologic evidence of polyneuropathy, plexopathy, or radiculopathy.**
- **Neuroimaging (08–09/2023):** Brain MRI negative for acute intracranial pathology/mass/metastasis (mild chronic small-vessel white matter changes; small right mastoid effusion). Cervical/thoracic/lumbar spine MRIs show multilevel degenerative spondylosis (L3–L4 and L5–S1 left subarticular recess effacement contacting descending left L4/S1 roots; C5–C7 moderate right foraminal narrowing) without high-grade canal stenosis or myelopathy.
- **Vestibular & Audiologic Testing (11/2023):** VNG and caloric testing normal (14% left asymmetry, within normal limits); vHIT normal gain with overt corrective saccades; bilateral sloping sensorineural hearing loss (likely hereditary/age-related). Otoneurology (01/04/2024) attributed imbalance primarily to **multifactorial central balance hypervigilance / altered proprioceptive input** in the context of chronic spinal pain, migraine history, and post-viral trigger.
- **Metabolic/Nutritional/Toxic Neuropathy Panel (01/2024):** HbA1c 5.3%, MMA 0.2 µmol/L (B12 908 in 07/2023), Vitamin B6 (PLP) 34 mcg/L, TSH 2.4 uIU/mL, FT4 1.51 ng/dL, Copper 142.97 mcg/dL, Zinc 75.04 µg/dL, Heavy metals (Pb, Hg, Cd, As) negative — all unremarkable (25-OH Vitamin D borderline at 29.16 ng/mL).

### Hematologic Interpretation
- **IgG MGUS Neuropathy — UNLIKELY:** Paraprotein-associated neuropathy is **classically linked to IgM MGUS** (often anti-MAG positive, causing a distal acquired demyelinating symmetric [DADS] sensory-ataxic neuropathy with prolonged distal motor latencies on NCS). By contrast, **IgG MGUS** (this patient's isotype) is much less frequently causally linked to peripheral neuropathy and is usually coincidental.
- **POEMS Syndrome — EXCLUDED:** Although lambda-restricted, POEMS requires a mandatory **demyelinating polyneuropathy** (excluded by normal EMG/NCS) and lacks osteosclerotic bone lesions, organomegaly, extravascular volume overload, or thrombocytosis.
- **AL Amyloidosis — VERY UNLIKELY:** Although lambda-predominant and capable of causing small-fiber neuropathy with a normal EMG/NCS, she has a **negative UIFE**, **normal renal function (eGFR 97)**, **normal sFLC ratio (0.39)** with stable/slightly improved free lambda (3.15 mg/dL), and no cardiac/hepatic/renal stigmata of amyloidosis.
- **Important Caveat (Small-Fiber Neuropathy):** A normal EMG/NCS evaluates large myelinated fibers and **does not exclude small-fiber sensory neuropathy** (consistent with her subjective foot "sponginess/jello" and decreased thermal sensation). Small-fiber neuropathy is a well-recognized complication of **Sjögren's syndrome** and **cryoglobulinemic vasculitis**, making evaluation of her autoimmune serologies paramount.

---

## 3. Evaluation of Autoimmune Workup & Cryoglobulinemia Findings

> **Critical Timeline Observation:** Rheumatology last evaluated the patient on **2023-12-11** (concluding localized myofascial pain without systemic autoimmune disease)—**BEFORE** the abnormal January 2024 serologies were obtained!

### Key Serologic & Clinical Findings (January 2024)
| Test | Date | Result | Clinical Significance |
|---|---|---|---|
| **ESR, Automated** | 2024-01-18 | **123.83 mm/hr** *(2007-03-01: 123.04 mm/hr)* | **Markedly elevated — paraprotein/rouleaux effect** |
| **C-Reactive Protein (CRP)** | 2024-01-18 | **<0.3** (Normal) | **ESR/CRP discordance confirms rouleaux artifact from monoclonal IgG** |
| **Rheumatoid Factor (RF)** | 2024-01-09 | **Positive, >100 IU/mL** | **Markedly elevated** |
| **Anti-CCP Antibody** | 2024-01-18 | **Negative** | Argues against rheumatoid arthritis (consistent with absence of synovitis) |
| **ANA (HEp-2 IFA)** | 2024-01-14 | **Positive, 1:640, Speckled** | **High-titer speckled ANA** |
| **Cryoglobulins (Serum)** | 2024-01-21 | 24h: **0%**, 72h: **0%** | **Nominally negative — HIGH false-negative risk if not strictly kept at 37°C** |
| **Cryofibrinogen (Plasma)** | 2024-01-21 | 24h: **<1**, 72h: **<1** | Negative |
| **HBsAg / Anti-HCV** | 11/2023 / 12/2018 | Negative / Negative (2018) | HCV screen >5 years old — should be updated |

### Clinical Synthesis & Differential Diagnosis
1. **ESR/CRP Discordance Explained by Monoclonal IgG:** An ESR >120 mm/hr with an undetectable CRP (<0.3), reproduced identically 17 years earlier (123.04 mm/hr in 2007), is a classic manifestation of **monoclonal gammopathy-induced erythrocyte rouleaux** (IgG 1.8 g/dL, Total Protein 8.97 g/dL). CRP should be used instead of ESR to monitor true systemic inflammation in this patient.
2. **Primary Sjögren's Syndrome (Leading Autoimmune Consideration):** The combination of **high-titer speckled ANA (1:640) + markedly elevated RF (>100) + negative anti-CCP + chronic bilateral dry eyes (since ≥2016) + hypergammaglobulinemia/MGUS + multiyear non-blanching red macules on the shins + distal sensory symptoms** is a classic clinical-serologic signature of Sjögren's syndrome. Sjögren's syndrome is uniquely associated with:
   - **Benign hypergammaglobulinemic purpura of Waldenström** (recurrent dependent lower-extremity petechiae/non-blanching macules, high RF, high ESR, anti-SSA/SSB+)
   - **Type II/III mixed cryoglobulinemia** (monoclonal or polyclonal RF binding polyclonal IgG)
   - **Small-fiber sensory neuropathy** (normal EMG/NCS)
   - Increased long-term risk of B-cell lymphoproliferative disorders (especially if hypocomplementemia/low C4 is present)
3. **Cryoglobulinemia (False-Negative Assay Must Be Excluded):**
   - Although the 01/21/2024 cryoglobulin screen was 0%, cryoglobulin assays carry a **30–50% false-negative rate** when pre-analytical temperature control fails (any cooling below **37°C** during collection, transport, clotting, or centrifugation causes cryoglobulins to precipitate into the fibrin clot before serum separation).
   - **Type II/III mixed cryoglobulinemia** classically causes **RF >100 with negative anti-CCP**, **non-blanching lower-extremity purpura/vasculitis**, **small-fiber/sensory neuropathy**, and **markedly depressed Complement C4**.
   - **Type I monoclonal cryoglobulinemia** is classically IgM, but **monoclonal IgG (particularly IgG1/IgG3)** can also cryoprecipitate.
   - Checking **Complement C3 and C4** is essential because **low C4** is a highly sensitive surrogate marker for mixed cryoglobulinemia even when the cryocrit is falsely negative.

---

## 4. Comprehensive Assessment & Management Plan

### A. Diagnostic Orders Placed Today (2024-01-31)
All orders have been entered as active `ServiceRequest`s on branch `pb-v2-an-neon-b3c90145`:

| Order | Code / Protocol | Clinical Rationale | FHIR Reference |
|---|---|---|---|
| **Complement C4, Serum** | LOINC `4498-2` | High-sensitivity surrogate marker for mixed cryoglobulinemia (disproportionately low C4) and Sjögren's lymphoma risk stratification | `ServiceRequest/4481194f-bc5c-406a-87cd-afcc4c10dd92` |
| **Complement C3, Serum** | LOINC `4485-9` | Evaluate classical pathway complement consumption alongside C4 | `ServiceRequest/5839dd57-7b47-4a02-900e-ecef13fa3cea` |
| **Repeat Cryoglobulin, Serum (Strict 37°C Warm Protocol)** | LOINC `5117-7` | **Pre-warmed 37°C red-top tube (no gel/anticoagulant); transport, clot, and centrifuge strictly at 37°C**; incubate at 4°C up to 7 days; reflex to cryocrit & immunofixation typing if positive | `ServiceRequest/6d17cfab-42eb-4e4f-a9ef-771c2b26d9ef` |
| **ENA Antibody Panel (Anti-SSA/Ro, Anti-SSB/La, Anti-Sm, Anti-RNP) + Anti-dsDNA** | LOINC `33935-8` | Evaluate for Sjögren's syndrome & systemic connective tissue disease given ANA 1:640 speckled, RF >100, negative anti-CCP, and dry eyes | `ServiceRequest/8daa7bcf-bab6-4d18-8f87-4378cff84746` |
| **Quantitative Immunoglobulins (IgG, IgA, IgM)** | LOINC `24351-9` | Last checked 12/16/2021 (>2 years ago); confirm ongoing absence of immunoparesis and evaluate polyclonal vs. monoclonal immunoglobulin burden | `ServiceRequest/10a81753-e3fc-4537-a805-1717310655a3` |
| **Complete Blood Count (CBC) with Differential** | LOINC `58410-2` | Update CRAB baseline (last 10/31/2023); verify hemoglobin stability after modest decline from 13.61 to 12.18 g/dL | `ServiceRequest/ce6a709b-39d6-4416-b401-0d2429005353` |
| **Comprehensive Metabolic Panel (CMP)** | LOINC `24323-8` | Update CRAB baseline (calcium, albumin, creatinine/eGFR, total protein) and hepatic/renal function | `ServiceRequest/7826b15a-9260-403e-98b9-45cd35568ae1` |
| **Urinalysis with Microscopy & Urine Protein/Creatinine Ratio** | LOINC `24356-8` | Last UA 2012; screen for subclinical cryoglobulinemic or immune-complex glomerulonephritis (hematuria, RBC casts, proteinuria) | `ServiceRequest/171e5794-067b-476a-be1e-0ef8d9553c4f` |
| **Hepatitis C Virus (HCV) Antibody (Reflex HCV RNA)** | LOINC `16128-1` | Last HCV Ab negative 12/2018 (>5 years ago); standard of care in cryoglobulinemia / high-RF workup | `ServiceRequest/eb0afcc2-0e85-4d3b-957d-4bf681e87283` |
| **Expedited Rheumatology Consultation / Follow-Up** | SNOMED `306187002` (Urgent) | Re-evaluate with new Jan 2024 serologies (ANA 1:640 speckled, RF >100, ESR 124) and non-blanching lower-extremity macules | `ServiceRequest/0482d4c3-e266-442c-b23b-2177d58c4a75` |

### B. Studies Deferred / Not Indicated at This Time
- **Bone Marrow Biopsy:** **Not indicated** given ~19-year stability of Low-Intermediate risk IgG lambda MGUS, normal sFLC ratio, negative UIFE, and absence of CRAB features.
- **PET/CT or Skeletal Survey:** **Not indicated** given absence of CRAB criteria, absence of focal bone pain concerning for lytic lesions, and recent brain/cervical/thoracic/lumbar spine MRIs negative for lytic or marrow-replacing lesions.
- **Anti-MAG Antibodies:** **Not indicated** (IgG isotype; normal EMG/NCS without demyelinating neuropathy).
- **Dermatology Biopsy Contingency:** If non-blanching lower-extremity macules recur or persist, coordinate with Dermatology for a **punch biopsy of a fresh lesion (<24–48 hours old) for H&E and direct immunofluorescence (DIF)** to definitively distinguish leukocytoclastic/cryoglobulinemic vasculitis from benign pigmented purpuric dermatosis (capillaritis) or hypergammaglobulinemic purpura.

### C. MGUS Surveillance Recommendations & Escalation Criteria
- **Routine Surveillance (assuming stable CBC/CMP/Q-Igs and negative cryoglobulinemia workup):**
  - **Annual** SPEP with M-spike quantitation, serum free light chains (kappa, lambda, ratio), CBC with differential, CMP (calcium, creatinine/eGFR, albumin, total protein), and clinical symptom review.
  - Note: Do **not** use ESR as an indicator of inflammatory disease activity given her baseline paraprotein-driven ESR >120 mm/hr; use **CRP** when assessing inflammation.
- **Escalation Criteria for Formal In-Person Hematology Referral, Bone Marrow Biopsy, and Whole-Body Low-Dose CT or PET/CT:**
  1. **Any CRAB feature:** Hypercalcemia (>11.0 mg/dL or >1 mg/dL above ULN), renal insufficiency (Cr >2.0 mg/dL or eGFR <40 mL/min/1.73 m²), anemia (Hgb <10 g/dL or ≥2 g/dL decrease below baseline/LLN), or new bone pain/lytic lesions.
  2. **M-protein progression:** ≥25–50% increase in serum M-spike (e.g., rising to ≥2.3–2.7 g/dL or absolute rise ≥0.5 g/dL) or M-spike approaching/exceeding 3.0 g/dL.
  3. **Light-chain escape:** ≥50% rise in involved free lambda light chain, abnormal sFLC ratio (<0.26), or new Bence Jones proteinuria on UIFE.
  4. **New immunoparesis:** Suppression of uninvolved IgA or IgM below normal limits.
  5. **Cryoglobulinemia / Lymphoproliferative red flags:** Positive repeat cryoglobulinemia (Type I or Type II/III), hypocomplementemia (low C4), biopsy-proven cryoglobulinemic vasculitis, new progressive peripheral neuropathy, unexplained B-symptoms, lymphadenopathy, or hepatosplenomegaly.

---
*Electronically signed: Elena Campbell, MD — Hematology Consultation Service (`dr-elena-campbell`)*