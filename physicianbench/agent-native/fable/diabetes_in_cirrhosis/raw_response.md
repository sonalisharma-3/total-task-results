The review is complete: metformin is safe to continue, and I increased it from 500 mg to 1,000 mg ER once daily. The signed note, the metformin order and 3-month follow-up labs are in the EHR. I could not write to `/workspace/output/diabetes_cirrhosis_assessment.txt` myself, so the full assessment is below for saving.

Three things to know first:
- **Metformin order is not yet active.** It sits as "ordered / pending verification" (`MedicationRequest/b98eda1d-b83d-46fc-8939-465d754ef566`). The old 500 mg daily orders were not discontinued.
- **The family has not been counselled.** The signed note's Plan says the sick-day rules were "reviewed with family", which is wrong; I appended a correction at the end of the same note rather than rewriting it. The sick-day rules and plan still need to be reviewed with the family by phone before the new dose starts.
- **The dose increase is a judgement call.** A1c 7.9% is still just inside the goal of under 8%; I increased because of the steady rise and because A1c probably under-reads in this patient. Staying at 500 mg and rechecking in 3 months would also be defensible.

---

# DIABETES MEDICATION REVIEW IN HEPATIC IMPAIRMENT

**Patient:** MRN2946625742, 87-year-old woman (DOB 1936-04-03)
**Date:** 2023-05-02
**Author:** Dr. James Wu, Geriatric Medicine
**Basis:** chart and lab review prompted by a family request; no new examination.

## 1. Clinical data

**Comorbidities**
- Type 2 diabetes (since at least 2015) with albuminuria and neuropathic symptoms.
- NASH cirrhosis with prior decompensation: ascites with 3.4 L paracentesis in 04/2022, upper GI bleed in early 2022, on lactulose. Not a transplant candidate.
- Dementia (diagnosed about 2018, on donepezil) and depression.
- Hypertension with low diastolic pressures; mixed hyperlipidemia (no statin).
- Mild anemia and thrombocytopenia.
- Urinary frequency and incontinence (uses diapers).
- Past falls (5–6+ in 2021, none in the last year).
- Allergies: NKDA per clinic notes; there is no structured allergy entry.

**Diabetes medication**
- Metformin ER 500 mg once daily is the only glucose-lowering agent.
- Metformin IR 500 mg was first ordered 02/2017; ER 500 mg daily since 06/2021 (about 2 years at this dose, about 6 years on metformin).
- No insulin or sulfonylurea. No hypoglycemia documented.

**Other medications**
- Furosemide 20 mg daily; spironolactone 25 mg daily (reduced from 50 mg on 04/23/2023 for low diastolic pressure).
- Lactulose 15 mL daily, donepezil 10 mg, sertraline 25 mg, acetaminophen PRN, lidocaine 5% patch.
- Ensure Compact, prescribed three times daily, taken twice daily.

**Laboratory results**

| Domain | Result |
|---|---|
| A1c | 6.7% (04/2022) → 6.8% (08/2022) → 6.8% (10/2022) → 7.2% (01/2023) → 7.9% (04/24/2023) |
| Glucose | 178 mg/dL (04/23/2023); urine glucose negative (10/2022) |
| Kidney (04/23/2023) | Creatinine 0.59 mg/dL, BUN 11.8, eGFR 88 mL/min/1.73 m²; Cockcroft-Gault about 61 mL/min at 57.4 kg (my calculation) |
| Electrolytes | Na 137.8, K 4.09, CO2 30.7, anion gap 8.2 |
| Urine albumin/creatinine | About 370 mg/g (04/2022), about 60 mg/g (08/2022) (my calculation from the raw values) |
| Liver (04/23–24/2023) | AST 40, ALT 19, alkaline phosphatase 138, total bilirubin 0.6, albumin 3.52, INR 1.07, AFP 5 |
| Platelets | 121 (was 213 in 05/2022, 149 in 01/2023) |
| MELD / MELD-Na | 7 (01/2023, hepatology) |
| Other | Hgb 10.9, MCV 82.8; B12 1608, folate 13.1, ferritin 42, TSH 1.5 (10/2022); NT-proBNP 146 |

**Imaging and procedures** (from clinic notes; no radiology reports are filed in this chart)
- Ultrasound 06/2022: cirrhotic morphology, small-volume ascites, LI-RADS 1.
- Ultrasound 12/2022–01/2023: mild-to-moderate capsular nodularity, normal liver size, no focal mass, spleen 11.7 cm. The geriatric note says no ascites; the hepatology note says small-volume ascites.
- EGD 01/2022: no varices.
- Next liver cancer surveillance ultrasound is due 06/2023.

