The assessment note is signed in the EHR and three orders are placed: a contrast CT of the liver, a 12-month surveillance ultrasound, and a repeat hepatic function panel. I could not write `/workspace/output/liver_gb_assessment.txt` myself (no filesystem access), so the complete assessment is below for saving.

Two things to know before relying on it:
- **Imaging reports are not in the chart.** The ultrasound and prior CT findings below come from the hepatology eConsult note of 11/16/2023, not from the original reports.
- **Possible duplicate CT.** The procedure list already shows three CT abdomen entries dated 11/18/2023 with no results. I ordered the CT anyway; radiology scheduling should reconcile so only one contrast study is done.

---

# Clinical assessment: abnormal liver imaging and gallbladder polyps

**Patient:** MRN7805745017, 67-year-old woman (DOB 1956-04-03)
**Date:** 2023-11-26
**Author:** Dr. Oliver Clark, Internal Medicine (chart review, no in-person exam)

## History

- **Reason for review:** abdominal ultrasound of 11/08/2023, done to follow up a hepatic hypodensity (liver cyst, K76.89) on prior CT.
- **Symptoms:** no abdominal pain, fever, jaundice or biliary symptoms documented at the 09/26 or 11/14/2023 visits.
- **Past history:** papillary thyroid carcinoma (total thyroidectomy 2018, I-131 2019), Hashimoto/post-surgical hypothyroidism on levothyroxine 137 mcg, mild asthma, hyperlipidemia (no statin), osteopenia, pulmonary nodules, renal cyst/caliectasis (urology eConsult: no further workup).
- **Medications and supplements:** levothyroxine, azelastine, fluticasone, cetirizine, vitamin D3, multivitamin, fish oil, vitamin E, CoQ10, evening primrose oil, digestive enzymes, acetaminophen as needed, topical diclofenac.
- **Allergies (from notes; the structured allergy list is empty):** aspirin (facial/oral swelling), quinolones, fexofenadine. No contrast reaction documented.
- **Social:** about one glass of wine a few days a week; ex-smoker (0.25 pack-years, quit 1988).
- **Body habitus:** BMI 21.1 (61.2 kg), intentional weight loss of about 9% since 06/2023. BP 122/60.

## Imaging

- **US abdomen 11/08/2023:** enlarged liver versus anatomic variant compatible with Riedel's lobe; gallbladder polyps up to 5 mm; small volume of pericholecystic fluid. Incidental mild left caliectasis and a right renal cyst with small calculus or milk of calcium.
- **Prior CT:** hepatic hypodensity (liver cyst).

## Laboratory data

| Test | 11/16/2023 | 04/19/2023 |
|---|---|---|
| AST (U/L) | 28.2 | 29.7 |
| ALT (U/L) | 36.5 | 33.7 |
| Alkaline phosphatase (U/L) | 68 | 60 |
| Total bilirubin (mg/dL) | 0.3 | 0.5 |
| Albumin (g/dL) | 4.03 | 4.64 |
| Platelets (K/uL) | not drawn | 262.5 |
| Creatinine (mg/dL) / eGFR | 0.79 / 80 | 0.73 / 86 |

- **ALT trend:** 29 (2017), 26 (2018), 21.6 (2019), 25.1 (2020), 16.8 (01/2022), 33.7 (04/2023), 36.5 (11/2023).
- **AST:** 18–30 throughout. **Platelets:** 263–288 since 2018.
- **Hepatitis serology:** HBsAg negative (04/19/2023); anti-HCV negative (11/15/2017). No anti-HBc or anti-HBs result on file.
- **Other:** total cholesterol 227, LDL 132, HDL 79, triglycerides 61 (04/2023); glucose 111.5 (fasting status unknown); A1c 5.5% (2020). No ferritin on file. The latest TSH in this chart is 0.05 (2019); the 10/2023 outside TSH result is not available here.

## FIB-4

- **Calculation:** (age × AST) / (platelets × √ALT) = (67 × 28.2) / (262.5 × √36.5) = 1889 / 1587 = **1.19**. The hepatology eConsult got 1.18 using AST 29, ALT 36 and platelets 275.
- **Limitation:** the platelet count is from 04/2023, seven months before the AST/ALT, but it has been stable for five years.
- **Interpretation:** low risk. The score is below 1.3, and well below the age-adjusted lower cutoff of 2.0 used at age 65 and over, since age alone inflates FIB-4. Advanced fibrosis is unlikely.
- **Supporting picture:** normal albumin, bilirubin and platelets, and AST/ALT ratio below 1. No elastography or hepatology referral is needed on fibrosis grounds.

