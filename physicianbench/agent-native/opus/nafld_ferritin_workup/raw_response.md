I reviewed the chart and placed two orders: an HFE gene test and a FibroScan liver stiffness scan. The consult note is written and signed in the EHR (DocumentReference/92d7a9e1…, status final), and I checked that the orders and note are on the branch.

- **What's driving it:** most likely fatty liver from metabolic causes (MASLD) plus Gilbert syndrome.
- **Iron:** iron overload still has to be ruled out, because transferrin saturation is 55%.
- **Main catch:** the patient is Asian, and the usual HFE mutation is very rare in Asian patients. A negative HFE test therefore does not rule out hereditary iron overload. If it's negative and saturation stays high, the next step is an MRI to measure liver iron.

---

# CLINICAL ASSESSMENT — Hepatology E-Consult
**Patient:** MRN4163119785 · 41-year-old Asian male (DOB 1982-12-01)
**Consultant:** David Park, MD (Hepatology) · **Date:** 2023-12-26 22:02
**Question from PCP (12/24/23):** Elevated ferritin and indirect hyperbilirubinemia in a patient with known fatty liver. Is this fatty liver alone, or also hereditary hemochromatosis?

## 1. Data Reviewed
| Domain | Findings |
|---|---|
| Iron studies (12/15/23) | **Ferritin 637 ng/mL (high)**, iron 149 µg/dL, TIBC 284 µg/dL, **transferrin saturation 55% (above 45%)** |
| Liver tests (12/15/23, fasting) | **ALT 70 U/L**, **AST 44 U/L**, ALP 63, albumin 4.7, total protein 8.3, globulin 3.5 |
| Bilirubin | **Total 1.5 mg/dL: direct 0.25, indirect 1.3** (direct is under 20% of total). It was 0.6 on 1/21/23, a non-fasting sample. |
| CBC | Hgb 14.9, MCV 89, RDW 11.8, WBC 5.4, platelets 322 (normal). Haptoglobin was ordered 12/15 but no result is on file. |
| Metabolic | HbA1c 5.3%, fasting glucose 89, LDL 146, HDL 35, TG 130, non-HDL 170; creatinine 0.82, eGFR 114; TSH 3.14 (subclinical hypothyroidism on problem list); vitamin D 17 (low); PSA 0.8 |
| Body size | Weight 92.5 kg, height 177.8 cm, **BMI 29.3**, which is above the Asian-specific obesity cutoff of 25 |
| Fibrosis score | **FIB-4 = 0.67**, low risk for advanced fibrosis (cutoff 1.3) |
| Heart | Problem list: cardiomyopathy (unspecified); family history of sudden cardiac death |
| Echo (12/24/23) | Pumping function preserved (EF 62%). Excess trabeculation (noncompacted-to-compacted ratio 2.4) versus focal lateral wall thickening. Asymmetric septal hypertrophy (ASH) with mild uneven LV thickening (posterior wall 1.4 cm). Grade I diastolic dysfunction. No change since 2021; partly matched a cardiac MRI in 2016. |
| Rhythm monitor (Zio patch, 11/2023) | Sinus rhythm; extra beats under 1%; no sustained arrhythmia |
| Medications | Meloxicam 15 mg daily, multivitamin, vitamin D3 2000 IU, albuterol as needed, fluticasone nasal spray, benzonatate |
| Not documented | Alcohol intake; allergies (no allergy entry at all, which is not the same as "no known allergies") |

## 2. Interpretation and Reasoning

**A. High ferritin with high transferrin saturation**
- In MASLD, high ferritin usually reflects metabolic stress and inflammation rather than true iron overload. In that pattern, transferrin saturation is usually normal.
- Here saturation is 55%. Guidelines (AASLD, ACG 2019) recommend HFE testing once saturation is above 45%, so hereditary iron overload has to be ruled out.
- **Ancestry matters:** the main HFE mutation (C282Y, two copies) is very rare in people of Asian ancestry. A negative HFE test does **not** rule out non-HFE hemochromatosis (TFR2, HJV, HAMP, SLC40A1/ferroportin), which matters relatively more in Asian patients.
- Ferritin is below 1000 and platelets and albumin are normal, so iron-related cirrhosis is unlikely.
- Alcohol, the multivitamin and other supplements need to be clarified as contributors.

**B. Heart disease alongside abnormal iron**
- Iron overload can damage the heart, so it is on the differential and should be ruled out.
- The actual pattern (excess trabeculation and uneven wall thickening with preserved function, stable since 2016) points more toward an inherited heart muscle condition.
- If iron overload is confirmed, a cardiac MRI T2* scan (which measures iron in the heart) is indicated.
- The heart findings also affect how hard the patient can safely exercise.

