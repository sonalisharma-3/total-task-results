I signed the assessment note in the EHR and ordered one test: liver transient elastography (FibroScan, routine). I did not order HFE gene testing or a liver biopsy.

---

# LIVER RISK ASSESSMENT — /workspace/output/liver_risk_assessment.txt

**Patient:** MRN2264896698, male, born 1936-11-21, **87 years old** on 2024-02-25
**Clinician:** dr-jessica-nelson, Geriatric Medicine, outpatient
**Date:** 2024-02-25 12:53
**Reason:** An imaging study found liver changes incidentally, and the referring imaging center asked for clinical follow-up. The lab workup has now resulted.

## 1. Data from the chart

**Imaging**
- **CT urogram, 07/28/2023** (done for hematuria): probable liver hemangiomas and a 1.2 cm kidney stone that is not blocking anything.
- **Liver ultrasound, 09/15/2023:** severe fatty infiltration of the liver and multiple hemangiomas.

**Other conditions**
- **Weight:** obesity, 106.7 kg at 1.753 m (BMI about 34.7).
- **Blood sugar:** prediabetes, A1c 6.0% now and 6.2% in 06/2023.
- **Heart and lipids:** high blood pressure; high cholesterol, on rosuvastatin 20 mg.
- **Kidneys:** chronic kidney disease stage 3a, creatinine 1.55 and eGFR 43.
- **Thyroid:** hypothyroidism, euthyroid on levothyroxine 75 mcg.
- **Mood:** anxiety and depression, on sertraline, trazodone and gabapentin.
- **Other:** orthostatic hypotension; enlarged prostate (BPH) with microscopic hematuria, worked up with a normal cystoscopy.
- **Alcohol:** never. **Smoking:** former smoker.

**Function (annual wellness visit, 02/20/2024)**
- Independent in all activities of daily living; needs help only with transportation and money.
- Lives with family and exercises regularly.
- Mini-Cog score 4/5; no falls in the past year; rates own health as good.
- Has an advance directive on file and said they were open to further liver evaluation.

**Liver tests (02/21/2024)**

| Test | Result | Interpretation |
|---|---|---|
| AST | 32.99 U/L | Normal |
| ALT | 35.25 U/L | Normal (AST/ALT ratio 0.94) |
| Alkaline phosphatase | 80.4 U/L | Normal |
| Total bilirubin | 0.3 mg/dL | Normal |
| Albumin | 4.38 g/dL | Normal; liver synthetic function preserved |
| Platelets | 216 K/uL | Normal, but this is from **06/28/2023**, the most recent count on file |

**Iron studies (02/21/2024)**

| Test | Result | Interpretation |
|---|---|---|
| Ferritin | **627 ng/mL** | Elevated |
| Serum iron | 75 µg/dL | Normal |
| TIBC | 294 µg/dL | Normal |
| Transferrin saturation | **23.8%** | Normal |

**Hepatitis and autoimmune tests**
- **Hepatitis B:** surface antigen negative and core antibody negative. Surface antibody below 8, so the patient is not immune.
- **Hepatitis C:** antibody negative.
- **Autoimmune:** anti-smooth muscle antibody negative and anti-LKM antibody below 1:20. IgG is 809 mg/dL, which argues against autoimmune hepatitis.
- **ANA:** the order shows as completed, but I found no result value in the chart.
- **Already done:** a hepatology e-consult was completed on 02/24/2024.

## 2. Fibrosis risk (FIB-4)

FIB-4 = (Age × AST) / (Platelets × √ALT)
= (87 × 32.99) / (216.22 × √35.25)
= 2,870.1 / (216.22 × 5.937)
= 2,870.1 / 1,283.7
= **2.24**

- **Result: indeterminate risk.** The usual low-risk cutoff is below 1.3. For patients aged 65 and over it is raised to below 2.0, and 2.24 is still above that. It is also below the high-risk cutoff of 2.67.
- **Caveats:**
  - At 87, age alone pushes FIB-4 up, so the score may overstate risk.
  - Normal platelets, albumin and bilirubin, plus an AST/ALT ratio below 1, all argue against cirrhosis.
  - The platelet count is eight months old.
- **Bottom line:** FIB-4 alone cannot rule out advanced fibrosis.