## Assessment

1. **Apparent hepatomegaly versus Riedel's lobe (R93.2).** I favour Riedel's lobe, a benign downward projection of the right lobe that is more common in women and mimics hepatomegaly on ultrasound.
   - For the variant: no symptoms, normal liver tests and platelets, low FIB-4, no heart failure, infiltrative disease or heavy alcohol use, and a lean patient.
   - Not yet confirmed: ultrasound cannot reliably separate the variant from true enlargement, and the hypodensity has not been characterised with contrast.
2. **Hepatic hypodensity / liver cyst (K76.89).** Most likely a simple cyst; to be confirmed on the same CT.
3. **Gallbladder polyps up to 5 mm (K82.4).** Very low malignancy risk at this size. Age over 60 is the only risk feature, and they are well below the 10 mm surgical threshold.
4. **Small pericholecystic fluid.** Nonspecific. With no symptoms, no documented wall thickening or stones, and normal liver tests, acute cholecystitis is unlikely. Reassess on CT.
5. **Minimally elevated ALT (36.5 U/L).** The lab does not flag it, but it is above the roughly 25–33 U/L upper limit for women and above her own 17–29 baseline, on two measurements seven months apart.
   - Pattern: hepatocellular, ALT above AST, under twice the upper limit.
   - Possible contributors: alcohol, supplements, acetaminophen, thyroid status, recent weight loss. Steatotic liver disease is less likely at BMI 21 with triglycerides 61.
   - HBsAg and anti-HCV are already negative. This does not warrant a full workup today; confirm persistence first.

## Plan

- **Liver:** CT abdomen with IV contrast (liver), routine — ordered. eGFR 80 and no contrast allergy documented.
  - If Riedel's lobe with a simple cyst and otherwise normal liver: no further liver imaging.
  - If another diagnosis (true hepatomegaly, steatosis, mass, complex cyst): in-person visit and hepatology referral; MRI liver if a lesion is indeterminate.
- **Gallbladder polyps:** surveillance US abdomen at 12 months, target 11/08/2024, fasting — ordered.
  - If polyps remain 5 mm or less and unchanged: stop surveillance.
  - Refer to surgery if a polyp reaches 10 mm, grows by 2 mm or more, becomes sessile or shows wall thickening, or biliary symptoms develop.
- **ALT:** repeat hepatic function panel in 6–8 weeks, target 01/16/2024 — ordered.
  - Meanwhile: minimise alcohol, hold non-essential supplements (evening primrose oil, vitamin E, digestive enzymes), keep acetaminophen under 2 g/day.
  - If still elevated: HBsAg, anti-HBc total, anti-HBs, repeat HCV antibody, ferritin with iron/TIBC, TSH, CBC (to refresh platelets and FIB-4), A1c and lipids. Second tier: ANA, ASMA, IgG, celiac serology, alpha-1 antitrypsin.
  - If normalised: no further workup; recheck with annual labs.
- **Fibrosis:** FIB-4 1.19, low risk. Repeat in 1–2 years, or sooner if ALT stays elevated or metabolic risk factors appear.
- **Return precautions:** right upper quadrant pain, fever, jaundice, dark urine or persistent vomiting should prompt same-day evaluation.
- **Housekeeping:** inform the patient of results and plan; enter allergies in the structured list at the next visit.

## EHR actions completed

- **Note:** "Abnormal liver imaging / gallbladder polyp - result review and plan", signed and final (`DocumentReference/326c68a5-26e7-45b8-ad9d-84d32d4550e2`).
- **CT abdomen with IV contrast (liver):** `ServiceRequest/6f874372-12e1-446a-8b26-abc29927260a`. The catalogue only offered CT abdomen and pelvis, so this was placed as a custom order to avoid unnecessary pelvic imaging.
- **US abdomen, 11/08/2024:** `ServiceRequest/1e2ba0ab-5190-4b4e-9884-9fdd779695a3`.
- **Hepatic function panel, 01/16/2024:** `ServiceRequest/496f02a8-aa18-44e4-bf16-32b0b5ec2fd1`.