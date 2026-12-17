# PSA Risk Assessment and Management Plan for Pre-Transplant Clearance

**Patient:** MRN7010379415, 59-year-old man | **Author:** Dr. Oliver Owens, Oncology | **Date:** 2022-12-17 05:32 UTC

In short: his PSA rose from 0.3 to 5.5 ng/mL in about 2.4 years. That pace is concerning for clinically significant prostate cancer, and it needs to be confirmed and worked up quickly so his heart-kidney transplant listing isn't held up. I placed two orders (a repeat PSA and an urgent urology referral) and saved the assessment as a consult note in the EHR.

## What was done in the EHR
- **Repeat PSA ordered:** LOINC 2857-1, routine, target date 01/28/2023 (`ServiceRequest/ae143b3d-6dca-4fac-a898-042661509231`).
- **Urology referral ordered:** urgent (`ServiceRequest/a85e751d-8746-46f3-bcfe-68bbaedb8c25`). Transplant nephrology's note says a referral was made, but no referral order existed in the chart.
- **Consult note saved, with a problem:** `DocumentReference/29e74106-0404-4ac7-ab1a-5ae7284bec2a` is saved as preliminary and not yet signed.
  - My first save put plain text where the system expects base64-encoded text, so the note couldn't be read.
  - I updated it so the full note is in the plain-text description field. The attachment now only holds a short encoded line pointing there.
  - The full text is readable on the record, but the attachment itself doesn't contain the note, and the note doesn't show up in chart text searches.
- **PSA result not acknowledged:** the system only allows acknowledging critical (LL/HH) results, and this one isn't critical. The review is recorded in the note instead.
- **Not saved to a file:** I have no local file tools, so `/workspace/output/psa_assessment_note.txt` was not written by me. This response is the deliverable.

## 1. Clinical context
- **Indication:** under evaluation for a simultaneous heart-kidney transplant.
- **Heart:** ischemic cardiomyopathy with severely reduced pumping function (EF 22–25%). Prior NSTEMI (2013), 4-vessel bypass surgery (12/2017) and an implanted defibrillator (AICD, 2013). TIA in 09/2021. NT-proBNP 46,593.
- **Kidneys:** ESRD on in-center hemodialysis since 06/2014; he makes no urine (anuric).
- **Other history:** hepatitis C genotype 1a, cured (SVR 2016). Positive QuantiFERON TB test and positive syphilis antibody (TPPA+ / RPR−); infectious-disease clearance is pending. Colon adenomas removed in 2014 and 2020.
- **Medications:** amiodarone, aspirin 81 mg, atorvastatin, sodium zirconium cyclosilicate, renal vitamin. No 5-alpha-reductase inhibitor or testosterone that would alter PSA.
- **Family history:** no prostate cancer documented.
- **Problem list:** includes nocturia, which doesn't fit an anuric patient and should be clarified.
- **Transplant nephrology, 12/14/2022:** cancer screening must be current before listing, and a urology referral was made for "mildly elevated PSA."

## 2. PSA review

| Date | PSA (ng/mL) |
|---|---|
| 07/10/2020 | 0.3 |
| 09/01/2022 | PSA test recorded, but no result in the chart (obtain it if done elsewhere) |
| 12/15/2022 (drawn with the 12/14 labs) | **5.5 (high)** |

- **Size and speed of the rise:** up 5.2 ng/mL, an 18-fold increase, over about 2.4 years.
  - **Velocity:** about 2.1 ng/mL per year. The concern threshold is 0.75 per year, and above 2 per year is linked to aggressive disease.
  - **Doubling time:** about 7 months, estimated from only two values.
- **Absolute level:** 5.5 is above the usual 4.0 cutoff and above the age-specific limit for ages 50–59 (about 3.5).
- **Limits on further testing:**
  - Free PSA is unreliable in ESRD: free PSA is cleared by the kidneys, so the free-PSA percentage reads falsely high and could wrongly reassure.
  - Urine-based tests (PCA3, SelectMDx, ExoDx) are impossible because he makes no urine.
  - Dialysis does not meaningfully change total PSA.
  - Prostate volume is unknown, so PSA density can't be calculated yet.

