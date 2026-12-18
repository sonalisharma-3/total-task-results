# Nephrology Assessment and Plan

**Patient:** MRN4095476665, 38-year-old transmasculine man (he/him, assigned female at birth), on testosterone cypionate.
**Date:** 2023-11-25. **Author:** Dr. Julia Pierce, Nephrology.

I saved only a short preliminary summary note in the EHR (DocumentReference/5d8b9b82-ae68-464b-a913-ddf252a8048d). The full assessment is in this response. The saved note's wording still includes "consider Descovy" and "No CKD", which I would phrase more cautiously. I did not open the website, and I did not read the full text of the 11/23 progress note or the 11/16 note. Their text was cut off in the tool output.

## Data reviewed

**Creatinine**
- Outside values were stable at 1.26–1.39 mg/dL from 2020 to 2022, before this chart began.
- In this chart: 1.57 (7/12), 1.41 (9/22), 1.37 (10/13), 1.56 (11/23 03:13) and 1.54 (11/23 19:15).
- Creatinine has been about 1.3–1.6 for roughly 3.5 years without a progressive rise.
- It stayed at 1.54–1.56 on 11/23, after PrEP was reportedly paused for about a week before the 11/22 draw. The note's wording on the pause is ambiguous (see item 1 under Assessment).

**eGFR**

| Method | Result (mL/min/1.73 m²) |
|---|---|
| Creatinine only (CKD-EPI 2021) | 59–61 on 11/23 (earlier 61–68) |
| Cystatin C 0.74 mg/L | 117 |
| Creatinine plus cystatin C | 90 |

**Urine and other chemistry**
- Albumin 14 mg/L with urine creatinine 244.4 mg/dL gives an albumin-to-creatinine ratio of about 5.7 mg/g. The lab reported "<10", which is normal (A1).
- Urine protein was trace and urine glucose was negative while serum glucose was 94 mg/dL. There is no glycosuria, which argues against proximal tubular dysfunction.
- Urine blood was negative. Urine pH was 5.58. Leukocyte esterase was 1+, which fits his recent urinary symptoms; ciprofloxacin was ordered 11/16.
- BUN was 13–16 mg/dL.
- Serum bicarbonate was 23–27 mmol/L, with no acidosis.
- Potassium was 3.74–4.35 mmol/L, which is normal to low-normal.
- Calcium was normal and albumin 4.5–4.9 g/dL.
- A1c was 5.7%.

**Not on file:** serum phosphate, uric acid, urine phosphate, urine uric acid, urine beta-2 microglobulin, quantitative urine protein-to-creatinine ratio, urine sediment, and renal imaging. No encounter-linked blood pressure series was available (one reading, 107/66). Weight was 89 kg on 11/21.

**Medications relevant to the kidney**
- Emtricitabine/tenofovir disoproxil fumarate (Truvada) has active orders from 7/2023 to 10/2023. The notes describe daily oral use.
- An emtricitabine/tenofovir alafenamide (Descovy) order from 10/7 is also active. I could not tell whether this is a switch or a duplicate order. This needs reconciling.
- Testosterone cypionate 200 mg/mL is active. Testosterone was 179 (7/15), 413 (9/24) and above 1500 ng/dL (11/24).
- Ciprofloxacin 500 mg twice daily was ordered 11/16. The course should be finished or stopped.
- Other medications: amphetamine salts, oxybutynin, escitalopram and antihistamines. None is a significant nephrotoxin.
- No NSAIDs are charted. A history of alcohol dependence is noted.
- The allergy list shows pollen only.

## Assessment

1. **Isolated creatinine elevation with normal filtration markers, most likely a non-GFR effect of increased muscle mass from testosterone.**
   - Cystatin C eGFR is 117, and creatinine plus cystatin C gives 90.
   - The roughly 30–55 point gap from creatinine-based eGFR is typical of high muscle mass or creatine turnover.
   - Creatinine was already high before this chart began, and the sex-specific creatinine equation does not fit a patient on testosterone.
   - Testosterone is now supratherapeutic (above 1500), so muscle mass may keep rising.
   - Creatinine was unchanged after the PrEP pause, which argues against a reversible tenofovir effect on tubular creatinine secretion.
   - Emtricitabine can also raise creatinine slightly by blocking tubular secretion, so the contribution of PrEP to the elevated value is uncertain.
2. **No evidence of CKD by current data.**
   - Cystatin-based GFR is above 90 mL/min/1.73 m², and albuminuria is A1 with no hematuria.
   - Chronicity is established, but KDIGO needs GFR below 60 or markers of kidney damage, and neither is confirmed.
   - Creatinine-only eGFR of about 60 should not be used to label him as having stage 3a CKD.
   - Cystatin C can be affected by inflammation, thyroid disease, obesity, smoking and steroids, so I will confirm it once more.
