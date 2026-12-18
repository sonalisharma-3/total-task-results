# Bone Health Assessment and Management Plan: Aromatase Inhibitor-Associated Bone Loss

**Patient:** MRN1958682846, 47-year-old woman. **Date:** 2022-06-04. **Author:** Dr. Pamela Mitchell, Endocrinology.

**Caveat on the DXA source:** the DXA is filed as a note (DocumentReference/31651, titled "SHC NM RESULT"). There is no DiagnosticReport or imaging study in the chart. I read the numbers from that note.

## 1. Clinical profile
- **Cancer:** right breast invasive ductal carcinoma, stage I (pT1cN0M0), grade 3, ER/PR strongly positive, HER2-negative (2009).
- **Treatment 2009–2012:** lumpectomy, FEC ×6, radiation, then tamoxifen plus GnRH-agonist ovarian suppression for 2 years.
- **Recurrence:** local recurrence in 2016, treated with mastectomy and reconstruction. GnRH agonist was restarted in 02/2016.
- **Menopause:** bilateral salpingo-oophorectomy on 02/08/2017, so she has been in premature surgical menopause since age 41.
- **Current endocrine therapy:** anastrozole 1 mg daily since 03/01/2017, planned through 2026 (10 years total).
- **Other history:** hypothyroidism on levothyroxine 50 mcg, hypertension, NAFLD, GERD, prediabetes, obstructive sleep apnea, and melanoma in situ (2018).
- **Medications:** anastrozole, levothyroxine, lisinopril and amlodipine. Naltrexone-bupropion was started 06/02/2022. No prior bone-active therapy.
- **Allergies recorded in a clinic note:** adhesive, nickel and pollen.
- **Body size:** weight about 103 kg, BMI about 35.
- **Smoking and alcohol:** former smoker, 15 pack-years, quit in 2003. No alcohol.
- **Fractures and falls:** no falls in the last 30 days. No fracture history is documented.

## 2. DXA, 05/17/2022 (Hologic Horizon)

| Site | BMD (g/cm²) | T-score | Change vs 2020 | Change vs 2017 |
|---|---|---|---|---|
| L1–L4 spine | 0.945 | −0.9 | −5.1% (significant) | −11.5% (significant) |
| L4 alone | 0.868 | −1.8 (lowest) | not reported | not reported |
| Left femoral neck | 0.716 | −1.2 | not reported | not reported |
| Right femoral neck | 0.755 | −0.9 | not reported | not reported |
| Left total hip | 0.969 | +0.2 | +1.0% (not significant) | −5.4% |
| Right total hip | 0.950 | +0.1 | −4.7% (significant) | −7.3% |

- **FRAX (US Caucasian, untreated):** major osteoporotic fracture 3.2%, hip fracture 0.2%.
- **Significance:** the spine and right hip changes exceed the least significant change (spine 0.022 g/cm², hip 0.027 g/cm²).
- **Trend by interval:** spine BMD was 1.068 in 2017, 0.996 in 2020 and 0.945 in 2022.

## 3. Labs
- **Calcium:** 8.95 mg/dL, albumin 3.85 g/dL, creatinine 0.8 mg/dL (03/22/2022). All normal.
- **TSH:** 1.79 (03/2021).
- **25-OH vitamin D:** 42 ng/mL in 01/2019. This is more than 3 years old and not current.
- **Not in the chart:** PTH, phosphorus, magnesium, alkaline phosphatase, bone turnover markers.
- **Diet and supplements:** she eats dairy daily and takes vitamin D 1,000 IU daily. Calcium supplements upset her stomach, so she is trying a water-dissolvable form. The 05/02 note advised 1,200 mg calcium daily, but actual intake is uncertain.

## 4. Assessment
1. **Low bone mass (osteopenia) with rapid, clinically significant bone loss.** This is not osteoporosis by T-score. The lowest T-score is −1.8, and the clinic note's "osteoporosis" label is inaccurate. The history on the DXA requisition also lists a hysterectomy, but she had a bilateral salpingo-oophorectomy without hysterectomy.
2. **Why she is higher risk than the T-score and FRAX suggest.**
   - Premature surgical menopause at 41.
   - About 5 years of aromatase inhibitor therapy so far, with another 4 or more planned.
   - Prior ovarian suppression and tamoxifen.
   - Prior chemotherapy, which can cause ovarian failure and bone loss.
   - A 15-pack-year smoking history.
   - A 11.5% spine loss over 5 years, which is steeper than expected.
   - Aromatase inhibitor bone loss runs about 2–3% per year, and she is still early in treatment.
   - FRAX does not model aromatase inhibitor use, rate of loss or premature menopause, so its 3.2% likely understates her risk.