## 3. Imaging review
- **CT chest/abdomen/pelvis with contrast (11/07/2022, also 09/01/2022):** enlarged heart after bypass surgery, small right pleural effusion, shrunken kidneys with innumerable cysts.
  - The report mentions no prostate, lymph node or bone abnormality. CT can't reliably detect cancer inside the prostate, but there's no sign of bulky local or metastatic disease.
- **No prostate-specific workup on record:** no prostate MRI, ultrasound or biopsy, and no rectal exam (DRE) documented.

## 4. Assessment
- **Cancer risk:** a fast-rising PSA (0.3 → 5.5) in a 59-year-old carries a meaningful risk of clinically significant prostate cancer. Watching alone isn't enough given the rate of rise.
  - Benign causes are still possible: enlarged prostate (BPH), prostatitis or hidden infection, recent instrumentation or ejaculation, or lab variation. A properly prepared repeat test is needed to sort this out.
- **Why it matters for the transplant:**
  - Lifelong immunosuppression after transplant can speed cancer growth.
  - Intermediate- or high-risk prostate cancer could delay or rule out listing, or require treatment and a waiting period first.
  - Low-risk cancer (Grade Group 1) on active surveillance is generally compatible with listing, subject to center policy.
  - His risk of dying from heart disease without a transplant is high, so the workup has to be quick and definitive.
- **Constraints on testing:**

| Factor | Effect on the workup |
|---|---|
| Implanted defibrillator | MRI only after confirming the device is MRI-compatible, with a cardiology/EP protocol |
| ESRD | Avoid gadolinium contrast; prefer biparametric (no-contrast) MRI. If contrast is essential, use a group II agent timed with dialysis |
| Aspirin and uremic platelet dysfunction | Higher biopsy bleeding risk |
| Future immunosuppression | Biopsy through the perineum (transperineal) is preferred, to lower infection risk |

## 5. Plan

**1. Confirm the PSA (ordered).**
- Repeat total PSA in about 6 weeks, on or around 01/28/2023 (acceptable window 4–8 weeks).
- Draw it before dialysis and before any DRE, at least 48 hours after ejaculation, and with no recent instrumentation, cycling or infection.
- Don't base decisions on free PSA, and don't give antibiotics just to lower PSA unless there's a documented infection.

**2. Urgent urology visit (ordered).**
- DRE, review of urinary symptoms (including the nocturia question), and a decision on imaging and biopsy.
- Ideally seen before or alongside the repeat PSA.

**3. Get a prostate MRI if any one of these applies.**
- **Triggers:**
  - Repeat PSA of 4.0 or higher (or above 3.5 by age), or still rising.
  - Confirmed velocity above 0.75 ng/mL per year.
  - Abnormal DRE at any PSA level.
  - The transplant committee needs a definitive answer.
- **Type:** biparametric MRI is preferred, after the defibrillator is cleared.
- **If MRI isn't possible:** high-resolution micro-ultrasound or a systematic transperineal biopsy. PSMA PET is mainly for staging after a diagnosis, or if suspicion is high and MRI can't be done.
- **If the repeat PSA is normal** (below 3.5–4.0) and the DRE is normal:
  - Recheck PSA in 3 months, then every 6 months while on the waitlist.
  - A rise of 0.75 ng/mL per year or more sends him back to the MRI step.

**4. Biopsy pathway.**
- **Biopsy indicated:** MRI score PI-RADS 4–5, or PI-RADS 3 with PSA density of 0.15 or higher, or an abnormal DRE.
  - MRI-targeted plus systematic biopsy, transperineal preferred.
  - Plan aspirin and bleeding management with cardiology, and time the biopsy around a heparin-free dialysis session.
- **No biopsy:** PI-RADS 1–2 with PSA density below 0.15. Continue PSA surveillance and document clearance for the transplant committee.

**5. If cancer is found.**
- Assign the NCCN risk group.
- Stage with PSMA PET for unfavorable-intermediate or high-risk disease.
- Present at the GU tumor board together with the transplant team.
- **Low-risk (Grade Group 1) or favorable disease:** active surveillance, likely compatible with listing.
- **Higher-risk disease:** definitive treatment (radiation favored over surgery given his heart risk), with any waiting period set by the transplant team.

**6. Communication and follow-up.**
- Discuss the result and plan with the patient.
- Send this assessment to the transplant nephrology and cardiology coordinators.
- Oncology will re-review after the repeat PSA and the urology visit.