# Gynecology Assessment: Oligomenorrhea and Possible PCOS

**Patient:** MRN3392080953, 26-year-old woman (DOB 1995-07-26)
**Author:** Dr. Pamela Zimmerman, OB/GYN
**Date:** 2022-06-03

**Documentation limits.** The EHR note (DocumentReference/e3d8273b-7904-42f4-8198-b5497a84b0e0) is a brief preliminary stub that points to this response. I encoded it by hand, so it holds only a summary and not the full assessment. This response is the complete note. The note was not signed, and I could not write to `/workspace/output/`.

## 1. History from the chart

- **Menstrual history:**
  - Oligomenorrhea (N91.5) and irregular menses (N92.6) have been coded since 2019. Medroxyprogesterone 10 mg daily was prescribed on 2019-08-06.
  - In 2019 she had about 4 months of amenorrhea. Hypothyroidism was diagnosed around 2019-10-07, and cycles normalized on levothyroxine.
  - Cycles have spaced out since 2021-08-07, to every 2–3 months. On 2022-05-31 she had about 90 days of amenorrhea; on 2022-05-10 the interval was 70 days.
  - When she does bleed, flow is normal, possibly heavy for a couple of days.
- **Hirsutism:** upper lip, sideburns, submental area and mild chest hair (2022-05-31). Acne was coded in 2019–2020 with adapalene and clindamycin gel, but she denied acne in 2022.
- **Metabolic status:**
  - BMI is about 38 (weight 230 lb), up from about 32 in 2021.
  - A1c was 5.6% in 2019, then 5.83% in 2022. That is prediabetes. The 2022-05-10 note called 6% a new type 2 diabetes diagnosis, but the stored value is below 6.5%.
  - Triglycerides are 246 and HDL is 38. LDL is about 128–132.
- **Thyroid:**
  - Levothyroxine 50 mcg has been prescribed since 2019. She stopped it for 3–4 weeks because of a pharmacy problem and restarted on 2022-05-31.
  - TSH is 7.66 with free T4 0.76 on 2022-05-25, drawn while she was off treatment.
- **Other problems:**
  - Iron-deficiency anemia: Hgb 10.5, MCV 73, ferritin 10, transferrin saturation 9.7%. Fecal occult blood and celiac serology were negative.
  - Vitamin B12 is low at 141. She is vegetarian.
  - H. pylori is positive, and she is on quadruple therapy (metronidazole, tetracycline, bismuth, omeprazole).
- **Contraception and allergies:** she uses condoms. Allergies are not documented, which is not the same as no known allergies.
- **Gaps in the chart:** no BP, weight or height vitals after 2020, no smoking, migraine or VTE history documented, and no ultrasound report on file. The August 2019 ultrasound is known only from the referral.

## 2. Rotterdam criteria (need 2 of 3, after excluding other causes)

| Criterion | Finding | Status |
|---|---|---|
| Oligo/anovulation | Cycles every 2–3 months since 8/2021, now 90 days without a period | **Met** |
| Clinical hyperandrogenism | Hirsutism of the lip, sideburns, chin and chest. Modified Ferriman-Gallwey score is not documented, so I will score it in clinic. | **Met clinically** |
| Biochemical hyperandrogenism | Total testosterone 23 (2019) and 17 ng/dL (2022-05-30). Free testosterone 0.6 and bioavailable 9.1 in 2019. All were normal by report, but the assay type is unclear. | **Not shown** (see below) |
| Polycystic ovarian morphology | Bilateral polycystic ovaries on a 2019 ultrasound, reported in the referral only | **Reported**, source report not in the chart |

- **Provisional diagnosis:** she meets at least 2 of 3 criteria. These are oligo-ovulation, hirsutism, and polycystic ovaries by referral report. PCOS (E28.2) is the working diagnosis.
- **It is not yet confirmed.** Three conditions must be excluded or controlled first:
  - Thyroid dysfunction. The TSH of 7.66 was off treatment, and hypothyroidism alone caused her 2019 amenorrhea.
  - Non-classic congenital adrenal hyperplasia.
  - Androgen-secreting tumor and Cushing syndrome.
- **Testosterone caveat:** the standard total testosterone assay is unreliable in women. Obesity lowers SHBG, so a normal total value does not exclude hyperandrogenism. I ordered SHBG with total and free testosterone to check this. Hirsutism alone satisfies the clinical criterion.
- **Ultrasound caveat:** a 2019 scan is 3 years old. If the scan is used for the diagnosis, the 2023 guideline threshold is at least 20 follicles per ovary or ovarian volume above 10 mL. I will obtain the original report and repeat the scan transvaginally to measure endometrial thickness (see below).

## 3. Oligomenorrhea workup

**Already done:**

| Test | Result |
|---|---|
| Pregnancy test, urine | Negative on 2022-05-17 |
| TSH and free T4 | Abnormal on 2022-05-25, drawn off levothyroxine |
| Prolactin | 16.8 ng/mL on 2022-05-25, normal |
| Total testosterone | 17 ng/dL on 2022-05-30 |
| FSH and estradiol | FSH 4.3 and estradiol 47.6 in 2019 |
| A1c and lipids | Done on 2022-05-06 |
| Ferritin and iron studies | Done, deficient |
| Celiac serology | Negative |

**Missing, so I ordered these today (all routine, all active):**

