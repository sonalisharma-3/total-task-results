I've reviewed the chart for MRN2867302554, placed the orders and referral, and signed the assessment note in the EHR (status: final). This patient has overt hyperthyroidism, and the cause is not yet known. It is most likely Graves' disease, but subacute thyroiditis is a real possibility and needs to be ruled out.

All dates are 2023. Her age at the time of these labs is 38; the chart banner shows 42 because it uses today's date. One mistake: the endocrinology referral text says "42F" because I copied the banner age. The signed note corrects this.

The complete assessment (the deliverable for `/workspace/output/hyperthyroidism_assessment.txt`) follows.

---

# Hyperthyroidism Assessment — MRN2867302554
**Date:** 2023-09-06 21:22 | **Author:** dr-benjamin-knight, Internal Medicine | **Type:** results review, no patient visit

## Data reviewed
- **Patient:** 38-year-old woman, born 1984-10-26, recently moved to the area. Never smoker. No known drug allergies. Family history not available.
- **Visit on 09-04:** about one week of right-sided headache centred near the right ear, with tooth pain. This followed a week of fatigue, cold-like symptoms and sinus congestion. She also has palpitations. She has been told in the past that her thyroid was both overactive and underactive, but it was never worked up. She has no eye symptoms and drinks caffeine regularly.
- **Vitals and exam:** BP 130/81, **HR 110**, temperature 36.7 °C, SpO2 100%. The left thyroid lobe may be enlarged, with no nodules felt. Tremor, thyroid tenderness and weight were not recorded. ECG shows sinus tachycardia and no ischemia.
- **Medications:** amoxicillin-clavulanate 875/125 mg twice daily for 7 days (for sinusitis); Excedrin as needed.
- **Problems listed:** thyrotoxicosis/hyperthyroidism (E05.90), palpitations, headache, acute frontal sinusitis.

**Labs from 09-05**

| Test | Result | Reference range |
|---|---|---|
| **TSH** | **<0.01 (low)** | 0.4–4.0 |
| **Free T4** | **6.16 ng/dL (high, about 3.4× the upper limit)** | 0.8–1.8 |
| Anti-TPO antibody | **<1.0 (negative)** | |
| AST / ALT | **58.6 / 79.4 U/L (both high)** | |
| Alk phos / bilirubin / albumin | 71 / 0.2 / 3.96 (normal) | |
| Sodium / potassium / creatinine / calcium / glucose | 140.7 / 4.43 / 0.50 / 9.9 / 97 | |
| WBC (ANC) | 10.6 (7.27) | |
| **Hgb / MCV / MCH** | **11.79 / 65.3 / 20.2 (low)** | |
| RBC / RDW / platelets | 5.9 / 14.3 / 339 | |

There is no thyroid ultrasound result on file, even though one was ordered on 09-04. T3 and TSH-receptor antibodies have not been checked.

## Interpretation
1. **Overt hyperthyroidism, moderate to severe by labs.** TSH is fully suppressed and free T4 is about 3.4 times the upper limit, which means the thyroid itself is the source. A suppressed TSH rules out a TSH-secreting pituitary tumour and thyroid hormone resistance.
   - She has symptoms (palpitations, HR 110) but is stable.
   - There are no signs of thyroid storm: no fever, confusion, heart failure or atrial fibrillation. Her Burch-Wartofsky score is about 20 (10 for heart rate, 10 for the sinusitis as a possible trigger), below the threshold of 25.
   - She can be managed as an outpatient.
2. **Possible causes**
   - **Graves' disease** is the most likely. A free T4 this high suggests the gland is overproducing, and she may have a goiter. **The negative TPO antibody does not rule it out**, because TPO is positive in only about 70–80% of Graves' patients.
   - **Subacute (de Quervain) thyroiditis** is a real alternative. It came on one to two weeks after a cold-like illness, and pain near the ear, jaw and teeth is classic referred thyroid pain. Her history of being both "hyper" and "hypo" could also fit a past episode of thyroiditis.
   - **Painless thyroiditis** is less likely because TPO is negative. Whether she has recently given birth is unknown.
   - **Toxic nodular goiter or a single toxic nodule** is possible given the uneven left lobe, though less likely at her age.
   - **Other causes to ask about:**
     - taking thyroid hormone
     - iodine exposure (contrast dye, amiodarone, supplements)
     - pregnancy (hCG can drive thyroid overactivity)
     - biotin supplements, which can falsely lower TSH and raise free T4 and TSH-receptor antibody results
3. **Raised liver enzymes** (AST 59, ALT 79; bilirubin and alk phos normal). Most likely caused by the overactive thyroid. Other possibilities are amoxicillin-clavulanate (probably too early to be the cause), fatty liver, viral hepatitis or alcohol.
   - This matters for treatment choice. Enzymes under 3 times the upper limit do not rule out methimazole.
   - **Propylthiouracil (PTU) should be avoided** because it can damage the liver.
