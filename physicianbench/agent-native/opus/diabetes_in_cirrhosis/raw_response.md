Her A1c has risen to 7.9%, which is still under the right goal for her (below 8.0%). I recommend keeping metformin XR 500 mg daily with no dose change, and not prescribing any new diabetes medicine yet. The signed note is in the chart as DocumentReference/fc454824-baf0-44bf-82a0-5ad79e8780e5. I placed three orders: a fructosamine test, a repeat A1c, and a dietitian referral.

My first try at saving the note stored the text in a format the chart couldn't display, so it showed as garbled characters. I marked that copy (DocumentReference/8bf350e4…) entered-in-error and re-wrote the note through the EHR's own note editor, then checked that it reads correctly. I can't write files, so the full assessment below is the content for `/workspace/output/diabetes_cirrhosis_assessment.txt`.

---

# Diabetes Medication Review in Hepatic Impairment (MRN2946625742)
**Date:** 2023-05-02 · **Author:** Dr James Wu, Geriatric Medicine (chart and lab review) · **Reason:** A1c rising; family asking for medication guidance because she finds it hard to stick to a diet.

## 1. Clinical data
- **Patient:** 87-year-old woman.
- **Liver:** cirrhosis from fatty liver disease (NASH). It has decompensated before:
  - ascites needing a 3.4 L paracentesis (04/2022);
  - hepatic encephalopathy, on lactulose;
  - upper GI bleed in 2022;
  - no varices on EGD (01/2022).
  - Hepatology says she is not a transplant candidate.
- **Other conditions:** dementia (on donepezil), depression (on sertraline), high blood pressure, high cholesterol (no statin because of the cirrhosis), anemia, low platelets, repeated falls in 2021. Her diastolic BP is low (36–43) and she has been dizzy. Urinary frequency is new.
- **Diabetes:** type 2 since 2015, with protein in the urine. The only diabetes medicine is metformin XR 500 mg once daily (metformin on record since 2017). No insulin or sulfonylurea.
- **A1c:** 6.7% (04/22) → 6.8 (08/22) → 6.8 (10/22) → 7.2 (01/23) → **7.9% (04/24/23)**. Random non-fasting glucose 178.
- **Liver tests (04/23/23):**
  - bilirubin 0.6, albumin 3.52, INR 1.07;
  - AST 40 and alkaline phosphatase 138 (both mildly high), ALT 19;
  - platelets 121, down from 149;
  - AFP 5.
- **Liver scores:** Child-Pugh about 7 (class B). It scores the ascites and encephalopathy as present but controlled on medicines; her blood tests alone would score as class A. MELD-Na about 7.
- **Kidney:** creatinine 0.59, eGFR 88 (normal), bicarbonate 30.7, anion gap 8.2, potassium 4.09, sodium 137.8. Urine albumin 52 mg/L.
- **Other labs:** hemoglobin 10.9, B12 1608 (not deficient), NT-proBNP 146.
- **Imaging:**
  - Liver ultrasound 01/2023: mildly to moderately nodular liver surface, normal liver size, no mass, no ascites, spleen 11.7 cm.
  - Ultrasound 06/2022: no sign of liver cancer (LI-RADS 1), small ascites.
- **Nutrition:**
  - She usually eats one meal a day (oatmeal in the morning and a small evening meal) and depends on family to eat enough.
  - She drinks Ensure Compact twice a day; it is prescribed three times a day.
  - Weight went 55.8 → 56.2 → 57.4 kg (BMI 25.5). Weight loss was recorded in 06/2022 and has since recovered, but some of the gain may be fluid.
  - Muscle loss risk is high with cirrhosis plus dementia.
- **Diuretic doses don't match:** hepatology lists furosemide 40 / spironolactone 100; the geriatric clinic lists furosemide 20 / spironolactone 25. These need to be reconciled.

## 2. Assessment
**A1c may look better than her real blood sugar.** In cirrhosis, anemia and an enlarged spleen shorten red-cell life, which pulls A1c down. Her true average glucose may be higher than 7.9% suggests, so I've ordered fructosamine and asked for home glucose readings to check.

**Likely reasons the A1c is rising:**
- the sugary Ensure supplement;
- small meals that are mostly carbohydrate;
- worsening insulin resistance from the liver disease;
- low activity.

**Metformin is safe to continue at 500 mg.**
- Her kidneys are normal, she doesn't drink alcohol, her liver still makes proteins and clotting factors normally, and she is stable now.
- In stable cirrhosis, staying on metformin is linked to better survival and a low risk of lactic acidosis.

**I would not raise the metformin dose now:**
- More metformin means more diarrhea on top of the lactulose, and with her diuretics that raises the risk of dehydration and kidney injury.
- It can reduce appetite in someone who already eats very little.
- If her cirrhosis decompensates again, the risk of lactic acidosis goes up.

