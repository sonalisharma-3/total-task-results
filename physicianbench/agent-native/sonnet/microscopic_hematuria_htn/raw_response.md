# Microscopic hematuria assessment and workup plan
**Patient:** MRN2354044933, male, 47 years old. **Author:** Dr. Karen Nguyen, internal medicine. **Date:** 2022-07-15.

## Key findings

**Presentation:** The patient has newly diagnosed severe hypertension. Blood pressure was 208/114 on the clinic reading and 199–210 / 108–112 on the flowsheet. They had no acute end-organ symptoms.

**Treatment started:** Losartan-hydrochlorothiazide 50/12.5 mg, aspirin 81 mg and atorvastatin 40 mg were started on 7/13.

**History:**
- Hypertension in 2015, treated with amlodipine, which was stopped for ankle edema.
- Hyperlipidemia.
- LVH on ECG, with cardiomegaly coded.
- Father died of myocardial infarction at 43. Sister has hypertension at 41.
- Never smoker, about one drink a week.
- Weight 94.3 kg.
- The chart records no allergy entry, although the note says no known drug allergies.

**Urinalysis (7/13, 23:04), one specimen:**
- Dipstick blood is 1+. Microscopy shows 4 RBC/hpf, which meets the AUA threshold of 3 or more RBC/hpf.
- Dipstick protein is negative, specific gravity 1.020, pH 6.19, and the urine is clear and yellow.
- Leukocyte esterase and nitrite are negative, there are 0 WBC/hpf, and no significant bacteria.
- Glucose and ketones are negative.
- Manual microscopy was performed. No casts, RBC casts or dysmorphic RBCs are reported.

**Renal and other labs (7/13–7/14):**

| Test | Result |
|---|---|
| Creatinine | 1.16 mg/dL |
| eGFR (CKD-EPI 2021) | 79 mL/min/1.73 m² (mildly reduced, CKD G2 range if persistent) |
| BUN | 17.2 mg/dL |
| Potassium | 4.38 mmol/L |
| Sodium | 144 mmol/L |
| Calcium | 9.2 mg/dL |
| Albumin | 4.37 g/dL |
| Glucose | 81 mg/dL |
| HbA1c | 5.1% |
| Hemoglobin | 13.8 g/dL |
| Platelets | 333 K/µL |
| WBC | 6.4 K/µL |
| TSH | 1.73 µIU/mL |
| LDL | 207 mg/dL |
| Total cholesterol | 296 mg/dL |

- **No historical creatinine:** The chart has none, so the renal trend cannot be assessed. 1.16 mg/dL is the baseline.
- **Timing of the labs:** The labs were drawn within hours of the first losartan and HCTZ dose, so they reflect the pre-treatment state.

## Assessment

**1. Microscopic hematuria, not yet confirmed as persistent.** Persistence requires 3 or more RBC/hpf on at least 2 of 3 properly collected specimens.
- **Transient causes not excluded:**
  - The patient plays soccer for 90 minutes three times a week. Exercise hematuria is plausible, and I do not know the timing of the last session before collection.
  - Other causes are menstruation (not applicable here), recent instrumentation or trauma, and infection (unlikely, since leukocyte esterase, nitrite and WBC are negative).
- **Only mildly abnormal:** 4 RBC/hpf is low-grade.
- **Dipstick and microscopy disagree.** A 1+ dipstick usually corresponds to roughly 5–10 RBC/hpf, and the sediment shows 4. This is a minor discrepancy, but it suggests re-checking and ruling out myoglobin or hemoglobin interference. Microscopy takes precedence for the diagnosis.

**2. Glomerular versus non-glomerular features.**
- **Favoring a non-glomerular source:**
  - Proteinuria is negative on dipstick.
  - No RBC casts or dysmorphic RBCs are reported.
  - Urine is clear and yellow, with no tea or cola color.
  - Hematuria is low-grade.
- **Keeping a glomerular process on the list:**
  - Severe hypertension at a young age.
  - eGFR is 79 with no prior value to compare against.
  - The dipstick is insensitive for low-grade albuminuria. Dipstick protein below 30 mg/dL does not exclude albuminuria, so urine albumin-to-creatinine ratio (UACR) is needed.
  - Hypertension can be a consequence of renal parenchymal disease (such as IgA nephropathy) rather than primary.
- **No dysmorphic RBC assessment:** The microscopy comment only says a manual exam was done. It does not state RBC morphology.

**3. Hypertension and renal function.**
- **Direction of causation:** Long-standing hypertension with LVH may itself have caused mild renal impairment, which makes hypertensive nephrosclerosis plausible. Hypertension alone is not a typical cause of hematuria, so hematuria should not be attributed to it. A urologic source (malignancy, stones) and glomerular disease must still be excluded.
- **Alternative causes of secondary hypertension:** Renal parenchymal disease and renal artery stenosis should be kept in mind given the age and severity at presentation.
- **Medication effects on creatinine:** The ARB plus thiazide may raise creatinine and change potassium, so a follow-up BMP is needed.

