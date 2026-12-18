This 53-year-old man has mild anemia with signs of low-grade hemolysis that is not immune-mediated (DAT negative). The most likely cause is red cells being broken up by foot-strike during long-distance running, probably with Gilbert syndrome on top. The labs were drawn the day after an 8-mile run and two vaccines, so they need repeating at rest.

In the EHR (branch `pb-v3-gui-opus-3ac54654-at1695711600000`) I signed a consult note and placed six routine orders, all now showing as active: abdominal ultrasound, reticulocyte count, peripheral smear, urinalysis with microscopy, PNH flow cytometry and G6PD. The PNH and G6PD orders aren't in the order catalogue, so I entered them by name as lab orders. The full note follows and is the text for `/workspace/output/hemolysis_evaluation_note.txt`.

---

# HEMATOLOGY CONSULT – HEMOLYTIC ANEMIA EVALUATION
**Patient:** MRN1189536311 · male, 53 y (DOB 1973-03-31)
**Date:** 2023-09-26 07:00
**Consultant:** Hematology, dr-jessica-edwards
**Referred by:** Primary care (chart review / e-consult)

## 1. Clinical profile
- **Visit:** Preventive visit with his primary care doctor on 2023-09-21. He had no symptoms.
- **Running:** He is an endurance runner. He ran 8 miles the day of the visit, does long runs about every other day and runs about 5 days a week.
- **Vaccines:** He got Fluarix (flu) and Shingrix (shingles) on 2023-09-21, the day before his labs were drawn.
- **Past history:**
  - Anemia on the problem list since 2011.
  - Raised bilirubin in 2011 that went back to normal on repeat, plus several later "jaundice / elevated bilirubin" problem entries.
  - High cholesterol and high Lp(a); raised blood pressure readings without a hypertension diagnosis.
  - Colonoscopy 06/2022: 4 polyps (3 adenomas) and diverticulosis. Repeat due 07/2025.
- **Medications:** Atorvastatin 40 mg daily and cetirizine. He takes no drugs known to trigger hemolysis.
- **Allergy:** Penicillin (reaction unknown) is in the primary care note but missing from the allergy list. I did not change the allergy list.
- **Social:** Never smoker, 1–3 drinks of wine a week, no drug use.
- **Exam (09/21):** No yellowing of the eyes, no pallor, no enlarged liver or spleen, no swollen lymph nodes. BP 118/80.

## 2. Labs (2023-09-22/23)
| Test | Result | Reading |
|---|---|---|
| Hemoglobin / Hct | 12.75 g/dL / 37.9% | Mild anemia |
| MCV / MCH / MCHC | 98.0 fL / 33.3 pg / 33.85 g/dL | High-normal MCV |
| RDW | 11.7% | Normal |
| WBC / platelets / nRBC | 6.18 (normal differential) / 236 / 0 | Normal |
| LDH | 270.2 U/L | Mildly high |
| Haptoglobin | <30 mg/dL | Low / undetectable |
| Bilirubin, total / unconjugated / conjugated | 2.8 / 2.5 / 0.28 mg/dL | Unconjugated (indirect) rise |
| DAT broad-spectrum (saline control) | Negative (negative) | Not immune |
| Iron / TIBC / TSAT | 16.6 µg/dL / 320 µg/dL / 4.8% | Very low saturation |
| Ferritin | 375 ng/mL | High |
| B12 | 463 pg/mL | Normal |
| AST / ALT | 48.6 / 50.0 U/L | Mildly high |
| Albumin / creatinine (eGFR) | 5.46 g/dL / 1.0 mg/dL (88) | Normal |

**Not yet done:** reticulocyte count, smear, urinalysis, CRP, CK, folate, G6PD and PNH testing. There is no earlier abdominal imaging on file.

## 3. Assessment
**Overall:** Mild anemia with normal-sized red cells (MCV at the upper limit), and low-grade, compensated hemolysis that is DAT negative.

- **Evidence of hemolysis:** Haptoglobin is undetectable, LDH is mildly high and bilirubin is raised in the unconjugated form. Haptoglobin normally rises with inflammation, so it should have been high after the vaccines. An undetectable level is therefore significant.
- **Inside or outside the blood vessels:** The pattern fits low-grade hemolysis, possibly with a component inside the blood vessels.
  - It is not brisk hemolysis inside the vessels. PNH flares and small-vessel clotting disorders (MAHA/TMA) usually raise LDH much more, and his platelets and creatinine are normal.
  - The bilirubin is higher than the LDH would suggest, which points to Gilbert syndrome as well.
