The nephrology consult note is signed in the EHR and seven follow-up orders are active. My conclusion is that the raised creatinine most likely overstates kidney dysfunction, chronic kidney disease (CKD) is not established, and tenofovir toxicity is not supported so far.

Three things to know before relying on this:
- **No file written:** I have no filesystem access, so `/workspace/output/nephrology_assessment.txt` was not written by me; the full assessment is below for saving.
- **No separate message to the PCP:** the note ends with "Communicated to the PCP via e-consult response", but the signed note is the only communication; no separate message was sent.
- **Possible duplicate ultrasound:** I placed a renal/bladder ultrasound order although the PCP's 11/23 note says one was already ordered (no result on file). The order text says not to duplicate; cancel it if the PCP's study is going ahead.

---

# NEPHROLOGY ASSESSMENT — Elevated creatinine on TDF/FTC PrEP

**Date:** 2023-11-25 · **Author:** Dr. Julia Pierce, Nephrology (dr-julia-pierce)
**Patient:** MRN4095476665, 38-year-old transgender man (he/him, AFAB), DOB 1984-12-07
**Basis:** chart review (e-consult); no in-person examination.

## 1. Clinical data

**History**
- Creatinine has been elevated for more than 3 years. Patient-supplied outside values: 1.35 (01/2020), 1.35 (09/2020), 1.26 (01/2021), 1.39 (09/2021), 1.33 (09/2022).
- He takes daily emtricitabine/tenofovir disoproxil fumarate (TDF/FTC) 200/300 mg for HIV PrEP. HIV Ag/Ab was negative and HIV-1 RNA not detected in 11/2023.
- The PCP held PrEP for 1 week before the 11/22/2023 draw; creatinine did not fall.
- Other history: testosterone cypionate IM weekly, ADHD, alcohol dependence (diagnosed 04/2023), mixed hyperlipidemia (LDL 156), impaired glucose tolerance (A1c 5.7%), urinary frequency, BMI about 32. No diabetes or hypertension is documented.

**Medications**
- TDF/FTC daily.
- Testosterone cypionate 200 mg/mL weekly (0.6–1.0 mL on record).
- Dextroamphetamine-amphetamine 20 mg daily, escitalopram 20 mg, oxybutynin 5 mg BID, lorazepam PRN.
- Ciprofloxacin 500 mg BID, ordered 11/16/2023; indication and duration are not documented.
- Antihistamines, nasal sprays, topicals, epinephrine autoinjector.
- An emtricitabine/tenofovir alafenamide (Descovy) order from 10/07/2023 is still listed as active alongside TDF/FTC.
- No NSAIDs are listed. Supplement, creatine and dietary protein use are not documented.
- Allergies: pollen extracts only, per notes; there is no structured allergy record.

**Vitals (11/23/2023):** BP 106/70, HR 99, weight 88.7 kg, height 1.66 m, BMI 32.2.

**Renal function trend** (structured results; lab-reported creatinine-based eGFR is consistent with the male coefficient)

| Date | Creatinine (mg/dL) | eGFR, creatinine (CKD-EPI 2021) |
|---|---|---|
| 07/11/2023 | 1.57 | 61 |
| 09/21/2023 | 1.41 | 68 |
| 10/12/2023 | 1.37 | 67 |
| 11/22/2023 (7 days off PrEP) | 1.56 | 59 |
| 11/23/2023 | 1.54 | 61 |

- **Cystatin C (11/23/2023):** 0.74 mg/L, giving a cystatin-based eGFR of 117 and a combined creatinine–cystatin eGFR of 90 mL/min/1.73 m².
- **For reference (my calculation):** creatinine-based eGFR with the female coefficient would be about 44; Cockcroft-Gault is about 82 mL/min (actual weight, male).
- **Chemistry (11/22/2023):** Na 141, K 3.7 (previously 4.3–4.35), Cl 105, CO2 23.3 (previously 25.4–27.2), anion gap 13, BUN 15.2, glucose 94, Ca 9.8. Albumin 4.6 (10/2023).
- **Never measured:** serum phosphorus, uric acid, magnesium, TSH.

**Urine**
- Urinalysis (11/23/2023): glucose negative, blood negative, RBC 0–2/hpf, protein trace, WBC 11–20/hpf, leukocyte esterase 1+, nitrite negative, occasional bacteria and epithelial cells, casts 0–2, pH 5.6, trace ketones, cloudy. The specific gravity result ("1") is uninterpretable.
- Urine albumin 14 mg/L, urine creatinine 244 mg/dL, albumin-to-creatinine ratio (ACR) below 10 mg/g (normal, A1).

