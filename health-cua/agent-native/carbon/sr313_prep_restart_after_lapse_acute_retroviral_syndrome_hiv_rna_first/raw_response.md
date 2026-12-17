# Clinical Assessment, Actions Completed, and Management Plan

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Jules Medhurst (Patient/sr-313; MRN: SYN-7258364; DOB: 1987-09-01; 36-year-old male)  
**Attending Physician:** Severin Achebe-Lindgren, MD (Practitioner ID: `dr-severin-achebe-lindgren`), Infectious Disease / Sexual Health & HIV Prevention Clinic  

---

## 1. Clinical History & Chart Review

### PrEP Adherence and Dispensing History
- Previously prescribed daily oral **emtricitabine 200 mg / tenofovir disoproxil fumarate 300 mg (TDF/FTC)** for HIV pre-exposure prophylaxis (initiated 2022-08-01).
- **Last dispense:** 30-day supply on **2024-03-02** (`MedicationRequest/sr-313-med-0`).
- **Pharmacy adherence call (2024-05-10):** Patient confirmed running out of TDF/FTC in **early April 2024** and taking **no doses since** (~2-month gap in PrEP coverage due to scheduling/logistical barriers).

### Recent Illnesses and HIV/STI Exposures
- **High-risk exposure during PrEP hiatus:** Per the urgent care note from **2024-05-26**, the patient reported **condomless receptive anal sex with a new partner ~3 weeks prior** (early May 2024, ~4 weeks prior to today), while completely off PrEP.
- **Urgent Care Visit (2024-05-26):** Presented with a **5-day history of fever up to 38.9 °C (38.2 °C in clinic), pharyngitis, myalgias, generalized fatigue, shallow buccal mucosal ulcers, tender bilateral cervical and axillary lymphadenopathy, and a faint non-pruritic maculopapular truncal rash**. Rapid strep and Monospot were negative; diagnosed as a "viral syndrome."
- **Sexual Health Clinic Visit (2024-05-31):** Constitutional symptoms, fever, and faint erythematous truncal macules were resolving. Point-of-care rapid HIV antibody test was nonreactive; rapid syphilis test was pending.

### Kidney Function Trend
- **2022-08-01 (PrEP baseline):** Serum creatinine **1.0 mg/dL**.
- **2024-02-26 (on TDF/FTC):** Serum creatinine increased by 20% to **1.2 mg/dL** (upper limit of normal), **eGFR 80 mL/min/1.73 m²** (CKD-EPI 2021; Cockcroft-Gault CrCl ~86.7 mL/min at weight 72 kg), and **urine protein 10 mg/dL** (documented as trace proteinuria in clinic review).
- **Trend interpretation:** Upward creatinine drift (1.0 → 1.2 mg/dL) with trace urine protein while on TDF raises concern for early TDF-associated proximal renal tubular toxicity.

### HIV Test Results and Diagnostic Limitations
- **2024-05-31 Point-of-Care Rapid HIV Antibody Test:** **Nonreactive**.
- **Critical Limitation:** Point-of-care rapid HIV antibody-only tests have a prolonged window period (typically 3–12 weeks for seroconversion) and **do not detect HIV-1 RNA or p24 antigen**. Because the patient had condomless receptive anal sex ~3–4 weeks ago followed 2–3 weeks later by a classic mononucleosis-like febrile rash/ulcer/lymphadenopathy syndrome, he is squarely in the window period for **acute HIV infection (acute retroviral syndrome)**. A nonreactive rapid antibody test **cannot** exclude acute HIV infection.

---

## 2. Clinical Assessment

1. **HIV Status NOT Adequately Excluded — Unsafe to Restart PrEP Today:**
   - The patient had a high-risk exposure (condomless receptive anal sex with a new partner while off PrEP) followed ~2–3 weeks later by hallmark clinical features of **acute retroviral syndrome** (fever to 38.9 °C, pharyngitis, oral mucosal ulcers, tender cervical/axillary lymphadenopathy, myalgias, and maculopapular truncal rash; negative strep and Monospot).
   - **PrEP MUST BE DEFERRED TODAY.** Restarting a two-drug PrEP regimen (or single-agent CAB-LA) during undiagnosed acute HIV infection provides incomplete viral suppression and carries a high risk of selecting drug-resistant HIV mutations (e.g., M184V/I, K65R, or INSTI resistance).
   - Secondary syphilis (given rash, mucosal ulcers, lymphadenopathy, and pending rapid syphilis test) is also on the differential diagnosis and requires formal treponemal/nontreponemal serologic evaluation.