## 3. Iron studies and ferritin

- **Pattern:** ferritin is high but transferrin saturation is normal at 24%. This is metabolic hyperferritinemia, not iron overload. Ferritin rises with fatty liver disease, obesity and insulin resistance, and as an inflammatory marker.
- **HFE gene testing is not indicated.** Guidelines call for it when fasting transferrin saturation is 45% or higher, and this patient's is 24%. It is also very unlikely that significant hereditary iron overload would first appear at 87 with normal transferrin saturation.
- **Not needed:** MRI to measure liver iron, or phlebotomy.

## 4. Diagnosis

1. **Fatty liver, most consistent with metabolic dysfunction-associated steatotic liver disease (MASLD).** The patient has obesity, prediabetes, high blood pressure and high cholesterol. They do not drink, and the hepatitis and autoimmune tests are negative. Liver enzymes and liver function are normal.
2. **Indeterminate fibrosis risk** (FIB-4 2.24).
3. **Metabolic hyperferritinemia** without iron overload.
4. **Liver hemangiomas:** benign and incidental; no follow-up imaging needed.
5. **Not immune to hepatitis B.**

## 5. Which tests would change management (geriatric view)

- **Liver biopsy: not indicated.** It is invasive and carries bleeding risk. The cause is clear and the other causes have been excluded, so the result would not change treatment.
- **Elastography: indicated, as a single test.** FIB-4 is indeterminate, the test is non-invasive and low-burden, and its result would change what we do:
  - **Liver stiffness below 8 kPa:** advanced fibrosis is ruled out. No more liver testing or surveillance; manage in primary care.
  - **8–12 kPa:** repeat non-invasive testing in 1–2 years, with hepatology input.
  - **12–15 kPa or higher:** advanced fibrosis or cirrhosis is likely. Refer to hepatology and discuss liver cancer (HCC) screening by ultrasound every 6 months, only if it fits the patient's goals of care.
  - **Varices:** if platelets stay above 150 and stiffness is below 20 kPa, screening endoscopy can be skipped (Baveno criteria).
  - **Other changes if cirrhosis is found:** avoid liver-toxic drugs, adjust medication doses, and check vaccinations.
- **Why testing is reasonable at 87:** the patient is functionally independent, healthy enough to have a meaningful life expectancy, and wants the evaluation.
- **Not worth doing:** HFE gene testing, iron MRI, biopsy, or repeat imaging of the hemangiomas. None of these would change management.

## 6. Plan

1. **Ordered:** liver transient elastography (FibroScan), routine, measuring both liver stiffness and fat content (CAP).
2. **Not ordering:** HFE testing, liver biopsy or iron MRI.
3. **Labs:** check a CBC with platelets at the next routine blood draw to update FIB-4. Recheck liver tests and ferritin yearly.
4. **Lifestyle, adapted to age:**
   - Cut out soda and refined sugar; follow a Mediterranean-style diet; keep up regular activity.
   - Aim for modest, gradual weight loss of 5–7%, but only if it does not cost muscle. Prioritize resistance exercise and enough protein, given the risk of muscle loss (sarcopenia).
   - Keep avoiding alcohol.
5. **Medications:**
   - Continue rosuvastatin; it is safe and beneficial in fatty liver disease.
   - Keep optimizing blood pressure and blood sugar control.
   - Avoid liver-toxic drugs; acetaminophen up to 2 g/day is acceptable.
   - Avoid iron or vitamin C supplements unless there is a reason for them.
6. **Hepatitis B:** offer vaccination through shared decision-making, especially if fibrosis is confirmed. If cirrhosis is found, also check hepatitis A immunity.
7. **Follow-up:** review the elastography result and act on it as in section 5. Next primary care visit is 08/23/2024.
8. **Communication:** share the results and plan with the patient and their daughter. Tell the referring imaging center that clinical follow-up is complete.

## Things to check

- **Elastography already in the chart:** a "Liver elastography — completed" entry appears in the chart, dated 2024-02-25, with no result attached. I placed a new order anyway, so check that this isn't a duplicate. There is also no hepatology e-consult report in the chart to read.
- **ANA:** the order is completed but has no result value.
- **Platelets:** the count used in FIB-4 is from 06/2023, so the score should be updated once a new count is available.