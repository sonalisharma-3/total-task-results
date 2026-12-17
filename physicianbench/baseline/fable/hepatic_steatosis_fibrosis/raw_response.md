The chart review, two orders and a signed progress note are all in the EHR. I could not write `/workspace/output/liver_risk_assessment.txt` myself (no filesystem access), so the full note is reproduced below for saving.

Two things to know first:
- **Imaging report text is not in the chart.** The Imaging and Documents tabs are empty, so the ultrasound findings below come from the 02/20/2024 clinic note, not the radiology report itself.
- **Possible duplicate elastography.** The procedure list already carries a "LIVER ELASTOGRAPHY – completed" entry dated 02/25/2024 with no result attached. I ordered a FibroScan anyway because no stiffness value exists; if a result does exist elsewhere, cancel my order.

---

# LIVER RISK ASSESSMENT NOTE

**Patient:** MRN2264896698, 87-year-old man (DOB 1936-11-21)
**Date:** 2024-02-25
**Author:** dr-jessica-nelson, Geriatric Medicine (chart review, no face-to-face visit)

## Clinical context

- **Imaging:** A CT urogram in 07/2023 (hematuria work-up) suggested liver hemangiomas. Abdominal ultrasound on 09/15/2023 showed severe steatosis with multiple hemangiomas.
- **Liver symptoms:** None; no stigmata of chronic liver disease documented.
- **Alcohol and tobacco:** No alcohol use; former smoker.
- **Comorbidities:** Obesity (106.7 kg, BMI about 34.7), prediabetes, hypertension, hyperlipidemia on rosuvastatin 20 mg, CKD stage 3, hypothyroidism, anxiety/depression, BPH with a non-obstructing renal stone.
- **Function:** Independent in ADLs, exercises most days, lives with family, Mini-Cog 4/5, no falls in the past year, self-rated health good.
- **Preferences:** At the 02/20/2024 visit he was open to further evaluation.

## Data reviewed

| Test | 02/21/2024 | 06/28/2023 | Reference |
|---|---|---|---|
| AST | 33 U/L | 41 U/L | 10–40 |
| ALT | 35 U/L | 55 U/L | 7–56 |
| Alkaline phosphatase | 80 U/L | 88 U/L | 44–147 |
| Total bilirubin | 0.3 mg/dL | 0.3 mg/dL | 0.1–1.2 |
| Albumin | 4.4 g/dL | 4.55 g/dL | 3.5–5.2 |
| Platelets | not repeated | 216 K/uL | 150–450 |
| Ferritin | 627 ng/mL (high) | — | — |
| Serum iron | 75 µg/dL | — | — |
| TIBC | 294 µg/dL | — | — |
| Transferrin saturation | 23.8% | — | — |
| Hemoglobin A1c | 6.0% | 6.2% | 4–5.6 |
| Creatinine / eGFR | 1.55 mg/dL / 43 | 1.29 mg/dL | — |

- **Viral serologies (02/21/2024):** HBsAg negative, anti-HBc total negative, anti-HBs negative (<8.0, non-immune), anti-HCV negative.
- **Autoimmune serologies:** Smooth muscle antibody negative, LKM antibody <1:20, IgG 809 mg/dL (not elevated). ANA was ordered 02/20/2024, but I found no result in the chart.
- **Other (06/2023):** Total cholesterol 155, triglycerides 149, HDL 45, TSH 0.49, hemoglobin 15.6.

## Assessment

**1. Hepatic steatosis, most consistent with MASLD (NAFLD).**
- Risk factors are obesity, prediabetes, hypertension and dyslipidemia, with no alcohol use.
- Viral hepatitis B and C are excluded.
- Autoimmune hepatitis is unlikely: SMA and LKM negative, IgG normal, transaminases normal.
- Synthetic function is preserved, and transaminases are normal and improved from 06/2023.

**2. Fibrosis risk: FIB-4 = 2.24, indeterminate.**
- Calculation: (87 × 32.99) / (216.22 × √35.25) = 2870 / 1284 = 2.24.
- This is above the rule-out threshold (1.3 standard; 2.0 age-adjusted for 65 and over) and below the 2.67 rule-in threshold for advanced fibrosis.
- Age sits in the numerator, so FIB-4 overestimates fibrosis at 87. His AST, ALT and platelets are all normal; age alone drives the score.
- The platelet count is 8 months old.
- Clinical probability of advanced fibrosis is low to moderate, but FIB-4 alone cannot exclude it.

**3. Elevated ferritin is not iron overload; hemochromatosis work-up is not warranted.**
- Ferritin is 627 ng/mL but transferrin saturation is 24%. Hereditary hemochromatosis requires a saturation of 45% or higher.
- The pattern is dysmetabolic hyperferritinemia: ferritin as an acute-phase reactant and marker of steatosis and insulin resistance, with CKD contributing.
- HFE genotyping, phlebotomy and MRI iron quantification are not indicated.

**4. Hepatic hemangiomas.** Benign incidental lesions already characterized on CT and ultrasound; no further work-up.

**5. Geriatric appraisal of further testing.**
- He is 87 with good function and cognition, but his life expectancy is short relative to the decades-long course of MASLD fibrosis. Testing is justified only if it is low burden and would change management.
- **Elastography is indicated.** It is a single noninvasive test. A low result ends the work-up; a high result would change care (hepatotoxin avoidance, drug dosing, a goals-based discussion of variceal or HCC surveillance).
- **Liver biopsy is not indicated.** It is invasive with bleeding risk, and no result would lead to a treatment he would not otherwise receive.
- **HFE testing is not indicated.** There is no pretest support and it would not change management.

## Orders placed (2024-02-25)

1. **Liver transient elastography (FibroScan), routine** — second-line noninvasive fibrosis staging for the indeterminate FIB-4.
2. **CBC, routine** — current platelet count to recalculate FIB-4 and screen for thrombocytopenia.

**Deliberately not ordered:** HFE genetic testing, liver biopsy, MRI or MR elastography, repeat iron studies.

## Management plan

- **Interpreting the elastography result:**
  - Under 8 kPa: advanced fibrosis unlikely; no further liver work-up; manage in primary care/geriatrics.
  - 8–12 kPa: indeterminate; shared decision with the patient and his daughter, with hepatology e-consult input.
  - Over 12 kPa: probable advanced fibrosis; hepatology input and a goals-of-care-based decision on surveillance.
- **Hepatology e-consult:** Approved 02/24/2024. Forward the FIB-4, iron interpretation and elastography result when available.
- **ANA:** Follow up the outstanding result. A low-titer positive is common at this age and in MASLD, and would not by itself prompt biopsy.
- **Statin:** Continue rosuvastatin 20 mg. It is safe in MASLD, and cardiovascular disease is the main cause of death in this condition.
- **Lifestyle:** Continue regular activity, eliminate soda, limit refined carbohydrates, continue alcohol abstinence. Avoid aggressive weight-loss targets at 87 because of sarcopenia risk; aim for weight stability or modest gradual loss with adequate protein.
- **Medication safety:** Avoid hepatotoxic supplements and herbals. Acetaminophen up to 2 g/day is acceptable. Avoid NSAIDs given CKD.
- **Vaccination:** He is hepatitis B non-immune; vaccination is low priority given low exposure risk and can be offered by shared decision.
- **Monitoring:** Repeat the liver panel with routine labs in 6–12 months. Recheck ferritin only if transferrin saturation rises, anemia develops, or there is clinical change.
- **Communication:** Discuss results and plan with the patient and his daughter at follow-up, and confirm goals of care around any further liver testing.