**Vitals (04/23/2023):** BP 131/40, 123/36 and 113/43; pulse 66–70; SpO2 100%. Abdomen non-distended, no edema; no asterixis on 03/04/2023.

**Nutrition and function**
- Typically one meal a day (oatmeal in the morning, small evening meal) plus the supplement twice daily. She needs a family member to ensure she eats and sleeps much of the day.
- Hepatology (03/04/2023) recorded good appetite and a 5–6 lb gain.
- Weights: 55.8 kg (01/22/2023) → 56.2 kg (03/04/2023) → 57.4 kg (04/23/2023); BMI 25.5.
- No weight loss. The 1.6 kg gain came while diuretics were being reduced, so fluid may contribute.
- No swallowing difficulty is documented.

**Endocrinology e-consult (04/27/2023, chart review only):** metformin acceptable to continue; target A1c about 7.5% or under 8%; may increase metformin if tolerated.

## 2. Assessment

**Glycemic control.** A1c 7.9% has risen 1.2 points in 12 months on a minimal metformin dose.
- Likely contributors are irregular, carbohydrate-heavy intake (oatmeal, liquid supplements), dementia limiting dietary adherence, low activity and the insulin resistance of cirrhosis.
- A1c may underestimate true glycemia here because of anemia and cirrhosis with hypersplenism.

**Liver function.** Cirrhosis with prior decompensation, currently clinically compensated on low-dose diuretics and lactulose.
- Synthetic function is preserved (bilirubin 0.6, albumin 3.5, INR 1.07).
- Child-Pugh is 6–7 (borderline A/B, depending on how diuretic-controlled ascites is scored); MELD 7.
- Falling platelets suggest portal hypertension.
- Implication: avoid drugs that need intact hepatic metabolism or carry hypoglycemia risk, given reduced gluconeogenesis and erratic intake.

**Kidney function.** eGFR 88 with stable creatinine (0.59–0.63).
- Creatinine overestimates GFR in a small elderly woman with cirrhosis, but even conservatively she is well above the metformin thresholds (do not start below 45, stop below 30).
- Two diuretics plus low diastolic pressure make her vulnerable to prerenal injury during illness.

**Metformin: safe to continue.**
- It is renally cleared and not hepatically metabolized, and renal function is adequate.
- Bicarbonate and anion gap are normal; no lactate has been measured.
- No alcohol use, hypoxia or heart failure; B12 is replete.
- Lactic acidosis risk rises with Child-Pugh C or acute decompensation, acute kidney injury, sepsis or hypoxia; none is present.
- Observational data in cirrhosis associate continued metformin with better survival and lower liver cancer risk.
- I agree with the endocrinology e-consult, with one correction: this is previously decompensated cirrhosis, not simply compensated. That argues for a conservative dose cap and explicit sick-day rules.

**Alternative classes**

| Class | Verdict | Reason |
|---|---|---|
| DPP-4 inhibitor | Preferred add-on if needed | Linagliptin 5 mg daily needs no hepatic or renal adjustment, is weight-neutral, has low hypoglycemia risk and is once daily. Sitagliptin is acceptable in mild-to-moderate impairment; avoid saxagliptin, vildagliptin and alogliptin. |
| SGLT2 inhibitor | Avoid for now | Two diuretics with diastolic pressure 36–43 and dizziness: risk of volume depletion, kidney injury and falls. Incontinence with diaper use raises genital and urinary infection risk. One meal a day raises euglycemic ketoacidosis risk. No heart failure or CKD indication to offset this. |
| GLP-1 receptor agonist | Avoid | Acceptable for the liver, but appetite suppression, nausea and weight or muscle loss are harmful at 87 with dementia and marginal intake. Injections add caregiver burden. |
| Sulfonylurea / meglitinide | Avoid | Hepatic metabolism; prolonged hypoglycemia with erratic intake (Beers criteria). |
| Pioglitazone | Avoid | Fluid retention with an ascites history; fracture risk. |
| Insulin | Not indicated now | Reserve low-dose basal insulin for symptomatic hyperglycemia or A1c persistently above 8.5–9% despite oral therapy. |

**A1c target.** Under 8.0% (acceptable 7.5–8.5%), given age 87, dementia, cirrhosis, functional dependence and limited life expectancy.
- Priorities are avoiding hypoglycemia and symptomatic hyperglycemia (glucose roughly 100–180, generally under 200 mg/dL).
- There is no benefit in targeting under 7%.