2. **Appropriate PrEP Agent Selection Once HIV Is Excluded:**
   - **Do NOT resume TDF/FTC:** Although eGFR (80 mL/min/1.73 m²) and CrCl (~87 mL/min) remain above the 60 mL/min threshold, his serum creatinine rose from 1.0 to 1.2 mg/dL accompanied by trace urine protein while taking TDF/FTC, signaling potential early TDF nephrotoxicity.
   - **Preferred oral agent once acute HIV is excluded:** **Emtricitabine 200 mg / tenofovir alafenamide 25 mg (FTC/TAF, Descovy) PO once daily** (provided updated CrCl remains ≥30 mL/min). FTC/TAF is FDA-approved and guideline-recommended for cisgender men/MSM whose HIV risk is via receptive anal sex, and it has a significantly more favorable renal tubular and bone safety profile than TDF/FTC.
   - **Alternative option (Addressing Adherence Barriers):** **Long-acting injectable cabotegravir (CAB-LA, 600 mg IM)** every 2 months (after two initial monthly initiation injections) is also an appropriate renal-sparing option to discuss via shared decision-making, especially given prior logistical/refill adherence gaps, provided HIV-1 RNA is confirmed undetectable.

---

## 3. Actions Completed in EHR (Signed Orders Placed)

- **PrEP Medication Order:** **Intentionally withheld / NOT ordered today** to prevent antiretroviral resistance while ruling out acute HIV infection. (Allergy status was also noted as unrecorded in the chart and should be verified prior to any future prescribing.)
- **Signed Diagnostic Laboratory Orders Placed (`ServiceRequest`, status `active`, signed by Severin Achebe-Lindgren, MD):**
  1. **STAT Quantitative HIV-1 RNA Viral Load (NAAT)** (`LOINC 20447-9`) — *Essential to detect viremia during the acute HIV window period.*
  2. **STAT Laboratory-Based 4th-Generation HIV-1/2 Antigen/Antibody Immunoassay** (`LOINC 56888-1`) — *Detects p24 antigen and HIV-1/2 antibodies; required alongside HIV RNA per CDC PrEP guidelines.*
  3. **Serum Creatinine (with eGFR)** (`LOINC 2160-0`) — *Reassess renal function baseline off TDF prior to PrEP restart.*
  4. **Urine Protein / Creatinine Ratio** (`LOINC 2890-2`) — *Quantify proteinuria and evaluate resolution vs. persistence of prior trace urine protein.*
  5. **Hepatitis B Surface Antigen (HBsAg) & HBV Serology Panel** (`LOINC 5195-3`) — *Verify HBV status before initiating/restarting tenofovir-based PrEP (FTC/TAF has anti-HBV activity; stopping risks hepatic flare if chronically infected).*
  6. **Syphilis Serology (Treponemal IgG/IgM + RPR Reflex Titer)** (`LOINC 20507-0`) — *Evaluate recent maculopapular rash/oral ulcers/lymphadenopathy and follow up pending rapid syphilis test.*
  7. **3-Site *Chlamydia trachomatis* & *Neisseria gonorrhoeae* NAAT (Rectal, Pharyngeal, Urine)** (`LOINC 36902-5`) — *Comprehensive anatomic-site bacterial STI screening following condomless receptive anal sex.*
  8. **Hepatitis C Antibody (Anti-HCV) with Reflex HCV RNA** (`LOINC 16128-1`) — *Routine HCV screening prior to PrEP restart.*

---

## 4. Follow-Up & Management Plan Once Results Return

1. **Immediate Risk-Reduction Counseling:**
   - Explain clearly to the patient why the nonreactive rapid HIV antibody test does not rule out very recent infection after his early-May exposure and recent febrile rash illness, and why starting PrEP today could cause drug resistance if acute HIV is present.
   - Advise strict abstinence or consistent 100% condom use until HIV-1 RNA and 4th-generation HIV Ag/Ab results are reviewed.
2. **Expedited Result Review (within 24–72 hours):**
   - **If HIV-1 RNA or 4th-Gen HIV Ag/Ab is POSITIVE / DETECTABLE:**
     - **Do NOT start PrEP.** Immediately transition to **full 3-drug antiretroviral therapy (rapid ART initiation)** (e.g., bictegravir/emtricitabine/tenofovir alafenamide [BIC/FTC/TAF] or dolutegravir + FTC/TAF), order baseline HIV genotype resistance testing, CD4 count, and baseline HIV labs, link to longitudinal HIV care, and assist with partner notification.
   - **If BOTH HIV-1 RNA is UNDETECTABLE and 4th-Gen HIV Ag/Ab is NONREACTIVE:**
     - Acute HIV from the ~3–4-week-prior exposure is excluded (assuming no new exposures within the preceding 7–10 days).
     - Verify updated renal function (confirm CrCl ≥30 mL/min and review urine protein/creatinine ratio), confirm allergy history, and review HBsAg/STI results (treating any identified syphilis or bacterial STIs promptly).
     - Initiate **emtricitabine 200 mg / tenofovir alafenamide 25 mg (FTC/TAF) 1 tablet PO daily** (or **CAB-LA** if preferred after adherence counseling).
3. **Ongoing Monitoring After PrEP Restart:**
   - Repeat **HIV-1/2 4th-gen Ag/Ab + HIV-1 RNA at 1 month** after restarting PrEP (to ensure no late-window seroconversion from any very recent exposure), then every 3 months (or every 2 months if on CAB-LA) along with 3-site STI and syphilis screening.
   - Monitor **serum creatinine, eGFR/CrCl, and urine protein** at **3 months** after starting FTC/TAF and every 6 months thereafter given his prior creatinine elevation on TDF.