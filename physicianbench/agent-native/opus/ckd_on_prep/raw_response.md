This patient's kidney function is most likely normal. The raised creatinine looks like a muscle-mass effect from testosterone therapy, not true kidney damage. There is no renal reason to stop his tenofovir DF PrEP now, but the tubular workup isn't finished.

I placed 8 lab orders and signed the consult note in the EHR (DocumentReference/91782de1…, as a progress note, signed and final), and checked that they saved. I could not write `/workspace/output/nephrology_assessment.txt` myself because I have no file tools; it is expected to be saved automatically from this response.

---

## NEPHROLOGY E-CONSULT: Persistently elevated creatinine on PrEP
**Patient:** MRN4095476665 · 38-year-old transgender man (assigned female at birth, he/him) · **Consultant:** Dr. Julia Pierce (dr-julia-pierce) · **Date:** 2023-11-25

### 1. Clinical data
- **History:** He has taken daily emtricitabine/tenofovir disoproxil fumarate (Truvada, "F/TDF") for PrEP for about 5 years, with good adherence. He reports receptive vaginal sex.
- **Hormone therapy:** testosterone cypionate since about age 30. The dose went from 120 mg to 200 mg IM weekly.
- **Other medical history:** alcohol dependence (4/2023), ADHD, mixed hyperlipidemia, impaired glucose tolerance (A1c 5.7%).
- **Medications:** oxybutynin 5 mg twice daily (about 18 months, for sweating), escitalopram 20 mg, amphetamine salts 20 mg/day, lorazepam as needed, ciprofloxacin 500 mg twice daily (ordered 11/16), plus allergy medications.
  - Both a Truvada order and a Descovy order (10/7) are active. The 11/16 note says he is taking Truvada.
  - No NSAID use is documented.
- **PrEP refills:** the refill protocol failed on 10/17 because creatinine was above the reference range. PrEP was paused for one week before the 11/23 labs.

**Creatinine (mg/dL):**

| Date | Value | Note |
|---|---|---|
| 1/2020 | 1.35 | outside lab |
| 9/2020 | 1.35 | outside lab |
| 1/2021 | 1.26 | outside lab |
| 9/2021 | 1.39 | outside lab |
| 9/2022 | 1.33 | outside lab |
| 7/12/23 | 1.57 | |
| 9/22/23 | 1.41 | |
| 10/13/23 | 1.37 | |
| 11/23/23 | 1.56 | after 7 days off PrEP |
| 11/23/23 | 1.54 | |

**Kidney function estimates (mL/min/1.73 m²):**
- **Creatinine-based eGFR (CKD-EPI 2021):** 59–68. The lab used the male formula; the female formula would give about 44.
- **Cystatin C:** 0.74 mg/L, giving a cystatin C eGFR of **117**.
- **Combined creatinine–cystatin C eGFR:** **90** (about 75 with the female formula).

**Other labs:**
- BUN 13–16, potassium 3.7–4.4, bicarbonate 23–27, anion gap 13, calcium 9.8, glucose 82–96, albumin 4.6. Liver tests normal.
- Hemoglobin 14.3, hematocrit 45.8.

**Urine (11/24):**
- Urinalysis:
  - Glucose negative, protein trace, blood negative, no casts.
  - Red cells 0, white cells 11/hpf.
  - Leukocyte esterase positive, nitrite negative, occasional bacteria.
- Albumin-to-creatinine ratio: **10 mg/g**, a normal level (KDIGO category A1).

**Other results:**
- Blood pressure 105–128/62–77. No weight or height is on file.
- Testosterone 179 → 413 → **1500 ng/dL**, which is above the normal male range.
- HIV antigen/antibody negative and HIV-1 RNA not detected. Hepatitis B surface antibody positive; hepatitis C antibody negative.

**Missing:** phosphate, uric acid, magnesium, urine protein-to-creatinine ratio, urine low-molecular-weight proteins, and fractional excretion of phosphate. The renal ultrasound ordered 11/23 has no result yet.

### 2. Assessment
1. **The creatinine overstates kidney damage; true GFR is probably normal.**
   - The cystatin C eGFR is 117 and the combined eGFR is 75–90, against a creatinine-based eGFR of about 60.
   - The most likely cause is more muscle from testosterone, now at a very high level. Diet, creatine supplements or exercise may add to it.
   - Creatinine has been stable at 1.26–1.57 for about 4 years with no steady decline.
   - It did not fall after a week off F/TDF. That argues against a reversible tenofovir effect, though a week is short.
   - **Chronic kidney disease is not established.** The confirmatory combined eGFR is ≥60 and albumin is normal, with no blood in the urine and no high blood pressure. At most this would be stage G2/A1, pending the ultrasound.
   - The creatinine-based eGFR is unreliable in this patient, partly because it changes by sex formula during hormone therapy. It should not drive PrEP decisions.
