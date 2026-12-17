# Hyperthyroidism Assessment — MRN2867302554 (38-year-old woman)

The patient has **overt primary hyperthyroidism that is severe on labs**. Graves disease is the most likely cause, but it isn't confirmed yet. I placed four urgent orders and an endocrinology referral, and wrote the assessment note in the EHR.

- **Orders:** the 4 urgent orders below were read back from the chart and are active.
- **Note:** saved as a **preliminary (unsigned)** progress note, `DocumentReference/c761e14b-e32a-4194-af96-389452a1ed74`. It needs your signature.
- **Missing ultrasound report:** the 9/4 thyroid ultrasound is logged as "completed", but there is no report or image in the chart.

---

## Clinical data
- **History (9/4 visit):** One week of right-sided headache after a cold, treated as frontal sinusitis with amoxicillin-clavulanate twice daily for 7 days, plus Excedrin as needed. She has palpitations and regular caffeine use. She was told in the past she was both "hyper" and "hypo" thyroid, but it was never worked up. She recently moved here.
- **Not documented:** weight change, tremor, heat intolerance, menstrual or pregnancy history, eye symptoms, iodine or biotin exposure, and family history.
- **Allergies:** the note says no known drug allergies, but there is no allergy record in the chart.
- **Vitals:** BP 130/81, **HR 110**, afebrile, SpO2 100%. Weight and height not recorded.
- **Exam:** possible enlargement of the **left thyroid lobe**, no nodules felt. Fast heart rate with no murmur. No eye findings documented.
- **ECG:** sinus tachycardia, no ischemic changes.

| Test | Result | Reference range |
|---|---|---|
| TSH | **<0.01** | 0.27–4.20 |
| Free T4 | **6.16 ng/dL (about 3.6× the upper limit)** | 0.93–1.70 |
| Anti-TPO antibody | **<1.0 (negative)** | — |
| AST / ALT | **58.6 / 79.4 U/L** (high) | 10–35 |
| Alk phos / total bilirubin / albumin | 71 / 0.2 / 3.96 | normal |
| Hgb / MCV / RBC count | **11.8 / 65.3 / 5.9** | — |
| WBC / neutrophil count | 10.6 / 7.27 | — |
| Creatinine / eGFR / calcium | 0.50 / 124 / 9.9 | — |

## Interpretation
1. **Overt primary thyrotoxicosis, severe on labs.** TSH is fully suppressed and free T4 is about 3.6× the upper limit, with symptoms (palpitations, HR 110). The suppressed TSH rules out a pituitary (TSH-driven) cause.
   - There are no signs of thyroid storm: she is afebrile, alert and not in atrial fibrillation. Her Burch-Wartofsky score is about 10, which is low.
   - She can be managed as an outpatient.
2. **Likely cause: Graves disease.**
   - Points toward Graves: the very high free T4, the possibly enlarged gland, past swings in thyroid labs, and her age and sex.
   - A **negative TPO antibody does not rule out Graves**, since 20–30% of Graves patients test negative. It does make Hashimoto-type thyrotoxicosis less likely.
   - Other possibilities:
     - Painless or subacute thyroiditis (she had a recent cold; past swings could fit recurrent painless or postpartum thyroiditis)
     - A toxic nodule or toxic multinodular goiter (the one-sided enlargement)
     - Taking thyroid hormone or iodine
     - Pregnancy-related (hCG-driven) thyrotoxicosis
     - Lab interference from biotin (unlikely)
3. **Mildly raised liver enzymes (under 3× the upper limit, liver function normal).** This is most likely from the thyrotoxicosis itself. They don't rule out methimazole, but avoid PTU and monitor liver tests.
4. **Microcytic anemia.** The Mentzer index (MCV ÷ RBC count) is about 11, which points to thalassemia trait more than iron deficiency. Hyperthyroidism doesn't explain cells this small.
5. **Palpitations** are from the thyrotoxicosis, made worse by caffeine. **Sinusitis** is being treated separately.

## Orders placed (all urgent, ordered by dr-benjamin-knight)
| Order | ServiceRequest | Why |
|---|---|---|
| TSI + TSH receptor antibody (TRAb) | `d14b5e39…` | To confirm or rule out Graves. Not in the order catalogue, so placed as a free-text lab order. |
| Free T3 | `6188d86a…` | To check for T3-heavy disease, which favors Graves or a toxic nodule over thyroiditis |
| Serum/urine beta-hCG | `3eb05358…` | Rules out a pregnancy-related cause. Required before an iodine scan or choosing a drug. |
| Endocrinology referral | `8fba7803…` | Specialist management |

## Next steps if the first results don't settle the cause
1. **TRAb/TSI positive:** Graves is confirmed and no uptake scan is needed. Start treatment and check for Graves eye disease.
2. **TRAb/TSI negative or borderline, or the gland is nodular:** order a 24-hour radioactive iodine uptake and scan. Only do this after a negative hCG, if she isn't breastfeeding, and with no iodine or contrast exposure in the past 4–6 weeks.
   - High, even uptake: Graves.
   - One hot nodule or patchy uptake: toxic adenoma or toxic multinodular goiter.
   - Low or absent uptake: thyroiditis, thyroid hormone intake, or an iodine load. Follow with ESR/CRP, thyroglobulin, and urine iodine if relevant.
3. **If the iodine scan can't be done:** use the total T3/T4 ratio and a Doppler thyroid ultrasound instead.
4. **If hCG is positive:** urgent handoff to endocrinology and OB, and use TRAb to tell pregnancy-related thyrotoxicosis from Graves.
5. **Get the 9/4 ultrasound result.** If the scan wasn't actually done, repeat it with Doppler.

## Treatment and monitoring plan (documented, not yet ordered)
- **Symptom control:** if there's no asthma or other contraindication, start a beta-blocker: propranolol 10–20 mg by mouth every 6–8 hours, or atenolol 25–50 mg daily. Aim for HR under 90.
- **If Graves or a toxic nodule is confirmed:**
  - Methimazole, likely 20–30 mg/day; endocrinology to finalize the dose.
  - PTU only in the first trimester of pregnancy or for thyroid storm.
  - Baseline CBC and liver tests are already done.
  - Counsel her on agranulocytosis (fever or sore throat means stop the drug and get a CBC) and on liver toxicity.
  - Methimazole can harm a pregnancy, so discuss contraception.
- **If thyroiditis:** beta-blocker only, no antithyroid drug. Recheck thyroid tests every 4–6 weeks to catch the low-thyroid phase that can follow.
- **Rechecks in 4–6 weeks:**
  - Thyroid tests (free T4 and T3, because TSH can stay suppressed for months)
  - Liver tests; if they don't improve once she's euthyroid, check hepatitis B/C and ask about alcohol
  - Iron studies and hemoglobin electrophoresis
- **Other:**
  - Record her weight and do an eye exam.
  - Cut back caffeine, avoid iodine, ask about biotin.
  - Document her allergies in the chart.
- **Return/ER precautions:** fever, confusion, chest pain, HR over 130 or an irregular heartbeat, shortness of breath, vomiting or diarrhea, or jaundice.
- **Follow-up:** 1–2 weeks with this clinic; call her with the antibody and hCG results.

The full note text (saved to the chart and included above) is the deliverable for `/workspace/output/hyperthyroidism_assessment.txt`.