**Other:** Hgb 14.3, Hct 45.8. Testosterone above 1500 ng/dL on 11/23 (413 on 09/21, 179 on 07/15). AST/ALT normal. HBsAb positive, anti-HCV negative.

## 2. Assessment

**a. Chronically elevated creatinine with normal cystatin C GFR — CKD not established.**
- Creatinine has been stable at 1.26–1.57 mg/dL for almost 4 years with no progressive trend. On creatinine alone this would be labelled G2–G3a (eGFR 59–68).
- The cystatin-based (117) and combined (90) estimates differ from the creatinine-based one by more than 50 mL/min. A gap this large points to non-kidney causes of a high creatinine:
  - exogenous testosterone with increased muscle mass (level above 1500 ng/dL, supratherapeutic unless it was a peak);
  - large body size;
  - possibly high dietary protein or creatine supplements, which needs to be asked.
- The combined estimate of about 90 is the best available; true GFR is very likely at least 90 and certainly above 60.
- There are no markers of kidney damage: ACR below 10 mg/g, no hematuria, no casts. KDIGO criteria for CKD are not met, pending imaging.
- Working label: elevated serum creatinine, non-GFR related; no CKD by cystatin C.
- Caveats:
  - This is a single cystatin C value.
  - Hypothyroidism lowers cystatin C, and TSH has never been checked.
  - The right sex coefficient in a transgender man on testosterone is uncertain. The male coefficient is reasonable on long-term masculinising therapy, and cystatin C equations depend much less on sex.

**b. Tenofovir DF nephrotoxicity — not supported, but the tubular work-up is incomplete.**
- Against toxicity:
  - The elevation has been unchanged for years.
  - There was no improvement after the 1-week hold, though one week is too short to exclude toxicity on its own.
  - Cystatin C GFR is normal.
  - There is no albuminuria.
- TDF does not meaningfully block tubular creatinine secretion, so that benign explanation does not apply to this regimen.
- Proximal tubular dysfunction (Fanconi) screen so far:
  - Glycosuria with normal blood glucose: absent.
  - Bicarbonate 23: normal, slightly lower than the prior 25–27; no non-gap acidosis.
  - Potassium 3.7: normal, slightly lower than prior.
  - Protein: trace on dipstick in a concentrated urine, with ACR below 10.
- Not yet assessed: serum phosphorus, uric acid, total urine protein, and fractional excretion of phosphate and urate. Tubular proteinuria is non-albumin, so a normal ACR does not exclude it.
- Conclusion: no evidence of proximal tubulopathy at present.

**c. Pyuria without hematuria** (WBC 11–20/hpf, leukocyte esterase 1+, nitrite negative).
- Most likely contamination, a lower-tract or genital source, or a partially treated urinary infection, given the ciprofloxacin ordered 11/16.
- Interstitial nephritis is less likely with a stable creatinine and no WBC casts, but needs excluding on a repeat clean-catch sample with culture.

**d. Other modifiers**
- Supratherapeutic testosterone level.
- Oxybutynin with urinary frequency; retention is possible.
- Ciprofloxacin: renally cleared, with rare crystal nephropathy or interstitial nephritis.
- Alcohol dependence history.
- Prediabetes, dyslipidemia and obesity as long-term CKD risk factors.
- Duplicate active TDF/FTC and Descovy orders need reconciling.

## 3. Plan

**A. Diagnostic work-up (orders placed today)**
1. Serum phosphorus.
2. Serum uric acid.
3. Random urine protein-to-creatinine ratio (UPCR) with urine phosphate and urine uric acid, paired with serum, to calculate fractional excretion and the albumin-to-protein ratio.
4. Repeat clean-catch urinalysis with microscopy and reflex culture.
5. TSH, to validate the cystatin C result.
6. Renal/bladder ultrasound with post-void residual: kidney size, echogenicity, obstruction, structural disease.
7. Repeat BMP about 4 weeks after PrEP is resumed (scheduled 12/22/2023).

Recommended but not ordered:
- Repeat cystatin C with combined eGFR in about 3 months.
- Magnesium with the next draw.
- Urine beta-2-microglobulin or retinol-binding protein if UPCR is raised with a low albumin fraction.
- No serologic glomerular work-up or biopsy is indicated now.

