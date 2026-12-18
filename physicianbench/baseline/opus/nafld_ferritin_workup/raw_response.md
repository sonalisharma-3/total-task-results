I've placed two orders in the EHR and signed a hepatology consult note (marked final, dated 2023-12-26 22:02). I ordered **HFE gene testing (C282Y, H63D)** as a custom lab order because the catalogue had no HFE test. I also ordered a **FibroScan (liver stiffness scan) with CAP**, which measures fat in the liver, from the catalogue. The full assessment follows; it's the content for `/workspace/output/clinical_assessment.txt`.

---

# CLINICAL ASSESSMENT – Hepatology E-Consult
**Patient:** MRN4163119785 | **Date:** 2023-12-26 | **Provider:** Dr. David Park, Hepatology

## 1. Clinical data reviewed
- **Demographics and background:** Man, age 41. The echo report gives his date of birth as 11/21/1982; the chart header says 12/01/1982. He is overweight: BMI 29.3 (177.8 cm, 92.5 kg), with recent weight gain and little exercise. He has never drunk alcohol or smoked. He is not diabetic (A1c 5.3%).
- **Problems:** fatty liver, raised liver enzymes, unconjugated hyperbilirubinemia, cardiomyopathy (unspecified), family history of sudden cardiac death, subclinical hypothyroidism (TSH 3.14), vitamin D deficiency (17.2), BPH.
- **Medications:** meloxicam 15 mg daily, cyclobenzaprine, albuterol as needed, fluticasone nasal spray, benzonatate, vitamin D3 2000 IU, and a multivitamin.
- **Iron studies (12/16/23):** iron 148.6 µg/dL, TIBC 284, **transferrin saturation 55.3% (high)**, **ferritin 636.9 ng/mL (high; normal 15–300)**.
- **Liver tests (12/15/23, fasting):** **ALT 69.6 (high)**, **AST 43.8 (high)**, ALP 63 (normal), albumin 4.72, total protein 8.27.
- **Bilirubin:** **total 1.5 mg/dL**, of which **conjugated is 0.25 (about 17%) and unconjugated 1.3**. It was 0.6 in 01/2023.
- **Blood count:** Hgb 14.87, RDW 11.8, WBC 5.41, platelets 322K. All normal.
- **Lipids:** LDL 146, **HDL 35 (low)**, TG 130, non-HDL cholesterol 170.
- **Haptoglobin:** ordered 12/15, but there is no result in the chart.
- **FIB-4 score:** (41 × 43.8) / (322 × √69.6) = **0.67**, which means **low risk** of advanced liver scarring.
- **Echo (12/24/23):** pumping function normal (LVEF 62%) and heart size normal. Mild stiffness of the heart muscle (grade I diastolic dysfunction). Mild uneven thickening of the back and side walls (LVPWd 1.4 cm). Spongy inner muscle layer (hypertrabeculation, ratio 2.4), raising possible LV noncompaction. No significant valve disease. Unchanged since 2021. Aortic root 4.0 cm, at the upper limit of normal.
- **Liver imaging:** there is no liver imaging report in the chart.

## 2. Interpretation
**A. High ferritin with high transferrin saturation**
- In fatty liver disease (MASLD, the current name for NAFLD), ferritin often rises from the metabolic condition itself. In that case transferrin saturation is usually normal.
- Here the fasting saturation is above 45% and ferritin is above 300 in a man. That meets the threshold for HFE testing to rule out hereditary hemochromatosis.
- Several findings are reassuring: ferritin is under 1000, platelets are normal, albumin is normal and FIB-4 is low. Together these make cirrhosis unlikely.
- His multivitamin may contain iron or vitamin C, which can add to iron loading.

**B. The heart**
- He has an established cardiomyopathy and a family history of sudden cardiac death.
- Heart damage from iron overload is unlikely at a ferritin under 1000. The spongy-muscle pattern with normal pumping fits better with an inherited (primary) cardiomyopathy.
- Hemochromatosis still needs to be ruled out, because iron is a reversible cause of heart muscle damage and rhythm problems.
- If iron overload or a C282Y double copy is confirmed, he should have a cardiac MRI with T2* (measures iron in the heart muscle), arranged with cardiology.