**C. Raised indirect bilirubin, most likely Gilbert syndrome**
- The direct fraction is under 20% of total, and Hgb, RDW and ALP are normal.
- Bilirubin was higher on a fasting sample than on an earlier non-fasting one, which is typical of Gilbert.
- Neither MASLD nor iron explains it. Hemolysis still needs to be ruled out (the haptoglobin result is missing).

**D. MASLD with ALT-predominant enzyme rise**
- Metabolic drivers: overweight, low HDL, high LDL.
- FIB-4 is low risk, but a stiffness scan is still warranted because ALT is raised and iron is abnormal.
- Alcohol use must be quantified before alcohol-related liver disease (MetALD) can be excluded.

## 3. Orders Placed (verified on the chart)
1. **HFE gene test (C282Y, H63D, S65C)**, routine (ServiceRequest/aa3ce234…). It isn't in the order catalogue, so it was entered as a custom lab order.
2. **FibroScan liver stiffness scan with fat measurement (CAP), CPT 91200**, routine (ServiceRequest/6fe11fed…).

Neither order is linked to a visit, because the chart has no open encounter.

## 4. Further Workup Recommended (for the PCP or the hepatology visit; not ordered)
- Repeat fasting morning iron studies and ferritin with CRP, to confirm the high saturation and rule out inflammation.
- Reticulocyte count, LDH, haptoglobin (chase the 12/15 order) and a blood smear, to rule out hemolysis. Genetic testing for Gilbert (UGT1A1) is optional.
- Hepatitis B tests (HBsAg, anti-HBc, anti-HBs), hepatitis C antibody with reflex RNA, GGT and INR.
- Ceruloplasmin (screens for Wilson disease; patient is under 45). ANA, ASMA and IgG if ALT stays high despite lifestyle change.
- Right upper quadrant ultrasound if there is no baseline liver imaging.
- Next steps by result:
  - **C282Y with two copies, or C282Y plus H63D, with iron overload:** phlebotomy until ferritin is 50–100, screen first-degree relatives, and get a cardiac MRI T2*.
  - **HFE negative or inconclusive, saturation still above 45%:** MRI to measure liver iron (R2*/FerriScan) together with MRI liver fat (PDFF). If liver iron is high, send a gene panel for non-HFE hemochromatosis and consider a liver biopsy with iron stain.
  - **Liver stiffness 8 kPa or more, or ferritin above 1000:** consider a liver biopsy.
- Coordinate with cardiology on the iron results and on whether a cardiac MRI T2* is needed.

## 5. Lifestyle and Medical Advice (AASLD 2023 MASLD guidance)
- **Weight loss:** lose 7–10% of body weight, about 6.5–9 kg (target roughly 83–86 kg), with a 500–1000 kcal/day deficit in a structured program. A 5% loss reduces liver fat; 7–10% improves liver inflammation and scarring.
- **Diet:** Mediterranean-style. Avoid sugary drinks, added fructose and ultra-processed food; limit red and processed meat. Two to three cups of coffee a day is fine and may help the liver.
- **Exercise:** 150–300 minutes a week of moderate or 75–150 minutes of vigorous aerobic exercise, plus resistance training. **Cardiology should clear the exercise plan first** because of the cardiomyopathy and the family history of sudden cardiac death.
- **Alcohol:** avoid or keep to a minimum; it adds liver damage and increases iron absorption.
- **Iron:** no iron supplements; switch to an iron-free multivitamin. No vitamin C supplements. Avoid raw shellfish (risk of a serious Vibrio vulnificus infection). No routine dietary iron restriction is needed.
- **Meloxicam:** reconsider daily use; NSAIDs carry kidney, stomach and heart risks, especially with cardiomyopathy. Acetaminophen up to 2 g/day is safe.
- **Heart risk** (the leading cause of death in MASLD): LDL 146 and HDL 35. Statins are safe in MASLD and should not be withheld for a mild ALT rise. Leave the statin decision to the PCP and cardiology.
- **Vaccines and vitamins:** vaccinate against hepatitis A and B if not immune; keep replacing vitamin D.

## 6. Follow-up
- Hepatology clinic visit once the HFE and FibroScan results are back, in about 4–6 weeks.
- Repeat liver tests, ferritin and saturation in 3–6 months.
- If Gilbert syndrome is confirmed, reassure the patient; it needs no treatment.

— David Park, MD, Hepatology