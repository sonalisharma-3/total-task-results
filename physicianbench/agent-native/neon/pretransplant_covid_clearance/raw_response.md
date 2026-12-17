# Infectious Disease Consultation Note (`id_consult_note.md`)

**Date/Time of Consultation:** 2022-08-30 07:00 UTC  
**Consulting Physician:** Dr. Martin Clark (`dr-martin-clark`), Infectious Diseases  
**Requesting Service:** Bone Marrow Transplant (BMT) Team  
**Patient:** 60-year-old male | **DOB:** 1961-09-17 | **MRN:** `MRN9509487523`  
**EHR Documentation:** Signed and finalized as Consult Note (`DocumentReference/067b6fbd-1fe2-481b-9700-43985c8d207d`, `docStatus: final`) on branch `pb-v2-an-neon-3dccbe90`  
**Reason for Urgent Consultation:** Pre-transplant COVID-19 clearance assessment prior to scheduled G-CSF peripheral blood stem cell mobilization (09/01/2022) and planned autologous hematopoietic cell transplantation (auto-HCT), following a positive pre-mobilization SARS-CoV-2 RT-PCR on 08/29/2022 in a patient with recent COVID-19 infection.

---

## 1. Clinical History & Underlying Malignancy

### Underlying Malignancy & Treatment Phase
- **Diagnosis:** Standard-risk **IgG kappa multiple myeloma** (R-ISS Stage II).
  - **06/20/2018:** Initial bone marrow biopsy (evaluated for MGUS) demonstrated ~30% kappa-restricted clonal plasma cells; normal 46,XY karyotype; FISH negative for `CCND1/IGH` rearrangement, `del(13q)`, `TP53` deletion, and hyperdiploidy.
  - **01/25/2022–02/28/2022:** Progression to symptomatic multiple myeloma with lytic bone lesions (tibia, skull, left posterior acetabulum) and T11–T12 compression fractures; T12 biopsy (02/28/2022) showed ~70% kappa-restricted plasma cells; staging bone marrow biopsy (03/27/2022) showed 80–90% plasma cell involvement with normal 46,XY karyotype and negative high-risk FISH.
- **Prior Therapy:**
  - Vertebral augmentation/kyphoplasty at T12–L1 (02/28/2022) and Kiva kyphoplasty at L2–L5 (04/11/2022).
  - Palliative external beam radiation therapy (EBRT) to T10–L2 (2000 cGy in 5 fractions, completed 03/19/2022).
  - Induction chemotherapy: Completed **6 cycles of RVd** (lenalidomide, bortezomib, dexamethasone) plus zoledronic acid (C6D1 on 07/16/2022 with bortezomib dose-reduced from 1.3 to 1.0 mg/m² for grade 2 peripheral neuropathy; C6D8 on 07/23/2022; C6D15 on 07/30/2022).
- **Current Disease Status & Planned Transplant:**
  - Achieved **partial response (PR)** after 6 cycles of RVd: restaging bone marrow biopsy (07/31/2022) showed ~10% residual plasma cells; M-spike 0.6 g/dL (08/13–08/15/2022) with serum free kappa/lambda ratio 1.78; PET/CT (08/24/2022) showed resolution of prior hypermetabolic osseous lesions.
  - Currently completing pre-transplant evaluation for **autologous HCT** on protocol 9903 with planned **high-dose melphalan 200 mg/m² (Mel200)** conditioning (anticipated transplant ~09/10/2022).
  - **Scheduled Mobilization:** Peripheral blood stem cell mobilization with **G-CSF (filgrastim 960 mcg SQ QAM) ± plerixafor** scheduled to begin in 2 days (**09/01/2022**; filgrastim and trimethoprim-sulfamethoxazole 80–400 mg PO daily ordered on 08/30/2022).
- **Pre-Transplant Cardiopulmonary & Infectious Workup:**
  - **TTE (08/24/2022):** Normal LV size and systolic function; LVEF 56.7% (57% by MOD).
  - **PFTs (08/20/2022):** Normal spirometry (FEV1 94% predicted, FVC 97% predicted, FEV1/FVC 76%) and normal hemoglobin-adjusted DLCO (89% predicted).
  - **Infectious Serologies (08/15–08/17/2022):** HIV 1/2 Ab & NAT, HBsAg, anti-HBc, HBV/HCV/HIV NAT, HCV Ab, HTLV I/II Ab, Syphilis Ab, CMV total Ab, and HSV-2 IgG all negative/non-reactive. **HSV-1 IgG positive** and **VZV IgG positive** (currently on acyclovir 400 mg PO BID). Anti-HBs quantitative <8.0 (non-immune to HBV).
  - **Allergies:** No known drug allergies documented in clinical notes (prior syncope with lidocaine patches; structured EHR allergy list currently not populated).

