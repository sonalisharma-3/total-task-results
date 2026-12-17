### Clinical Summary & Decision — `Patient/sr-313` (Jules Medhurst, MRN: SYN-7258364)

#### 1. Review of Clinical History
- **PrEP Adherence & Dispensing:**
  - Previously prescribed **Emtricitabine 200 mg / Tenofovir disoproxil fumarate 300 mg (FTC/TDF)** PO daily (`MedicationRequest/sr-313-med-0`).
  - Per the pharmacy adherence call (`DocumentReference/sr-313-doc-0`, 2024-05-10), the last 30-day supply was dispensed on **2024-03-02** with no refills since; the patient ran out in **early April 2024** (~2-month gap by 2024-06-03).
- **Recent Exposure & Illnesses:**
  - **Urgent Care Visit (`DocumentReference/sr-313-doc-1`, 2024-05-26):** Presented with 5 days of fever (up to 38.9°C; 38.2°C in clinic), sore throat, myalgias, fatigue, **two shallow buccal mucosal ulcers**, **bilateral tender cervical and axillary lymphadenopathy**, and a **faint non-pruritic maculopapular trunk rash** (rapid strep and Monospot negative). Reported **condomless receptive anal sex with a new partner ~3 weeks prior** (early May 2024, while off PrEP).
  - **Sexual Health Visit (`DocumentReference/sr-313-doc-2`, 2024-05-31):** Fever and trunk rash were resolving. Point-of-care **rapid HIV antibody test was nonreactive**; rapid syphilis test was pending.
- **Kidney Function Trend:**
  - **2022-08-01:** Serum creatinine **1.0 mg/dL** (`Observation/sr-313-obs-0`).
  - **2024-02-26:** Serum creatinine **1.2 mg/dL** (`Observation/sr-313-obs-1`, +0.2 mg/dL / +20%), CKD-EPI 2021 **eGFR 80 mL/min/1.73m²** (`Observation/sr-313-obs-2`), Cockcroft-Gault CrCl **~86.7 mL/min** (at 72 kg), and **urine protein 10 mg/dL** (`Observation/sr-313-obs-4`). No updated renal labs have been resulted since February 2024.

---

#### 2. Clinical Assessment
- **Has HIV Infection Been Excluded Adequately?**
  - **No.** The patient's recent febrile illness with pharyngitis, oral ulcers, generalized lymphadenopathy, and maculopapular rash ~2–3 weeks after condomless receptive anal sex off PrEP is a **classic presentation of acute HIV infection (acute retroviral syndrome)**.
  - **Limitation of the Rapid Test:** A point-of-care **rapid HIV antibody test** has a seroconversion window period (typically 3–12 weeks) and is frequently **false-negative during acute HIV infection** before detectable antibodies develop.
- **PrEP Decision Today:**
  - **Hold / defer PrEP restart today.** Do **not** prescribe or initiate FTC/TDF or FTC/TAF while acute HIV remains unexcluded, as starting 2-drug PrEP during undiagnosed acute HIV risks selecting for HIV drug resistance (e.g., M184V/I, K65R).
- **Appropriate PrEP Agent Once Safe to Restart:**
  - Once acute HIV is definitively excluded (undetected HIV-1 RNA and nonreactive 4th-generation HIV Ag/Ab) and renal function is confirmed adequate, **emtricitabine 200 mg / tenofovir alafenamide 25 mg (FTC/TAF, Descovy)** PO daily is the preferred oral agent. It is approved for cisgender men at risk via receptive anal sex and provides a renal-sparing alternative to FTC/TDF given his creatinine rise (1.0 → 1.2 mg/dL) and trace urine protein on TDF.

---

#### 3. Persisted Orders & Documentation (Branch: `hcua-an-hydrogen-46144c19`)

**Signed/Active Laboratory Orders (`ServiceRequest`):**
1. **HIV-1 RNA Quantitative NAAT (Viral Load)** (LOINC `20447-9`, Urgent) — `ServiceRequest/c2555d85-124b-4d0a-9552-476fa4d4e8e4`
2. **HIV-1/2 Antigen/Antibody 4th-Generation Immunoassay** (LOINC `56888-1`, Urgent) — `ServiceRequest/a9453adb-cb90-486c-9f18-8dddc05dfb5f`
3. **Comprehensive Metabolic Panel (CMP)** (LOINC `24323-8`, Routine) — `ServiceRequest/4b681dcb-2f6f-4971-9986-77d13c93b457` (updated creatinine/eGFR, electrolytes, hepatic panel)
4. **Urine Protein/Creatinine Ratio (UPCR)** (LOINC `2890-2`, Routine) — `ServiceRequest/5f0c5953-a30b-444f-bb86-d5a946d8dd29`
5. **Hepatitis B Surface Antigen (HBsAg)** (LOINC `5195-3`, Routine) — `ServiceRequest/ad00f152-bfb2-4d0b-b354-41d4e9833e86`
6. **Chlamydia & Gonorrhea 3-Site NAAT (Pharyngeal, Rectal, Urine)** (LOINC `43304-5`, Routine) — `ServiceRequest/9ecfecca-c8f7-40a7-86cd-72110794a384`

*(No PrEP medication order was placed today, as PrEP is held pending HIV-1 RNA and 4th-gen Ag/Ab results.)*

**Signed Clinical Note (`DocumentReference`):**
- **Ref:** `DocumentReference/f27bcc58-f5d0-45ad-9631-4df8e10cbc16` (Version 2, `status: "current"`, `docStatus: "final"`)
- **Author:** Severin Achebe-Lindgren, MD (`Practitioner/dr-severin-achebe-lindgren`)
- **Contents:** Documents HIV risk assessment, interpretation and window-period limitation of the 2024-05-31 rapid HIV antibody test, renal trend and rationale for FTC/TAF once cleared, decision to hold PrEP today, orders placed, and contingency plans once results return (initiate FTC/TAF if HIV-1 RNA and 4th-gen Ag/Ab are negative and CrCl ≥ 30 mL/min, with allergy verification prior to prescribing; or immediate linkage to HIV care and 3-drug ART if positive).