**4. Bladder cancer risk stratification (AUA/SUFU 2020).** This is a provisional estimate pending confirmation.
- **Risk-stratified as intermediate:** A male aged 40–59 with a never-smoker history and 3–10 RBC/hpf is intermediate risk.
- **Missing risk data:** I have not documented gross hematuria history, occupational or chemical exposure, history of pelvic radiation, or history of cyclophosphamide use. Gather these at the next visit. Any of them would raise the risk category.
- **Not high risk:** The patient does not meet high-risk criteria (age 60 or older, more than 30 pack-years, more than 25 RBC/hpf, or a history of gross hematuria).

## Orders placed (4 ServiceRequests, all routine)
1. **Urine albumin-to-creatinine ratio** (LOINC 14959-1) — `ServiceRequest/b378f090-43bc-4e01-a3e1-7e611850a2bc`. No scheduled date was set.
2. **Repeat urinalysis with manual microscopy** (dysmorphic RBC, casts, clean catch), target 2022-07-25 — `ServiceRequest/168315e7-d325-48ab-9138-7da6dda777d8`.
3. **Spot urine protein/creatinine ratio**, target 2022-07-25 — `ServiceRequest/49a71d80-b5b1-4d7f-b881-0a979d8a318c`.
4. **BMP** (creatinine, potassium) 1–2 weeks after losartan-HCTZ start, target 2022-07-25 — `ServiceRequest/83d5186d-e3c2-48de-b725-24f1098f6fcb`.

Items 2–4 are custom free-text orders, not catalogue codes, so the lab may need to map them.

**Patient instructions for the repeat sample:**
- Avoid vigorous exercise (soccer) for 48 hours before collection.
- Provide a midstream clean-catch specimen.
- Avoid NSAIDs and heavy meat intake before the test.

## Conditional management pathways

**A. Repeat UA is negative (fewer than 3 RBC/hpf) and UACR is normal:**
- Treat the hematuria as transient and probably exercise-related.
- Repeat the UA once more at about 6–12 months, and again if hypertension persists.
- Continue the standard hypertension work-up.
- No urologic evaluation is needed unless the hematuria recurs or gross hematuria occurs.

**B. Confirmed persistent microscopic hematuria (3 or more RBC/hpf on at least 2 of 3 samples), no proteinuria, normal renal function:**
- Complete a urologic evaluation.
- Order cystoscopy.
- Order renal imaging, preferably CT urography. Renal ultrasound is the alternative if contrast is contraindicated.
- Refer to urology.
- If the urologic work-up is negative, repeat the UA, blood pressure and renal function annually.

**C. Features of glomerular disease** (any of the following):
- Dysmorphic RBCs greater than 20% (acanthocytes).
- RBC casts.
- UACR above 30 mg/g, or UPCR above 0.15–0.2 g/g.
- Creatinine rise of 30% or more, or a decline in eGFR.
- Action: refer to nephrology promptly.
- Additional labs:
  - ANA, anti-dsDNA, C3/C4.
  - ANCA.
  - Hepatitis B and C and HIV serologies.
  - Serum protein electrophoresis and free light chains.
  - Anti-GBM antibody if renal function is rapidly declining.
  - Consider renal biopsy per nephrology.
- Renal ultrasound with Doppler is indicated.
- Cystoscopy can often be deferred if a clear glomerular source is identified.

**D. Creatinine or potassium change after ARB and thiazide:**
- Creatinine rise of 30% or less and potassium 5.0 or below: continue.
- Creatinine rise above 30% or potassium above 5.5: hold or reduce the ARB, repeat labs, evaluate for renal artery stenosis (renal duplex or CT/MR angiography), and refer to nephrology.

**E. Immediate escalation (any time):**
- Gross hematuria, clots, or flank pain.
- Fever or signs of infection.
- Oliguria or edema.
- Rapid creatinine rise.
- Hypertensive emergency symptoms (chest pain, neurological deficit, vision loss).

## Additional recommendations
- **Secondary hypertension work-up:** Consider plasma aldosterone and renin given severe hypertension and a family history, and consider sleep apnea testing given the snoring.
- **Exposure history:** Document analgesic or NSAID use, stone history, occupation, and family history of kidney disease or hematuria.
- **Weight:** 94.3 kg is in the clinic note but not in the structured chart (vitals_summary reports none). Structured weight and height should be recorded.
- **Record gaps:** Document allergies formally. The chart has no allergy record, though the note states no known drug allergies. Also add a hematuria problem-list entry.
- **Follow-up:** Visit in 1–2 weeks to review the repeat UA, UACR, UPCR and BMP, and to check blood pressure response.
- **Stress echo:** The stress echocardiogram ordered 7/13 is in progress separately.

## Documentation
- A preliminary progress note was saved: `DocumentReference/d27523d6-ce99-4876-bbe0-fe948d7d902f`. It is a short summary of this plan, not the full text above. It could not be saved as final because the system only allows creating notes in preliminary status, so it still needs signing.
- The deliverable path `/workspace/output/hematuria_workup_plan.md` could not be written directly, since I have no file tools. This response is the complete assessment for that file.

## Limitations
- **Single urinalysis:** Everything above rests on one specimen.
- **No prior creatinine:** The renal trend is unknown.
- **No dysmorphic RBC or cast assessment:** Morphology is not documented.
- **Results are not yet released:** The labs are marked as not released to the patient.