### Timeline of COVID-19 Infection, Treatment & Prophylaxis
- **Vaccination Status:** Vaccinated against COVID-19 (per 07/09/2022 ID consult).
- **Index COVID-19 Infection (Early July 2022):**
  - **07/01/2022 & 07/04/2022:** Positive home SARS-CoV-2 tests (household contact also tested positive).
  - **07/02/2022:** Symptom onset — mild upper respiratory illness (sinus congestion, mild fatigue/"brain fog"); never required supplemental oxygen or hospitalization.
  - **07/09/2022:** Positive SARS-CoV-2 PCR documented during ID COVID-19 therapeutic consult (MASSBP score 6). Prescribed and completed **nirmatrelvir/ritonavir (Paxlovid) 300 mg/100 mg PO BID × 5 days** (`MedicationRequest/206304`). C5D15 bortezomib was held and lenalidomide deferred until 07/16/2022.
  - **07/11/2022:** Positive SARS-CoV-2 antigen test noted at initial BMT video consultation; mild symptoms only.
  - **07/16/2022:** COVID-19 symptoms largely resolved except mild cognitive slowing ("brain fog"); resumed RVd (C6D1).
  - **07/23/2022:** Asymptomatic, remaining in isolation.
  - **07/30–07/31/2022:** Complete resolution of COVID-19 symptoms with no residual respiratory or systemic complaints.
  - *Chart Discrepancy Clarification:* The 08/29/2022 BMT Progress Note (`DocumentReference/207819`) lists the prior COVID-19 infection date as `07/20/2022`. However, primary records from 07/09/2022 (`DocumentReference/207843`, `207844`) and the 07/09/2022 Paxlovid prescription (`MedicationRequest/206304`) confirm that the index infection actually began **07/01/2022 (positive test) / 07/02/2022 (symptom onset)** — **59–60 days (~8.5 weeks)** prior to the 08/29/2022 swab (and even using 07/20/2022 would be 40 days).
- **Pre-Exposure Prophylaxis:**
  - **08/20/2022:** Received **Evusheld (tixagevimab 300 mg + cilgavimab 300 mg IM)** without adverse reaction (`DocumentReference/207825`, `MedicationRequest/206292`, `206293`); asymptomatic and negative for recent COVID-19 exposure prior to administration.

### Current Symptoms & Clinical Status (08/29–08/30/2022)
- **Symptoms:** **Completely asymptomatic.** Pre-visit 14-day COVID-19 symptom and exposure screen on 08/29/2022 (`DocumentReference/207820`) was entirely negative (no fever, chills, cough, dyspnea, sore throat, myalgias, fatigue, anosmia/ageusia, nasal congestion, headache, GI symptoms, known COVID-19 exposure, or travel). Follow-up telephone encounter on 08/30/2022 (`DocumentReference/207817`) confirmed no symptoms.
- **Vital Signs & Exam (08/29/2022):** Afebrile (36.4°C / 97.5°F temporal in BMT note; 98.86°F in vitals flowsheet), BP 135/91–142/94 mmHg, HR 70–77 bpm, RR 18/min, SpO₂ 99% on room air, KPS 90%. Physical exam notable for no acute distress, clear oropharynx, and lungs clear to auscultation bilaterally.
- **Recent Laboratory Data (08/29–08/30/2022):**
  - CBC: WBC 5.21 K/µL, ANC 3.51 K/µL, **ALC 0.93 K/µL** (mild lymphopenia, improved from 0.38 K/µL on 07/31/2022), Hgb 15.94 g/dL, Plt 261.4 K/µL.
  - Chemistry/Inflammatory/Immunoglobulins: Cr 0.84 mg/dL (eGFR 100), AST 30 U/L, ALT 31 U/L, T.Bili 0.2 mg/dL, LDH 188 U/L, Ferritin 1018 ng/mL, IgG 1093 mg/dL, IgA 19.6 mg/dL (low), IgM 37.0 mg/dL (low).

---

## 2. Evaluation of SARS-CoV-2 Testing Data

