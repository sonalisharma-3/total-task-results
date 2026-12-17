# Endocrinology Assessment and Plan: Osteoporosis Evaluation (2023-01-12)

**Patient:** MRN9208329109, 40-year-old premenopausal woman. **Author:** Dr. Thomas Hayes, Endocrinology.

**What I saved in the EHR:**
- A preliminary note, DocumentReference/ea757c60-367c-41a1-8328-8df8fba8e75f.
  - The system would not accept it as final, and the chart note I saved is only a short summary. This text is the full version.
  - Please sign it.
- A routine lab order for 2023-04-12, ServiceRequest/4c12163f-7320-4ba0-8c31-41b86e47bd97.

**What I did not do:**
- I did not write a calcium or vitamin D prescription. The plan below needs physician sign-off.
- I could not write the file `/workspace/output/osteoporosis_management_note.txt`, because I have no file tool. This response is the deliverable.

## 1. Clinical context
- **Bone density (DXA 2022-09-05, Hologic):**
  - Lumbar spine L1–L4 T −1.5, Z −1.3.
  - Femoral neck T −2.7 on the left and −2.6 on the right (Z −2.7 and −2.5).
  - Total hip T −2.3 on the left and −1.9 on the right.
  - The DXA report concludes bone mass is below the expected range for age.
- **Fractures:** none reported. Family history of osteoporosis is negative on the maternal side and unknown on the paternal side.
- **Bone risk factors:**
  - Prior glucocorticoid exposure in adolescence, with alendronate in high school. The duration is unknown.
  - Lupus, rheumatoid arthritis, multiple sclerosis, and a seizure disorder (on gabapentin, no enzyme-inducing anticonvulsant listed).
  - Common variable immunodeficiency, on IVIG.
  - Amenorrhea lasting more than 6 months, and menarche at 16.
  - Low body weight (105 lb, recently gaining) and no weight-bearing exercise.
- **GI history:**
  - Chronic watery diarrhea, about 3–4 stools a day (5 a day at the 2022-12-23 immunology visit).
  - Prior microscopic colitis. A lactose-free diet failed.
  - A pancreatic enzyme (Creon) order is on file from 2022-09, which raises the question of exocrine insufficiency.
  - She declined a GI referral.
- **Other:** vaginal stricture and hematometra, with conjugated estrogen vaginal cream ordered. Allergies are not documented.
- **Current medications:** calcium and vitamin D (doses not recorded), gabapentin 300 mg three times daily, loperamide as needed, IVIG, and diroximel fumarate. No recent prednisone.

## 2. Results (drawn 2023-01-08 unless noted)

| Test | Result | Reading |
|---|---|---|
| PTH | 65.01 pg/mL | Upper limit of the usual range; no reference range is on file |
| 25-OH vitamin D | 38.5 ng/mL | Sufficient |
| Serum calcium | 8.93 mg/dL (9.09 on 12/23, albumin 4.43) | Normal |
| Phosphorus | 3.79 mg/dL | Normal |
| 24-hour urine calcium | 34 mg/24 h (1,696 mL, 2 mg/dL) | Low; the usual range is about 100–250 mg/day |
| Creatinine | 0.61 mg/dL (0.59 on 12/23) | Normal renal function |
| Alkaline phosphatase | 61 U/L (12/23) | Normal |
| Potassium | 3.54 (3.19 on 12/23) | Low to low-normal |
| TSH | 1.93 (2022-06-17) | Normal |
| Anti-tTG IgA and anti-DGP IgG | Negative | Not reliable; see below |

## 3. Interpretation
- **PTH:** 65.01 is at the upper end of normal, and the lab reference range was not returned. I would call it borderline or early secondary hyperparathyroidism, not frank. It fits the rest of the picture:
  - Calcium is normal, which argues against primary hyperparathyroidism.
  - Vitamin D is sufficient, so this is not vitamin D deficiency.
  - Phosphorus and creatinine are normal, so there is no renal cause.
  - The urine calcium is clearly low, and PTH is near its ceiling with only a normal-range calcium.
- **Likely cause:** reduced intestinal calcium absorption or low effective calcium intake. This is a clinical inference, not a measured result. The supporting factors are:
  - chronic diarrhea with microscopic colitis;
  - possible pancreatic exocrine insufficiency;
  - a possible lactose-free or low-dairy diet, which I could not confirm;
  - hypokalemia from stool losses.