1. **LH** (ServiceRequest/51ed2876-…). Never checked. I will read an LH:FSH ratio cautiously, since it is not diagnostic.
2. **DHEA-S** (ServiceRequest/49d931b1-…). Never checked. It screens for adrenal androgen excess.
3. **17-hydroxyprogesterone** (ServiceRequest/76d10ab4-…). Screens for non-classic CAH. It should be drawn in the early morning, in the follicular phase or after a withdrawal bleed.
4. **SHBG with total and free testosterone by LC-MS/MS** (ServiceRequest/b255f1e0-…). This gives a free androgen index.

**Further steps I did not order:**

- Repeat TSH and free T4 about 6 weeks after she restarted levothyroxine, which is already planned. Thyroid status must be corrected before I attribute the amenorrhea to PCOS.
- Repeat urine hCG immediately before any progestin, because she has had 90 days without a period.
- Fasting glucose and a 2-hour 75 g oral glucose tolerance test. Her A1c is 5.83% with BMI 38, and a 2-hour test is more sensitive than A1c. I did not order it because I did not want to duplicate diabetes work already under way. I will coordinate with her primary care provider.
- Blood pressure and weight at the visit, since none are on file recently.
- Pelvic ultrasound for endometrial thickness and ovarian morphology (below).
- Add an early-morning 8 am draw of cortisol or an overnight dexamethasone suppression test only if there are Cushingoid features.
- If testosterone is above 150 ng/dL or DHEA-S is above about 700 µg/dL, or she has rapid virilization, I will image the adrenals and ovaries.

## 4. Management plan for uterine health

**Why this matters.** She has had about 90 days without a period. Prolonged anovulation exposes the endometrium to unopposed estrogen. That raises the risk of hyperplasia and endometrial cancer, and obesity adds to the risk. A withdrawal bleed at least every 3 months is the goal.

**Step 1: Today.**
- Confirm a negative urine hCG.
- Order a transvaginal pelvic ultrasound.
- If endometrial thickness is above about 12–15 mm, or she has had abnormal bleeding, I will consider an endometrial biopsy.

**Step 2: Induce a withdrawal bleed.** Use medroxyprogesterone acetate 10 mg by mouth daily for 10–14 days. This is the same regimen she was prescribed in 2019. She should expect bleeding within about 2–7 days after the last tablet. A negative hCG must precede it.

**Step 3: Long-term endometrial protection. Offer one of these:**

| Option | Notes for her |
|---|---|
| **Combined hormonal contraceptive**, a low-dose estrogen-progestin pill, patch or ring | **First line** if no contraindication. It gives regular cycles, treats hirsutism and acne, and prevents pregnancy. She uses only condoms, so contraception is also needed. |
| **Cyclic progestin**, medroxyprogesterone 10 mg for 10–14 days every 1–3 months | Use if estrogen is contraindicated or declined. It protects the endometrium but does not treat hirsutism or give contraception. |
| **Levonorgestrel IUD** | Strongest endometrial protection, and gives contraception. It does not treat hirsutism. |

**Patient-specific factors:**
- **Before choosing an estrogen-containing pill, I will screen for:**
  - Smoking.
  - Migraine with aura.
  - Hypertension, since her last BP on file is from 2020.
  - Personal or family history of VTE or thrombophilia.
  - Her obesity (BMI 38), which raises VTE risk, so I will use the lowest-dose formulation.
- **Anemia.** A pill or an IUD that lightens bleeding is also helpful for her iron deficiency. Her iron deficiency has no clear cause on the chart, and her occult blood test was negative.
- **Drug interactions.** None of her current drugs clearly interact with combined hormonal contraceptives. I will confirm with pharmacy, and I will tell her to take iron and levothyroxine separately because iron blocks levothyroxine absorption.
- **Spironolactone.** I would add it for hirsutism only if she is on reliable contraception, because of teratogenic risk.
- **Metformin.** I would consider it for her prediabetes, in coordination with her PCP, not as a substitute for endometrial protection.

**Also:**
- **Lifestyle.** A 5–10% weight loss can restore ovulation. She is already referred to the weight-management program and nutrition class.
- **Treat the other findings:**
  - Continue levothyroxine and recheck TSH in 6 weeks.
  - Complete H. pylori therapy and repeat the test 4 weeks after finishing.
  - Continue iron and B12.
- **Screening.** PCOS carries a higher risk of type 2 diabetes, dyslipidemia, sleep apnea, depression and anxiety. She will complete the PHQ and GAD screens already planned, and I will ask about snoring.
- **Fertility.** I will ask about pregnancy plans, since this changes the treatment choice.

**Counseling.** I will explain that fewer than 4 periods a year is not harmless, why a withdrawal bleed matters, and that PCOS is only provisional until her thyroid and the new labs are done. I will tell her to call me for any heavy bleeding or if she is pregnant.

**Follow-up.** I will see her in 6–8 weeks, after the labs, the ultrasound, repeat TSH and the withdrawal bleed.

## 5. Summary

PCOS (E28.2) is the working diagnosis. She has oligomenorrhea, hirsutism and reportedly polycystic ovaries. PCOS cannot be confirmed until her uncontrolled hypothyroidism is corrected and non-classic CAH and androgen-secreting tumors are excluded. I ordered LH, DHEA-S, 17-OHP and SHBG with free testosterone. The treatment priority is regular uterine withdrawal bleeding. I will use a progestin to induce a bleed, then a combined hormonal contraceptive if she has no contraindications. A cyclic progestin or a levonorgestrel IUD are the alternatives.