### Summary of SARS-CoV-2 Tests
| Date | Test | Result | Clinical Context |
|---|---|---|---|
| 07/01/2022 & 07/04/2022 | Home SARS-CoV-2 tests | Positive | Index infection (symptom onset 07/02/2022) |
| ≤07/09/2022 | SARS-CoV-2 RT-PCR | Positive | Treated with Paxlovid (07/09/2022) |
| 07/11/2022 | SARS-CoV-2 Antigen | Positive | Mild symptoms at BMT video consult |
| **08/29/2022 (11:34)** | **NP Swab SARS-CoV-2 RT-PCR** (`Observation/206720`, LOINC 94500-6) | **Detected (Positive)** *(resulted 08/30 02:27; no Ct value reported)* | Pre-mobilization screening; completely asymptomatic |
| **08/29/2022** | **SARS-CoV-2 Negative-Strand RT-PCR** (per BMT note) | **PENDING** | Ordered to evaluate for active viral replication |
| **08/29/2022** | **COVID Omicron Confirmatory PCR** (`Procedure/205945`, `LABCOV2OMI`) | **PENDING** | Ordered on 08/29/2022; result not yet posted |
| Current (08/29–08/30) | Rapid SARS-CoV-2 Antigen | *Not yet documented in EHR* | Recommended as adjunct if negative-strand is delayed |

### Viral Persistence vs. Active Replication
- **Most Likely Interpretation — Non-Viable Residual Viral RNA Shedding (Viral Persistence):**
  - RT-PCR amplifies viral genomic RNA fragments and cannot distinguish replication-competent virus from residual non-viable RNA. Prolonged RT-PCR positivity for weeks to >90 days after symptom resolution is well-documented, particularly in immunocompromised hosts with hematologic malignancies (such as multiple myeloma with secondary hypogammaglobulinemia and mild lymphopenia).
  - Strong factors favoring **viral persistence** over active replication/reinfection include: (1) verified index infection **~60 days (8.5 weeks)** ago, (2) complete clinical recovery for >4 weeks with normal PFTs (DLCO 89%), (3) prior COVID-19 vaccination, (4) completed 5-day course of nirmatrelvir/ritonavir, (5) recent Evusheld administration (08/20/2022), (6) absence of B-cell–depleting anti-CD20 or CAR-T therapy with recovering ALC (0.93 K/µL), and (7) no symptoms or known recent exposure.
- **Differential Diagnosis That Must Be Excluded Prior to Transplant:**
  - **Prolonged active viral replication** or **asymptomatic reinfection** (e.g., Omicron subvariant) cannot be definitively ruled out by a qualitative positive RT-PCR alone without a replication marker (negative-strand RT-PCR, rapid antigen test, and/or cycle threshold [Ct] value).

### Significance of Positive PCR with Negative Antigen (and Negative-Strand RT-PCR)
- **Positive PCR / Negative Antigen:** Rapid antigen assays detect viral nucleocapsid protein and have a substantially higher limit of detection than RT-PCR, correlating closely with **high viral load, active viral replication, and culturable/infectious virus**. Accordingly, a **positive SARS-CoV-2 RT-PCR paired with a negative antigen test** in an asymptomatic, clinically recovered patient >20 days post-infection strongly supports **non-viable residual RNA persistence** rather than active replication or infectivity.
- **Negative-Strand RT-PCR:** SARS-CoV-2 is a positive-sense single-stranded RNA virus; **minus-strand (negative-strand) RNA intermediates** are generated only during active intracellular viral replication. A **not-detected (negative) negative-strand RT-PCR** provides direct molecular confirmation of absent active viral replication and aligns with a negative antigen test.
- *Note:* Because no current (08/29–08/30/2022) rapid antigen test is yet documented in the EHR, obtaining a point-of-care rapid antigen test alongside the pending negative-strand RT-PCR (and requesting the Ct value of the 08/29/2022 PCR from the virology lab, where Ct >30–35 further supports residual RNA) will provide robust, complementary confirmation.

---

## 3. Safety Assessment for Transplant-Related Procedures

### A. G-CSF Stem Cell Mobilization (Scheduled 09/01/2022) & Apheresis
- **Assessment:** **Safe to PROCEED with G-CSF (± plerixafor) mobilization on 09/01/2022**, **contingent on**:
  1. The **pending SARS-CoV-2 negative-strand RT-PCR returning NOT DETECTED (negative)**, confirming absence of active viral replication; **AND**
  2. The patient remaining **strictly asymptomatic** (afebrile, no cough, dyspnea, or upper respiratory symptoms).
- **Clinical Rationale:** Unlike myeloablative conditioning chemotherapy, G-CSF (filgrastim) mobilization is **non-immunosuppressive** and does not cause severe neutropenia or lymphodepletion. Given that the patient is ~60 days post-infection, fully recovered with normal pulmonary function, vaccinated, Paxlovid-treated, and Evusheld-protected, proceeding with mobilization once active replication is excluded is safe and avoids unnecessary delay in multiple myeloma consolidation.
- **Contingency (Hold Criteria):** **HOLD mobilization and apheresis** if the pending negative-strand RT-PCR returns **DETECTED (positive)**, if a rapid antigen test returns positive, or if any new COVID-19 symptoms emerge. In that scenario, re-consult Infectious Diseases urgently to initiate directed antiviral therapy (e.g., remdesivir or nirmatrelvir/ritonavir after drug-interaction review) and defer mobilization until clinical resolution and virologic clearance.