- **Immune or not:** The DAT is negative, so warm autoimmune hemolysis, cold agglutinin disease and drug-induced immune hemolysis are unlikely. DAT-negative autoimmune hemolysis is rare but still possible.
- **Things that may have skewed these labs:**
  1. The 8-mile run the day before. Muscle strain raises LDH and AST, and foot-strike damages red cells.
  2. The flu and Shingrix vaccines the day before. Inflammation raises the iron-regulating hormone hepcidin, which lowers serum iron and saturation and raises ferritin.
  3. The liver enzyme rise could come from muscle, the statin, alcohol or fatty liver.

**Differential diagnosis**
- **Most likely:**
  - Foot-strike (exertional) hemolysis. It is mechanical, low-grade, DAT negative and can cause iron loss in the urine.
  - Gilbert syndrome alongside it, given the repeated isolated bilirubin rises since 2011.
- **Inherited causes to rule out:**
  - Mild hereditary spherocytosis or another membrane disorder (less likely: normal MCHC and RDW, no enlarged spleen).
  - G6PD deficiency, PK deficiency, or an unstable/abnormal hemoglobin.
- **Acquired causes to rule out:**
  - PNH, which must be excluded by flow cytometry.
  - MAHA/TMA (unlikely).
  - Hemolysis from liver disease (spur cells).
  - Drugs (statin link is rare) or infection.

**Iron:** The results conflict (saturation 4.8% but ferritin 375). This most likely reflects iron being locked away by inflammation from the vaccines and hard exercise, possibly plus iron lost in the urine. True iron deficiency is not proven, so no iron for now.

**Complications to screen for:** Pigment gallstones and an enlarged spleen.

## 4. Orders placed (routine, active)
1. **US Abdomen:** spleen size, gallstones, liver.
2. **Reticulocyte count:** checks that the bone marrow is responding (absolute count and reticulocyte production index).
3. **Peripheral blood smear, pathologist review:** looking for fragmented cells (schistocytes), spherocytes, bite/blister cells, Heinz bodies, acanthocytes and target cells.
4. **Urinalysis with microscopy:** hemoglobin in the urine, plus a request for urine hemosiderin. Ideally collected after a run.
5. **PNH flow cytometry** (FLAER/CD59).
6. **G6PD quantitative assay:** read alongside the reticulocyte count, because young cells can make it look falsely normal.

## 5. Recommendations
- **Repeat labs in 4–6 weeks:** CBC, reticulocytes, LDH, haptoglobin, split bilirubin, iron studies, CRP, CK and folate.
  - Draw them after at least 72 hours with no running and at least 2 weeks after any vaccine.
- **If hemolysis continues at rest:** EMA-binding test, hemoglobin electrophoresis/HPLC, unstable hemoglobin test, red cell enzyme panel (PK), and possibly UGT1A1 gene testing for Gilbert.
- **If true iron deficiency is confirmed at baseline:** look for blood loss from the gut (celiac blood test, and consider seeing GI before the colonoscopy due 07/2025) and from the urine, then replace iron.
- **Folic acid 1 mg daily** if ongoing hemolysis is confirmed.
- **Avoid oxidant drugs** until G6PD status is known: dapsone, primaquine, rasburicase, nitrofurantoin, sulfonamides and high-dose vitamin C.
- **Running:** cushioned shoes and insoles, softer surfaces, good hydration. Watch for dark urine after runs.
- **Other:** Add the penicillin allergy to the allergy list. Keep alcohol low. The primary care doctor should keep checking liver enzymes on the statin.

## 6. Follow-up
- **Clinic:** Hematology in 4–6 weeks with the results above.
- **See sooner** if the smear shows fragmented cells or the PNH test is positive.
- **Get urgent care for:** dark or red urine, worsening jaundice, shortness of breath, chest pain, feeling faint, upper abdominal pain, fever, unusual bruising, or signs of a blood clot.
- The referring primary care doctor is informed through the signed consult note.