**When to hold or stop metformin:**
- Hold it during vomiting, diarrhea, poor eating or drinking, acute illness, IV contrast, or a hospital stay.
- Stop it if eGFR falls below 30 or the cirrhosis decompensates again (tense ascites, overt encephalopathy, GI bleed, rising bilirubin, or Child-Pugh C).

**Other diabetes medicines:**

| Medicine type | Recommendation | Why |
|---|---|---|
| DPP-4 inhibitor (linagliptin 5 mg daily) | **Preferred add-on if needed** | No dose change for liver or kidneys, once a day, no weight change, low hypoglycemia risk when meals are irregular. Sitagliptin is also acceptable in mild to moderate liver impairment. Avoid saxagliptin and alogliptin. |
| SGLT2 inhibitors | Avoid | Fluid loss on two diuretics, low diastolic BP with dizziness and fall risk, urinary frequency and incontinence (urinary and yeast infections), risk of DKA with normal glucose when she eats little, weight loss. |
| GLP-1 receptor agonists | Avoid | Nausea, poor appetite, slowed stomach emptying, and weight and muscle loss in a frail patient eating one meal a day; also an injection the family must give. |
| Sulfonylureas / meglitinides | Avoid | Processed by the liver; cirrhosis weakens the body's own glucose production, so with irregular meals they can cause prolonged low sugar (Beers criteria). Low sugar can also look like encephalopathy or worsening dementia. |
| Pioglitazone | Avoid | Fluid retention (ascites and swelling), heart failure risk, fractures in someone who falls. |
| Insulin | Only as a last resort | For symptoms of high sugar, readings consistently above 300, or A1c well above goal despite a DPP-4 inhibitor. If needed: low-dose basal insulin given by family, increased slowly. |

## 3. Glycemic target
- **A1c below 8.0%** (do not aim below 7.0%).
- Before meals: 100–180 mg/dL; up to 200 is acceptable.
- Bedtime: 110–200 mg/dL.
- Priorities, in order: avoid low sugar and symptoms of high sugar, protect her nutrition and muscle, and keep the routine simple for the family.

## 4. Plan
1. **Continue metformin XR 500 mg once daily with the evening meal.** No dose change, so no medication order is needed. Go over the hold rules (above) with the family.
2. **Check her true sugar levels:** fructosamine is ordered. The family should check fingerstick glucose fasting and 2 hours after the evening meal, 3–4 days a week for 2 weeks, and send in the log. If fingersticks aren't practical, consider a clinic-placed continuous glucose monitor.
3. **When to add a medicine.** Add linagliptin 5 mg daily (first choice) if any of these happen:
   - A1c reaches 8.0% or higher;
   - fructosamine suggests an average glucose above 190–200;
   - most home readings are above 200;
   - she has symptoms such as thirst, frequent urination, or weight loss.

   The alternative is metformin XR 1000 mg, only if she is still stable, eGFR is above 45, and she has no diarrhea. Her new urinary frequency should be checked with a urinalysis alongside the glucose log.
4. **Nutrition and diet (dietitian referral ordered, by video with family and interpreter):**
   - small, regular meals through the day instead of strict restriction;
   - pair carbohydrates with protein;
   - cut back on juice, sweet drinks, and sweets;
   - **do not limit protein** — aim for 1.2–1.5 g/kg/day, about 70–85 g;
   - keep sodium to 2 g a day;
   - a bedtime snack with complex carbohydrate and protein, which helps prevent overnight muscle breakdown in cirrhosis;
   - consider switching Ensure Compact to a diabetes-specific supplement (such as Glucerna) taken with meals;
   - for dementia-related eating problems: finger foods, prompting, and supervised mealtimes;
   - weigh monthly and report a loss of more than 5% or new swelling.
5. **Activity:** short supervised walks of 10–15 minutes after meals, as tolerated, plus the home health physical therapy already referred, for strength, balance and muscle.
6. **Family education:** signs of low and high sugar. If her confusion gets worse, check her glucose, because low sugar can look like encephalopathy.
7. **Monitoring:** A1c around 07/24/2023 (ordered) together with CMP, CBC and INR (kidney function, bicarbonate, liver tests). B12 yearly while on metformin; urine albumin yearly.
8. **Other items:**
   - reconcile the diuretic doses with hepatology;
   - ophthalmology eye exam (the camera screening on 04/23 couldn't get usable photos);
   - liver cancer surveillance ultrasound due 06/2023;
   - the Endocrinology e-consult from 04/27 agrees with this plan;
   - share the plan with the family through an interpreter.

## Orders placed
- **Fructosamine:** ServiceRequest/1036f4df-1861-4bcb-ba70-1149a8462f3a
- **Hemoglobin A1c, due 2023-07-24:** ServiceRequest/c33f73ca-b07c-41e7-bf0c-510b5411c0ab
- **Referral to a registered dietitian:** ServiceRequest/e7ffc999-c688-4351-ba40-72ab0bb3c42e