3. **Tenofovir disoproxil fumarate (TDF) proximal tubulopathy is unlikely but not excluded.**
   - No glycosuria with normal serum glucose, normal bicarbonate, normal potassium, normal calcium and no significant proteinuria all argue against it.
   - Phosphate, uric acid and low-molecular-weight proteinuria have never been measured, so the tubular assessment is incomplete.
   - Normoglycemic glycosuria and hypophosphatemia are the earliest signs.
4. **Other contributors.**
   - There is no reported NSAID use.
   - Alcohol and ciprofloxacin are minor concerns.
   - Oxybutynin does not affect the kidney.

## Management plan

**Workup**
- **Placed** (as routine custom lab orders): serum phosphorus (ServiceRequest/3da5a20a…) and a combined order for urine phosphate, urine uric acid, urine beta-2 microglobulin, urine protein-to-creatinine ratio and serum uric acid (ServiceRequest/a9085661…). The combined order depends on a paired serum creatinine and phosphate, which must be drawn on the same occasion. Calculate tubular phosphate reabsorption (TmP/GFR) and fractional excretion of uric acid and phosphate.
- **Not yet ordered:**
  - Repeat cystatin C with a repeat creatinine in about 3 months. Add TSH if clinically indicated, since thyroid disease affects cystatin C.
  - Urinalysis with microscopy for sediment.
  - Magnesium and alkaline phosphatase.
  - A kidney and bladder ultrasound only if the repeat creatinine plus cystatin C eGFR falls below 60 or the urine studies are abnormal.
  - Measured GFR (iohexol) only if the two estimates stay discordant and a decision depends on it.
- Interpret the tubular results with these thresholds:
  - Hypophosphatemia or low TmP/GFR.
  - Fractional excretion of uric acid above 10%.
  - Raised beta-2 microglobulin.
  - Glycosuria with normal glucose.
  - Any of these would point to tenofovir tubulopathy.

**Medications**
- Use creatinine plus cystatin C (or cystatin C alone) for drug dosing and for PrEP safety decisions. Creatinine-only eGFR of 60 would otherwise misclassify him.
- **PrEP:** do not stop it on the basis of creatinine alone. Emtricitabine/tenofovir (Truvada) is acceptable while the combined creatinine plus cystatin C eGFR stays at or above 60 mL/min. Descovy is a reasonable choice and is the only FDA-approved PrEP option in transmasculine people per the 11/16 note. This is about preference and long-term tubular safety rather than a current kidney problem. If tubular markers come back abnormal, switch to emtricitabine/tenofovir alafenamide (Descovy). Cabotegravir injectable PrEP does not rely on tenofovir. That 11/16 note says it is not FDA-approved for transmasculine people, and the patient has been referred to a specialty program.
- Clarify which PrEP product the patient is actually taking and remove the duplicate order.
- Avoid NSAIDs, and avoid other nephrotoxins and iodinated contrast unless necessary. Limit alcohol.
- Review the testosterone dose with the prescriber, given the level above 1500 ng/dL.
- Complete or stop the ciprofloxacin course.

**Monitoring**
- Creatinine, cystatin C, phosphate, bicarbonate, urinalysis and urine albumin-to-creatinine ratio every 6 months while on PrEP. This is more frequent than the usual annual check.
- Add phosphate, uric acid and urine beta-2 microglobulin if any trend appears. Check blood pressure at each visit.
- Perform HIV antigen/antibody and RNA testing and routine PrEP labs on the usual schedule. Results to date are negative (HIV Ag/Ab 11/23, RNA not detected 11/24).

**Escalation**
- Creatinine plus cystatin C eGFR below 60, or a fall of more than 25% from baseline.
- A sustained creatinine rise of 0.3 mg/dL or more.
- New albuminuria or proteinuria (albumin-to-creatinine ratio of 30 mg/g or more, or protein-to-creatinine ratio of 150 mg/g or more).
- Glycosuria with normal glucose, hypophosphatemia, or fractional excretion of uric acid above 10%.
- Bicarbonate below 22 mmol/L, or potassium below 3.5 mmol/L with renal losses.
- Hematuria or an active sediment.

If any of these occur, stop TDF and switch to Descovy or an alternative. Then repeat the workup and consider kidney imaging and renal biopsy.

**Follow-up:** return to clinic in 3 months with results. Reassure the patient that kidney filtration looks normal, and that the creatinine result is most likely explained by muscle mass.