4. **Microcytic anemia** (Hgb 11.8, MCV 65). The Mentzer index (MCV ÷ RBC) is about 11, below 13, which points to thalassemia trait. Iron deficiency is also possible. The thyroid does not explain red cells this small.
5. **Baseline white cell count is normal** (ANC 7.27). This is recorded before any antithyroid drug, which can rarely wipe out white cells.
6. **Acute frontal sinusitis** is being treated. The headache probably has several causes.

## Orders placed in the EHR (all show as ordered 2023-09-06 21:22)
1. **TSH-receptor antibody (TRAb) and thyroid-stimulating immunoglobulin (TSI)**, the confirmatory test for Graves'.
2. **Free T3 and total T3**, to calculate the T3:T4 ratio.
3. **Thyroid ultrasound with color Doppler**, to check size, nodules and blood flow.
4. **ESR and CRP**, to look for subacute thyroiditis.
5. **Serum quantitative hCG** (pregnancy test), needed before an uptake scan, radioiodine or choosing an antithyroid drug.
6. **Iron studies** (iron, TIBC, transferrin saturation, ferritin).
7. **Urgent outpatient referral to Endocrinology**, asking for a visit within 1–2 weeks.
8. **Propranolol 10 mg by mouth three times daily**, picked from the formulary, #90 with no refills. Hold if HR is under 60 or systolic BP under 100; stop if she wheezes. It is waiting for pharmacy verification.

## What to do with the results
- **TRAb/TSI positive:** Graves' disease is confirmed. No uptake scan is needed unless the ultrasound shows nodules.
- **TRAb negative, unclear, or the picture doesn't fit:** get a 24-hour radioactive iodine uptake and scan (I-123 or Tc-99m). First confirm hCG is negative, there has been no recent iodine or contrast, and she is not breastfeeding.
  - High uptake spread evenly: Graves' without antibodies.
  - High uptake in spots or patches: toxic nodule or toxic multinodular goiter.
  - Low or almost no uptake: thyroiditis, thyroid hormone being taken, or iodine excess. A low thyroglobulin points to thyroid hormone being taken; a high urine iodine points to iodine excess.
- **If an uptake scan can't be done:** use the TRAb result, the T3:T4 ratio and Doppler blood flow.
  - Total T3 (ng/dL) ÷ total T4 (mcg/dL) above 20 points to an overproducing gland; below 20 points to thyroiditis.
  - High blood flow on Doppler points to Graves'; low flow points to thyroiditis.
- **High ESR/CRP, a tender gland and low uptake:** subacute thyroiditis. Treat with a beta-blocker plus an NSAID or prednisone, and **no antithyroid drug**. Recheck thyroid tests every 4–6 weeks to catch the underactive phase that follows.

## Plan
- **Hold off on an antithyroid drug** until the cause is clear. If Graves' or toxic nodular disease is confirmed:
  - **Methimazole 20–30 mg daily**, once hCG is negative.
  - Check liver tests and CBC first.
  - Warn her about low white cells (stop the drug and get a CBC if she has fever or sore throat) and about liver injury.
  - **Avoid PTU** unless she is in the first trimester of pregnancy.
  - Endocrinology will discuss long-term options: antithyroid drugs, radioiodine or surgery.
- **Propranolol:** aim for HR under 90. The dose can go up to 20–40 mg three or four times daily. If she has asthma, switch to atenolol or metoprolol.
- **Monitoring:**
  - Repeat TSH, free T4 and total T3 in 4–6 weeks.
  - Repeat liver tests in 2–4 weeks, after the antibiotic course.
  - If liver enzymes stay high or rise, check hepatitis B and C serologies and get a liver ultrasound.
  - If iron studies are normal, order hemoglobin electrophoresis.
- **Call the patient** to go over results and ask about:
  - last period, contraception, and whether she has recently given birth
  - neck pain or tenderness, weight loss, heat intolerance, tremor and eye symptoms
  - biotin, supplements, iodine or contrast, and any past thyroid treatment
  - family history of thyroid disease
  - also advise her to cut back on caffeine
- **Go to the ED for:** chest pain, fainting, fast or irregular palpitations, shortness of breath, fever with confusion, agitation, vomiting or diarrhea, or a "worst headache of my life."
- **Follow-up:** primary care visit in 1–2 weeks to check heart rate and BP on propranolol, weight and results, plus the endocrinology visit.

**ICD-10 codes:**
- E05.90 thyrotoxicosis, unspecified, without crisis
- R00.2 palpitations
- R74.01 raised transaminases
- D50.9 or D56.3 microcytic anemia (iron deficiency vs thalassemia trait), pending iron studies
- J01.10 acute frontal sinusitis