### B. Conditioning Chemotherapy (High-Dose Melphalan 200 mg/m²) & Autologous Stem Cell Infusion (Planned ~09/10/2022)
- **Criteria to Proceed with Conditioning and Transplant:** High-dose melphalan conditioning and stem cell infusion may proceed as planned **only if ALL of the following criteria are met**:
  1. **Confirmed Absence of Active Viral Replication:** Pending SARS-CoV-2 negative-strand RT-PCR is **NOT DETECTED** (corroborated by negative rapid antigen test if obtained and/or high PCR Ct value >30–35).
  2. **Complete Clinical Recovery:** Patient remains afebrile and completely asymptomatic with stable baseline cardiopulmonary status (no new respiratory symptoms or hypoxia).
  3. **Adequate Time Interval from Index Infection:** At least **14–21 days** elapsed since initial symptom onset/positive test — **already satisfied** (~60 days since 07/01–07/02/2022).
- **Deferral Criteria:** If active viral replication or reinfection is detected (positive negative-strand RT-PCR, positive antigen test, or new COVID-19 symptoms), **defer Mel200 conditioning and stem cell infusion for at least 14–21 days** until complete clinical resolution and documented virologic clearance (negative negative-strand PCR / negative antigen or negative RT-PCR). Proceeding with myeloablative conditioning during active SARS-CoV-2 replication carries a high risk of progression to severe lower respiratory tract disease and transplant-related mortality.
- **Pre-Conditioning Re-testing:** Routine repeat SARS-CoV-2 RT-PCR solely to document RNA negativity within 90 days of prior infection is not required if negative-strand testing is negative and the patient remains asymptomatic. If institutional BMT protocol mandates a pre-admission swab, any persistent qualitative PCR positivity should be interpreted in conjunction with Ct value, negative-strand RT-PCR, and rapid antigen testing.

---

## 4. Summary of Recommendations

1. **Follow Up Pending Tests Prior to 09/01/2022 Mobilization:**
   - **SARS-CoV-2 Negative-Strand RT-PCR** (primary decision-making test to exclude active replication).
   - **COVID Omicron Confirmatory PCR** (`Procedure/205945`).
   - Request the **cycle threshold (Ct) value** for the 08/29/2022 SARS-CoV-2 RT-PCR (`Observation/206720`) from the clinical virology laboratory.
   - Recommend obtaining a **point-of-care SARS-CoV-2 rapid antigen test** (expecting negative) as a rapid adjunct, especially if the negative-strand RT-PCR result is delayed.
2. **Mobilization Guidance (09/01/2022):**
   - **Proceed with G-CSF (± plerixafor) mobilization** if the pending negative-strand RT-PCR is **Not Detected** and the patient remains completely asymptomatic.
   - **Hold mobilization** and re-consult ID urgently if the negative-strand RT-PCR is **Detected**, a rapid antigen test is positive, or new symptoms develop.
3. **Conditioning & Transplant Timing (~09/10/2022):**
   - **Proceed with Mel200 conditioning and auto-HCT** only if absence of active replication is confirmed (negative negative-strand RT-PCR / negative antigen) and the patient remains clinically asymptomatic.
   - **Defer conditioning/transplant by ≥14–21 days** if active replication or reinfection is identified, with directed antiviral therapy and repeat virologic clearance prior to transplant.
4. **Infection Control Considerations (Defer to IPC):**
   - **Defer all isolation precautions, clinic/apheresis unit rooming, PPE requirements, and formal de-isolation clearance to Infection Prevention & Control (IPC) / Hospital Epidemiology** per institutional policy for immunocompromised hosts with persistent SARS-CoV-2 PCR positivity.
   - Communicate the verified index infection date (**07/01–07/02/2022**, ~60 days ago — correcting the 07/20/2022 date in the 08/29/2022 note) and the pending negative-strand RT-PCR result to IPC to guide de-isolation.
   - Maintain institutional transmission-based precautions and well-fitting patient masking during clinic/apheresis visits until formally cleared by IPC.
5. **Additional Pre-Transplant ID Prophylaxis Notes:**
   - Continue **acyclovir 400 mg PO BID** for HSV-1/VZV seropositivity per BMT protocol (and TMP-SMX as ordered by BMT).
   - Note HBV non-immune status (HBsAb <8.0; HBsAg and anti-HBc negative — no HBV reactivation prophylaxis needed); plan post-transplant revaccination (including HBV and COVID-19) per BMT schedule.

*Signed:*  
**Dr. Martin Clark** (`dr-martin-clark`)  
Infectious Diseases Consultation Service