3. **Treatment decision.** The FRAX threshold for treatment is not met, but I judge pharmacologic therapy warranted. The reasons are the significant interval decline at two sites, premature menopause, and a long remaining aromatase inhibitor course in a woman who is only 47. Starting early also fits aromatase inhibitor bone-loss guidance for patients with rapid loss or several risk factors. Bisphosphonates in postmenopausal women with breast cancer may also reduce bone metastases and recurrence, which is a secondary benefit given her history of local recurrence. Her T-score does not by itself meet the usual cutoff, so this is a judgment call and I discussed the reasoning in the plan below.
4. **Choice of agent: IV zoledronic acid.**
   - GERD, and calcium supplement intolerance, make an oral bisphosphonate a poor fit.
   - IV dosing gives reliable adherence.
   - Creatinine and calcium are normal.
   - **Alternative:** denosumab 60 mg every 6 months. I did not choose it because stopping it causes rebound bone loss and vertebral fractures. That is a harder commitment to manage in a patient who is moving to another state in 10/2022.
   - **Plan if a bisphosphonate fails or is not tolerated:** switch to denosumab.
5. **Not yet excluded:** secondary causes such as vitamin D deficiency, hyperparathyroidism and thyroid over-replacement. Baseline labs are ordered.

## 5. Management plan

**Orders placed on the branch**
- **Zoledronic acid 4 mg IV over at least 15 minutes every 6 months.** MedicationRequest/5d0a2f0a-08a2-469b-8b28-748807d18e7c. The platform saved it as a draft (status "ordered"). Pharmacy verification and a cosign are needed before it can be given.
- **Baseline labs:** 25-OH vitamin D, calcium, phosphorus, magnesium, creatinine/eGFR, alkaline phosphatase, PTH, TSH. ServiceRequest/b87aa7e0-4151-465b-a58a-9740b3f03e2b.
- **Follow-up DXA:** spine and hip, ordered for 05/17/2024 (24 months), on the same Hologic Horizon system. ServiceRequest/39d7dc99-d3c8-4d9f-93f4-0b28220edf38.
- **Bone health note:** saved as a preliminary DocumentReference, bd0e149a-c0de-448d-ac08-f35b39acc9e2. It still needs signing. The note body was stored as plain text rather than base64, so it may not display correctly in the viewer.

**Conditions before the first infusion**
- Calcium and 25-OH vitamin D replete.
- eGFR at least 35.
- Dental exam completed, with any invasive dental work done first.
- Hydration and acetaminophen for the post-infusion flu-like reaction.
- Check that the patient has an IV access plan, since her record notes difficult IV access.

**Duration and monitoring**
- Treat for about 3 years (6 doses), then reassess.
- Check calcium and creatinine before each dose.
- Counsel on osteonecrosis of the jaw and atypical femur fracture, and tell her to report thigh or groin pain.
- Continue anastrozole as directed by oncology. Do not change endocrine therapy for bone reasons.

**Supplements and targets**
- Total calcium 1,200 mg/day from diet plus supplement. Estimate her dietary intake. Add a calcium citrate or soluble form in divided doses of 500 mg or less to avoid stomach upset, and take it with food.
- Vitamin D3 1,000–2,000 IU/day, adjusted to keep 25-OH vitamin D at 30–50 ng/mL. Treat with a loading dose if the new level is under 30.

**Lifestyle**
- Weight-bearing and resistance exercise 3 or more days a week, in addition to her walking.
- Fall prevention and no smoking.
- Keep alcohol minimal and caffeine moderate.
- Protein intake of 1.0–1.2 g/kg, with weight loss done gradually so it does not cost her bone.

**Other points**
- Review her anti-obesity medication (naltrexone-bupropion) for fall or seizure risk.
- Recheck TSH. Avoid over-replacing levothyroxine.
- Her move to Colorado is planned for 10/2022. Send this note to her Colorado oncology and endocrine teams, and arrange for the infusions to continue there.

**Follow-up**
- Review the labs in 2–4 weeks and schedule the first infusion.
- Repeat DXA in 2 years, or sooner for a fracture or new back pain. A good response is stable or rising BMD.
- Consider bone turnover markers (CTX) as an interim check.

## 6. Limits of this assessment
- I could not see an imaging report with a structured impression, only the note text.
- The vitamin D result is from 2019.
- Bone turnover markers and PTH are not in the chart.
- The choice of a bisphosphonate at these T-scores is a clinical judgment and not a guideline-mandated one. It should be confirmed with her oncologist.
- I did not write `/workspace/output/bone_management_note.txt`. I have no filesystem tool, so this response is the deliverable.