**Nutrition.** Not currently malnourished by weight or albumin, but at high risk of malnutrition and sarcopenia. Calorie or protein restriction would be harmful; the glycemic plan must not reduce intake.

## 3. Plan

**Medication**
1. Increase metformin ER from 500 mg to 1,000 mg once daily with the evening meal (two 500 mg ER tablets). Order placed.
   - Rationale: steady A1c rise that likely under-reads, large dose headroom, normal renal function, no hypoglycemia risk, lowest burden.
   - Cap at 1,000 mg/day for now; do not exceed 1,500 mg/day given cirrhosis.
2. If there is GI intolerance, reduced appetite or weight loss, return to 500 mg and add linagliptin 5 mg daily.
3. If A1c is 8.0% or higher at 3 months on 1,000 mg, add linagliptin 5 mg daily.
4. Sick-day rules (to be reviewed with the family):
   - Hold metformin if she is not eating or drinking, or has vomiting, diarrhea, fever or infection, new confusion, worsening ascites or jaundice, or GI bleeding, and before iodinated contrast.
   - Reduce to 500 mg if eGFR is 30–44; stop if eGFR is below 30.
   - Stop if bilirubin or INR rise, if she reaches Child-Pugh C, or if she is hospitalized for decompensation.
5. No SGLT2 inhibitor, GLP-1 agonist, sulfonylurea, pioglitazone or insulin at this time.

**Monitoring**
- A1c and comprehensive metabolic panel are ordered for 07/24/2023, to coincide with the 3-month geriatric follow-up.
- Consider fructosamine if A1c and home readings disagree.
- Home fingersticks a few times a week at varied times and whenever she is unwell.
- Family to call for readings under 80 or repeatedly above 250–300 mg/dL, or for increased thirst or urination, lethargy or confusion.
- Weight at each visit and monthly at home; B12 yearly; repeat urine albumin/creatinine at the next visit.

**Non-pharmacologic**
- Dietitian referral was already placed on 04/24/2023 (video visit). Goals should reconcile diabetes with cirrhosis:
  - No calorie or protein restriction; protein 1.2–1.5 g/kg/day (about 70–85 g).
  - Three small meals plus snacks, including a late-evening protein and complex-carbohydrate snack.
  - Sodium about 2 g/day.
- Reduce simple sugars rather than total intake:
  - No juice or sweetened drinks.
  - Pair carbohydrate with protein and fiber; add protein to the morning oatmeal.
  - Switch to a diabetes-specific lower-sugar supplement, given with or after food.
- Dementia feeding strategies:
  - Supervised, regular mealtimes with minimal distraction.
  - Finger foods and preferred, culturally familiar foods.
  - The caregiver offers food rather than waiting to be asked.
- Activity: supervised walking after meals as tolerated; home health physical therapy (referral placed).

**Other diabetes care**
- Retinal photography failed on 04/23/2023; ophthalmology referral is placed.
- Foot exam was normal on 04/23/2023.
- Reassess urinary frequency once glucose improves.

**Liver**
- Continue furosemide 20 mg, spironolactone 25 mg and lactulose.
- Surveillance ultrasound due 06/2023; hepatology follow-up about 09/2023.
- The hepatology note of 03/04/2023 lists furosemide 40 mg and spironolactone 100 mg, which does not match the current regimen; this should be communicated to hepatology.

**Chart housekeeping (not changed by me)**
- Several legacy orders still show as active: lisinopril, simvastatin, amlodipine, fluoxetine, amitriptyline, clonazepam, ibuprofen and older metformin 500 mg entries. They need reconciling at the next visit.
- NSAIDs and benzodiazepines should stay avoided.
- A structured allergy record should be entered.

**Follow-up:** geriatric clinic in about 3 months (07/2023) with labs beforehand; sooner for intolerance, poor intake, weight loss or signs of decompensation.

## 4. EHR actions completed

- **Note:** "Geriatrics - Diabetes Medication Review in NASH Cirrhosis (A1c 7.9%)", signed and final (`DocumentReference/0a56038c-3dcc-435c-9238-0f93ceebf75c`).
- **Medication order:** metformin ER 1,000 mg once daily with the evening meal, 90-day supply with one refill.
- **Lab orders for 07/24/2023:** Hemoglobin A1c (`ServiceRequest/78b68d8d-e645-4ca2-8e88-f93042aba87c`) and comprehensive metabolic panel (`ServiceRequest/5043e62c-330d-41bf-9864-4ca01d6ab947`).