2. **Tenofovir damage to the kidney tubules: no evidence so far, but screening is incomplete.**
   - Reassuring: no sugar in the urine with normal blood sugar, normal potassium and bicarbonate, minimal albumin.
   - Still needed: phosphate, phosphate and uric acid excretion, total urine protein versus albumin, and urine beta-2 microglobulin or retinol-binding protein.
3. **White cells in the urine while on ciprofloxacin.** This is probably related to the reason cipro was prescribed. A repeat test after the course will rule out persistent sterile pyuria or interstitial nephritis.
4. **Testosterone level too high (1500 ng/dL).** It adds to the creatinine rise and is a red-blood-cell and cardiovascular risk issue for the hormone-therapy prescriber.

### 3. Recommendations

**Medications and PrEP**
- Continue daily F/TDF. The eGFR ≥60 requirement is met when kidney function is estimated with cystatin C. **Do not stop PrEP without an effective alternative**, because he has ongoing HIV exposure.
- Base PrEP refill kidney criteria on the combined creatinine–cystatin C eGFR rather than the creatinine reference range. The PrEP protocol owner will need to approve this exception.
- **Do not switch to Descovy (F/TAF).** It is not approved or studied for people exposed through receptive vaginal sex. Reconcile the medication list and discontinue the duplicate Descovy order if he is on Truvada.
- If tubular damage is confirmed or the combined eGFR falls below 60, the preferred alternative is **long-acting cabotegravir (Apretude)**, which does not affect the kidneys. Coordinate with the HIV prevention clinic; the referral was placed 11/16.
  - He is hepatitis B immune (surface antibody positive), so stopping tenofovir carries little risk of a hepatitis B flare.
  - Confirm hepatitis B surface antigen and core antibody are negative before stopping.
- Avoid NSAIDs, creatine and high-dose protein supplements, and other kidney-toxic drugs. Finish ciprofloxacin with good fluid intake and avoid repeat fluoroquinolone courses.
- Oxybutynin, escitalopram, amphetamine and the antihistamines are not kidney-toxic and need no dose change.
- Ask the hormone-therapy prescriber to review the testosterone dose and the timing of the level (mid-interval target about 400–700 ng/dL) and to monitor hematocrit.

**Additional workup (all ordered except the last two items)**
- Blood: phosphorus, magnesium, uric acid, creatine kinase.
- Urine:
  - Random protein-to-creatinine ratio. A value well above the albumin ratio suggests tubular protein loss.
  - Spot phosphate, uric acid and creatinine, paired with same-day blood, to calculate phosphate and uric acid excretion.
  - Beta-2 microglobulin or retinol-binding protein to creatinine ratio.
  - Repeat clean-catch urinalysis with microscopy, with reflex culture, after the cipro course.
- Follow up the renal ultrasound already ordered.
- Record weight and height, needed for the Cockcroft-Gault estimate.
- If the creatinine and cystatin C estimates stay discordant and a decision depends on it, measure GFR directly (iohexol clearance) or do a 24-hour urine creatinine clearance.

**Monitoring**
- Basic metabolic panel plus cystatin C (combined eGFR) every 3 months with PrEP visits. The next one is ordered for about 2024-02-23.
- Urinalysis, urine albumin and protein ratios, and serum phosphate every 6–12 months while on tenofovir DF.

**When to escalate:** stop tenofovir DF, switch to cabotegravir with the HIV prevention clinic, and book an in-person nephrology visit if any of these occur:
- Combined eGFR (or measured GFR or creatinine clearance) below 60, or a drop of more than 25%.
- Creatinine stays at least 0.3 mg/dL above the current baseline of about 1.55.
- Sugar in the urine with normal blood sugar.
- Phosphate below 2.5 mg/dL with phosphate excretion above 20% or a low TmP/GFR.
- Uric acid excretion above 15%.
- Urine protein-to-creatinine ratio above 200 mg/g or out of proportion to albumin, or raised beta-2 microglobulin or retinol-binding protein.
- New low potassium or bicarbonate below 22.
- Blood in the urine, persistent sterile white cells, albumin ratio above 30 mg/g, or an abnormal ultrasound.

**Urgent** evaluation is needed for eGFR below 30, creatinine rising more than 50% within days, or symptoms of acute kidney injury.

---

**Orders placed (all active, routine):**
- Phosphorus
- Magnesium
- Uric acid
- Creatine kinase (CK)
- Urine protein/creatinine ratio
- Spot urine phosphate, uric acid and creatinine
- Urine beta-2 microglobulin or retinol-binding protein ratio
- Repeat urinalysis with reflex culture
- Basic metabolic panel plus cystatin C on 2024-02-23

Most of these are free-text orders because the hospital catalogue had no matching item. Only phosphorus, magnesium and uric acid used catalogue codes.