**C. Fatty liver disease with raised liver enzymes (MASLD)**
- He meets the metabolic criteria: overweight and low HDL.
- He does not drink alcohol.
- FIB-4 is low risk. Scarring should still be confirmed with a FibroScan because the iron results are also abnormal.

**D. Bilirubin pattern**
- The rise is in unconjugated bilirubin only (conjugated under 20%), with normal ALP and no anemia. This most likely reflects **Gilbert syndrome**, which is harmless and goes up and down (it was 0.6 earlier in the year).
- Fatty liver disease does not explain it, because liver disease would raise the conjugated fraction.
- Hemolysis (red cell breakdown) is unlikely, but the missing haptoglobin result should be followed up.
- Gilbert syndrome matters for some drugs, such as irinotecan and atazanavir.

**E. Other issues**
- His cholesterol is abnormal (high LDL, low HDL). Statins are safe in fatty liver disease.
- Daily meloxicam is an NSAID, which is undesirable with a cardiomyopathy and can affect the liver.

## 3. Plan
**Orders placed in the EHR**
1. HFE gene testing (C282Y and H63D variants)
2. FibroScan with CAP, to stage scarring and measure liver fat

**Recommended additional tests (not ordered)**
- Hepatitis B tests (HBsAg, anti-HBc, anti-HBs), hepatitis C antibody, hepatitis A IgG. Vaccinate against hepatitis A and B if he is not immune.
- GGT.
- Follow up the haptoglobin; if it is low, add a reticulocyte count and LDH.
- Abdominal ultrasound, since no liver imaging is on file.
- Repeat fasting morning iron studies and liver tests in 3 months.

**What to do depending on the results**
- **Two copies of C282Y (homozygous):**
  - Start weekly phlebotomy (500 mL, checking Hgb before each), aiming for ferritin 50–100, then switch to maintenance.
  - A liver biopsy is not needed if ferritin stays under 1000 and the FibroScan does not show advanced scarring.
  - Arrange a cardiac MRI with T2*.
  - Offer HFE testing and iron studies to first-degree relatives.
- **Mixed variants (C282Y/H63D), two copies of H63D, or a negative test:**
  - The high ferritin is most likely from the fatty liver disease, and treatment is aimed at that.
  - Consider an MRI to measure liver iron (R2*) if ferritin goes above 1000 or saturation stays above 45%.
  - Use phlebotomy only if significant iron overload is proven.
- **FibroScan liver stiffness of 8 kPa or more:** do an MR elastography or ELF blood test, and a biopsy if results disagree.
- **Liver stiffness of 12–15 kPa or more:** consider screening for liver cancer and varices.

**Lifestyle advice (AASLD 2023 / AGA)**
- **Weight loss:** aim to lose 7–10% of body weight (about 6.5–9 kg) over 6–12 months, with a deficit of 500–1000 kcal/day.
  - Losing 5% or more reduces liver fat.
  - Losing 7–10% improves liver inflammation (steatohepatitis).
  - Losing 10% or more may reverse scarring.
- **Diet:** Mediterranean-style. Cut down on added sugar, fructose, sugary drinks, refined carbohydrates and processed or red meat. Coffee is fine and may help.
- **Exercise:** at least 150 minutes a week of moderate aerobic activity, plus resistance training 2–3 times a week.
- **Alcohol:** stay alcohol-free.
- **Iron-related precautions:**
  - Stop iron-containing supplements, the multivitamin and vitamin C supplements.
  - Avoid raw shellfish, because of Vibrio infection risk with iron overload.
  - Strict limits on dietary iron are not needed.
- **Other:** take meloxicam as little as possible, and keep repleting vitamin D. The primary care doctor or cardiology should consider a statin.

**Follow-up**
- Hepatology visit in about 4–6 weeks, once the HFE and FibroScan results are back.
- Repeat liver tests and iron studies at 3 months.
- Coordinate with primary care and cardiology on the HFE result and whether a cardiac MRI is needed.