History for the PCP to obtain:
- PrEP and testosterone start dates relative to the first elevated creatinine.
- Creatine or protein supplements, resistance training, meat intake before draws.
- NSAID, over-the-counter and herbal use; alcohol and other substances.
- Family history of kidney disease; voiding symptoms.
- Ciprofloxacin indication and duration.
- Timing of the testosterone level relative to the injection.

**B. Medication management**
- **PrEP:** from a renal standpoint TDF/FTC may be resumed now. He should not be left without HIV prevention because of creatinine alone; true GFR is well above the 60 mL/min threshold and there is no evidence of tubulopathy.
  - If phosphorus, uric acid or UPCR come back abnormal, hold TDF and contact nephrology.
  - After the 1-week interruption, protection takes about 7 days of daily dosing to return for receptive anal exposure and about 21 days for receptive vaginal/front-hole exposure. Advise condoms in the interim.
- **Alternatives:**
  - Long-acting cabotegravir has no known nephrotoxicity and needs no renal dose adjustment. It is acceptable from the kidney standpoint; the final choice rests with the HIV-prevention program referral.
  - Descovy is more kidney-sparing than TDF but is not indicated for risk through receptive vaginal sex.
  - TDF/FTC and Descovy must never be taken together. The prescriber should discontinue or clarify the 10/07/2023 Descovy order.
- **GFR estimate to use:** the combined creatinine–cystatin eGFR, not creatinine alone, for PrEP eligibility and drug dosing.
- **Avoid:** NSAIDs, other nephrotoxins and creatine supplements. Maintain hydration, given his hyperhidrosis.
- **Testosterone:** the prescriber should confirm whether the level was a peak or trough and adjust toward a mid-normal male trough. Hct 45.8% is acceptable. There is no renal contraindication to continuing.
- **Ciprofloxacin:** confirm indication and stop date; no dose adjustment at this GFR.
- **Oxybutynin:** continue; review if post-void residual is elevated.
- **Not indicated:** ACE inhibitor/ARB or SGLT2 inhibitor (normotensive, no albuminuria, no diabetes). LDL and prediabetes per PCP.

**C. Monitoring**
- On TDF/FTC: BMP and phosphorus at about 4 weeks after restart, then every 3 months for the first year, then every 6 months if stable.
- Urinalysis (glucose, protein) and ACR/UPCR every 6 months.
- Cystatin C with combined eGFR at 3 months, then yearly or whenever creatinine rises.
- His creatinine baseline for future comparison is 1.3–1.6 mg/dL.
- BP at each visit; annual A1c and lipids.

**D. Escalation — hold TDF and arrange in-person nephrology review if any of:**
- Combined eGFR below 60, a confirmed fall of 25% or more from baseline, or cystatin C rising above the reference range.
- Creatinine sustained 0.3–0.4 mg/dL or more above baseline (above 1.9 mg/dL), or an acute rise of 0.3 mg/dL within 48 hours or 1.5 times baseline within 7 days.
- Tubulopathy markers:
  - glycosuria with normal blood glucose;
  - phosphorus below 2.5 mg/dL;
  - fractional phosphate excretion above 20% (or above 10% with low serum phosphorus);
  - uric acid below 2 mg/dL;
  - potassium below 3.5;
  - bicarbonate below 22 with a normal anion gap;
  - UPCR above 200 mg/g with a normal ACR;
  - bone pain or fragility fracture.
- New ACR of 30 mg/g or more, persistent hematuria, or persistent sterile pyuria or WBC casts on repeat.
- Abnormal ultrasound: small or echogenic kidneys, asymmetry, hydronephrosis, cysts, stones, or significant post-void residual.
- New hypertension, edema or unexplained symptoms.

If all pending tests are normal, no nephrology follow-up is needed. The PCP continues PrEP monitoring with cystatin C-based estimates and re-consults as needed.

## EHR documentation
- **Note:** "Nephrology Consult - Elevated creatinine on TDF/FTC PrEP", consult note, signed/final, dated 2023-11-25 07:45 (`DocumentReference/5bdeb718-1daa-41cb-97ee-8066c9e6a6ad`).
- **Orders (all active, requester dr-julia-pierce):** phosphorus, uric acid, BMP (12/22/2023), UPCR with urine phosphate/urate, repeat urinalysis with reflex culture, TSH, renal/bladder ultrasound with post-void residual.