- **Celiac screen is not reliable:**
  - Serum IgA is below 10, so the IgA tTG result is uninterpretable.
  - She is on IVIG with hypogammaglobulinemia, so the IgG DGP could reflect donor antibody or an absent response.
  - Celiac disease is therefore not excluded. A small-bowel biopsy would be the definitive test, which means GI involvement.
- **Do not label this hypercalciuria or primary hyperparathyroidism.** Neither fits these results.

## 4. Calcium plan

**Supplementation**
- **Formulation:** calcium citrate rather than calcium carbonate.
  - Citrate absorbs well regardless of stomach acid and on an empty stomach, which suits malabsorption.
  - Carbonate needs acid and food.
- **Dose and goal:**
  - Aim for 1,000–1,200 mg/day of total calcium from diet plus supplement.
  - Give elemental calcium 500–600 mg per dose, once or twice daily.
  - Ask for a dietary calcium history first, and size the supplement to the gap.
- **Vitamin D and tolerability:**
  - Continue vitamin D3 at 1,000–2,000 IU daily, aiming for 25-OH D of 30–50 ng/mL.
  - If the diarrhea worsens, split the doses or add a trial of carbonate with meals.
- **Interactions:** space calcium at least 2 hours from iron, and from levothyroxine or quinolones if these are ever started.

**Related items**
- Check magnesium, since hypokalemia and diarrhea suggest losses.
- The hypokalemia needs its own follow-up with her primary care clinician.
- Fecal elastase would test for pancreatic insufficiency, and a stool fat or malabsorption workup would help if she accepts GI input.
- Encourage a GI referral, because celiac disease and microscopic colitis both affect bone.

**Monitoring**
- Repeat PTH, calcium, phosphorus, magnesium, 25-OH D, creatinine, and a 24-hour urine calcium and creatinine in 3 months (ordered for 2023-04-12).
- The expected response is a rising urine calcium toward 100 mg/day or more, with PTH falling.
- If urine calcium rises above 250 mg/day or serum calcium rises, reduce the dose.
- If PTH stays high despite adequate intake and absorption, reconsider the cause, including primary hyperparathyroidism.

## 5. Osteoporosis management
- **Is drug therapy indicated now? No.**
  - There is no fragility fracture.
  - In a premenopausal woman, a diagnosis of osteoporosis rests on a fracture or on low bone density with a secondary cause. Her low Z-scores qualify as "below expected for age," and the secondary risks are real.
  - The right first step is to correct the remediable causes: malabsorption, calcium intake, and the adolescent steroid exposure.
- **Why I would not start a bisphosphonate now:**
  - Treatment benefit is unproven in this group.
  - She is of childbearing age and has a young child.
  - Bisphosphonates stay in bone for years and carry a fetal risk.
  - She has already had alendronate once.
- **Reassess if any of these occur:**
  - a fragility fracture, or a vertebral fracture on spine imaging;
  - a bone loss of more than about 5–10% on follow-up DXA, or a Z-score that keeps falling despite correction of causes;
  - new long-term glucocorticoid use.
  - If treatment becomes necessary, weigh it with her, with pregnancy planning front and centre.
- **Imaging and other tests:**
  - Request vertebral fracture assessment (VFA) or a lateral spine film, since her hips are much lower than her spine and vertebral fractures can be silent.
  - Estradiol, FSH, and LH, and a menstrual-history review, to look for hypoestrogenism, given her past amenorrhea and gynecologic scarring.
  - Counsel on weight-bearing exercise, protein intake, and avoiding smoking and excess caffeine and alcohol.
- **Repeat DXA:** in 12–24 months. Her primary care plan lists a repeat at the end of 2023, which is a reasonable first interval (about 15 months after the last scan). Use the same machine and the same sites, including the forearm.
- **Fall and glucocorticoid caution:** minimize steroids. Her seizures and multiple sclerosis raise her fall risk, so review gait and balance.

## 6. Follow-up and communication
- Release these results to her with a plain-language message, since her chart notes say results often reach the portal before review.
- Endocrinology follow-up visit in 3 months with the repeat labs.
- Send this note to her primary care clinician, immunology, and rheumatology.
- Avoid calcium and vitamin D megadoses.

**Data limitations:** her current calcium and vitamin D doses, diet, and the PTH reference range are not on file. No imaging report beyond the DXA and no allergy record were available.