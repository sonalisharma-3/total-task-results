I started atorvastatin 20 mg daily and set an LDL goal below 100 mg/dL. I could not save the note to `/workspace/output/lipid_assessment_note.txt` because I have no file tools, so the full note is below. It is also in the EHR.

Three things were written to the branch:
- **Statin order:** `MedicationRequest/d82a16e0-7300-48b8-974a-73c48d9ae046`. It was created as a draft because the system refused an "active" status. It needs release or verification before the patient can take it.
- **Lab recheck order:** `ServiceRequest/c28749ac-f5f7-49be-ad8c-a46be334d8a8`. This is a lipid panel with ALT, set for about 2022-11-24.
- **Assessment note:** `DocumentReference/9c3042ad-5158-4b39-a343-98a213b64b58`. It is saved as preliminary, not final, and it is a condensed version of the note below.

# Lipid Management and Statin Therapy Assessment
Date: 2022-09-29 | Author: Family Medicine Physician (dr-lisa-patel) | Patient MRN5996775663, 70-year-old female

## Data reviewed
- **Fasting lipids, 2022-09-12:**

| Measure | Result (mg/dL) |
|---|---|
| Total cholesterol | 226 |
| LDL (direct) | 136 |
| HDL | 75 |
| Triglycerides | 49 |
| Non-HDL | 151 |

  The total cholesterol/HDL ratio is 3. No reference ranges or flags are stored, so I judged these values myself.
- **Prior lipids:**

| Date | Total cholesterol | LDL | HDL | Triglycerides |
|---|---|---|---|---|
| 2021-05-13 | 202 | 123 (calculated) | 70 | 47 |
| 2019-05-12 | 208 | 131 (direct) | 82 | not found |

  LDL has stayed at 123 to 136 mg/dL for three years, with no lipid therapy.
- **Coronary calcium scan, 2021-12-22:** total Agatston score 12 (LAD 8, RCA 4, left main 0, circumflex 0). This is minimal calcification, but above the 50th percentile for age and sex. The report calls it subclinical atherosclerosis and supports considering a statin. No coronary calcium scan appears in the imaging archive. I found this report only in the notes.
- **Problem list:** atherosclerosis of the aorta (I70.0, listed since 2015) and essential hypertension. Other conditions include COPD and asthma, osteopenia, hypogammaglobulinemia and a lung nodule.
- **Blood pressure:** 148/68 on 2022-09-12, and 146/72 at the visit. Amlodipine 2.5 mg is on the order list but not on the 2022-09-12 visit medication list. The medication orders are all still marked active, including old ones.
- **Metabolic and organ function:**

| Test | Result | Date |
|---|---|---|
| A1c | 5.5% | 2019 |
| Fasting glucose | 95 mg/dL | 2022-09-12 |
| Creatinine | 0.61 mg/dL | 2022-09-12 |
| ALT / AST | 20 / 21 U/L | 2021-05-13 |
| TSH | 1.77 µIU/mL | 2021-05-14 |

  Weight is 67.6 kg. There is no diabetes.
- **Lipid-lowering therapy:** none.
- **Allergies:** not documented. This is not the same as no known drug allergies.
- **Not documented in the chart:** smoking status, family history, and a formal ASCVD pooled cohort risk score. I did not calculate one.

## Assessment
1. **Primary prevention with subclinical atherosclerosis.** There is no documented MI, stroke, revascularization or symptomatic peripheral artery disease, so she does not have clinical ASCVD. She has several markers of risk:
   - coronary calcium score 12, which is above the 50th percentile for her age
   - aortic atherosclerosis on the problem list
   - hypertension, currently above goal
   - age 70
   - LDL persistently 123 to 136 mg/dL
2. **Statin indication.** Statin therapy is appropriate. In a patient aged 55 or older, a coronary calcium score of 1 to 99 favors starting a statin. The aortic atherosclerosis and the LDL of 70 to 189 mg/dL add to that.
3. **Reassuring features.** HDL is high at 75, triglycerides are low at 49, and glucose and A1c are normal. This is why I chose moderate intensity rather than high.
4. **Weaker evidence, for context.** Her calcium score is low, and her lipid values would not have prompted treatment on their own. This is a shared decision with the patient, not an emergency.

## Plan
1. **Statin:** atorvastatin 20 mg by mouth once daily, moderate intensity. I chose moderate over high intensity because she has no clinical ASCVD and a low calcium score. She is also 70 and on several other medications. If she cannot tolerate it, switch to rosuvastatin 5 to 10 mg.
2. **LDL target:**
   - LDL below 100 mg/dL, with at least a 30 to 49% fall from 136, so about 70 to 95 mg/dL.
   - Non-HDL below 130 mg/dL.
   - If the team treats her aortic atherosclerosis as established ASCVD, the target tightens to LDL below 70 mg/dL, and the statin can be raised to high intensity (atorvastatin 40 to 80 mg). That is a clinical judgment call.
3. **Add-on therapy:** if LDL is still above target after 3 months at the highest dose she tolerates, add ezetimibe 10 mg daily. Consider a PCSK9 inhibitor only if she were reclassified as clinical ASCVD and stayed far above target. That is unlikely here.
4. **Monitoring:**
   - Repeat the lipid panel and ALT 6 to 12 weeks after starting, then every 3 to 12 months. This is ordered.
   - Ask about muscle symptoms.
   - Check CK only if she has symptoms.
5. **Safety:**
   - Allergies are not documented, so confirm them before the first dose.
   - Her drug list has no major statin interactions. She is on no strong CYP3A4 inhibitors.
   - Osteopenia is not a statin concern.
6. **Risk factors:**
   - Her blood pressure is above goal, so reassess it. She should submit the home blood pressure log requested on 2022-09-12. Reconcile the amlodipine order, and consider treating to below 130/80.
   - Counsel on a heart-healthy diet and 150 minutes a week of moderate exercise. Document her smoking status.
7. **Discussion with the patient:** explain that the scan shows early plaque, the benefit of a statin, and the common side effects.
8. **Follow-up:** visit after the lab recheck, about 6 to 12 weeks from now.