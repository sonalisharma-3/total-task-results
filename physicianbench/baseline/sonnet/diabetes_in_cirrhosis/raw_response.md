I reviewed the chart and signed a progress note in the EHR. I did not place a medication order because no dose change is warranted.

# Diabetes medication review in cirrhosis: MRN2946625742

**Signed:** 2023-05-02 00:34, Dr. James Wu (dr-james-wu), geriatrics.

I could not write to `/workspace/output/diabetes_cirrhosis_assessment.txt`, as I had no filesystem tools. Per your instructions, this response is the deliverable.

## Data retrieved
- **Patient:** 90-year-old woman by DOB (1936-04-03). The clinical notes say 87, and I did not resolve the discrepancy. The allergy field is blank, but the 04-23 note says no known drug allergies.
- **Comorbidities:**
  - Non-alcoholic cirrhosis (K74.60) with ascites and edema; a hospital admission on 04/15/2022 included a 3.4 L paracentesis.
  - Hepatic steatosis and thrombocytopenia.
  - Type 2 diabetes with microalbuminuria and neuropathy.
  - Dementia, depression, hypertension and mixed hyperlipidemia.
  - Prior GI bleed in 01/2022.
  - Hepatology says she is not a transplant candidate.
- **Diabetes medication:** metformin XR 500 mg once daily. The chart does not give a start date; she has had type 2 diabetes since 2015. No sulfonylurea, insulin, SGLT2 inhibitor, DPP-4 inhibitor or GLP-1 agonist is on her list. The medication list also contains many duplicate and conflicting entries (spironolactone 25/50/100 mg, furosemide 20/40 mg, fluoxetine alongside sertraline). It needs reconciliation.
- **Glycemic markers:**

| Marker | Result |
|---|---|
| A1c | 6.7 → 6.8 → 7.2% (01/22/2023) → **7.9%** (04/24/2023) |
| Random glucose | 177.8 mg/dL on 04/23 (142.3 on 01/22) |

- **Liver tests (04/23):**

| Test | Result |
|---|---|
| AST | 40.4 U/L (upper limit of normal) |
| ALT | 19.1 U/L |
| Total bilirubin | 0.6 mg/dL |
| Albumin | 3.52 g/dL |
| INR | 1.07 |
| Platelets | 120.8 K/uL |

  Alkaline phosphatase is described as mildly elevated in the notes, but I did not retrieve the value.
- **Kidney function and electrolytes (04/23):**

| Test | Result |
|---|---|
| Creatinine | 0.59 mg/dL |
| eGFR | 88 mL/min/1.73 m² |
| K | 4.09 mmol/L |
| Na | 137.8 mmol/L |

  The creatinine is likely low from sarcopenia, so the eGFR may overestimate her true clearance.
- **Imaging:** I took these from the clinic note text and did not open the PACS reports.
  - Ultrasound 06/2022: LI-RADS 1, cirrhotic morphology, small ascites.
  - Ultrasound 01/2023: mild to moderate capsular nodularity, normal liver size, no mass.
  - The 6-month surveillance ultrasound is overdue.
- **Nutrition and weight:**
  - Weight is 55.8 kg (01/22), 56.2 kg (03/04) and 57.4 kg (04/23). BMI is 25.6. The weight is stable to slightly up, possibly from fluid.
  - She eats about one meal a day and needs family help to eat. She takes a lactose-free supplement twice daily instead of the prescribed three times.
  - The AI retinal photograph failed because she could not stay still.
- **Other notes:**
  - Diastolic BP is 36–43 with dizziness, and her diuretics were reduced.
  - She has urinary frequency and uses diapers.
  - The dietitian referral and the endocrinology e-consult were placed 04/24.
  - Endocrinology replied 04/27 that the cirrhosis is compensated, metformin XR 500 mg can continue, and an A1c goal of about 7.5% or under 8% is reasonable.

## Assessment
1. **Hepatic status:** compensated cirrhosis, roughly Child-Pugh A–B (6–7 points).
   - Bilirubin, albumin and INR are normal.
   - The ascites is controlled on diuretics.
   - Lactulose use suggests prior encephalopathy, which I did not confirm in the chart.
   - The thrombocytopenia fits portal hypertension.
2. **Metformin safety:** it can be continued.
   - Metformin is not hepatically metabolized, and the 500 mg dose is low.
   - Her eGFR is 88, she does not drink alcohol, and she has no hypoxia or sepsis.
   - The lactic acidosis risk is low now. It rises with decompensation, kidney injury, dehydration, sepsis, or an eGFR below 30.
   - This is a moderate-risk setting because of the diuretics and low blood pressure, so sick-day rules matter.
3. **Glycemic status:** an A1c of 7.9% is acceptable for her.
   - She is frail, has dementia and cirrhosis, and eats erratically.
   - A1c may be unreliable here, because anemia, cirrhosis and thrombocytopenia can all distort it. The rise from 7.2 to 7.9% could be partly real and partly artifact.
4. **Alternative classes:**
   - **Sulfonylureas and insulin:** avoid. Hypoglycemia risk is high with erratic intake and impaired gluconeogenesis.
   - **SGLT2 inhibitors:** avoid or use with great caution. She is on diuretics with low diastolic pressure, and she has urinary frequency, incontinence, and UTI risk. Poor oral intake adds to the volume-depletion concern.
   - **GLP-1 receptor agonists:** avoid. They suppress appetite, cause nausea and weight loss, and she already has poor intake.
   - **Pioglitazone:** avoid, because it causes fluid retention and she has ascites.
   - **DPP-4 inhibitors:** the preferred add-on if needed. Linagliptin 5 mg daily needs no hepatic or renal adjustment and carries low hypoglycemia risk.

## Management plan
1. **Metformin:** continue XR 500 mg daily with the evening meal. No dose change now, so no order was placed.
2. **If A1c exceeds 8.5% on repeat:** either raise metformin to 1000 mg daily, provided eGFR is above 45 and the cirrhosis stays compensated, or add linagliptin 5 mg daily. Because her creatinine understates kidney risk, I would lean toward linagliptin.
3. **Sick-day rules:** hold metformin during vomiting, diarrhea, poor intake or dehydration, before iodinated contrast, and with any hepatic decompensation or kidney injury.
4. **A1c target:** under 8.0%, with an acceptable range up to 8.5%. Avoiding hypoglycemia matters more than tight control. If A1c and glucose readings disagree, check fructosamine.
5. **Non-drug measures:**
   - Do not restrict carbohydrates, because her intake is already inadequate.
   - Give regular, consistent family-assisted meals and avoid sugary drinks.
   - Continue the lactose-free supplement, aiming for the prescribed three times daily, and add a late-evening snack for cirrhosis.
   - Encourage light activity as tolerated.
   - The dietitian video visit is already referred.
6. **Monitoring:**
   - Repeat A1c and a comprehensive metabolic panel in about 3 months (A1c due around 07/23/2023).
   - Check vitamin B12, since she has neuropathy and takes metformin.
   - Check glucose a few times a week. The family should call for readings above 300 or below 70.
7. **Other items:**
   - Arrange the overdue liver ultrasound and AFP for hepatocellular carcinoma surveillance.
   - Refer to ophthalmology for a dilated eye exam, since the AI photo failed.
   - Reconcile the duplicate medication entries.
   - Talk with the family about goals of care and an advance directive, since none is on file.

**Family guidance:** the diet difficulty is expected with dementia and does not require stronger drugs. The goal is to keep her eating and safe, not to push her sugar low.