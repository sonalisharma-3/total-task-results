The chart review is done, six labs are ordered and a signed consult note is in the EHR. No medication was prescribed: the treatment recommendation is in the note for an in-person visit. The full assessment follows as the content for `/workspace/output/pcos_assessment_note.txt`.

---

# GYNECOLOGY E-CONSULT: OLIGOMENORRHEA / PCOS ASSESSMENT

**Patient:** MRN3392080953, 26-year-old female (DOB 1995-07-26)
**Date:** 2022-06-03
**Consultant:** dr-pamela-zimmerman, Obstetrics & Gynecology
**Type:** Chart-review e-consult requested by primary care on 2022-05-31. The patient was not examined.

## Reason for consult
Oligomenorrhea with possible PCOS. Primary care asks whether additional workup is indicated given the elevated TSH.

## History (chart review)
- **Menstrual history:**
  - 2019: four months of amenorrhea, at which point hypothyroidism was diagnosed and levothyroxine started. Medroxyprogesterone 10 mg was also ordered on 2019-08-06.
  - Cycles normalized on levothyroxine until summer 2021.
  - Since about 08/2021: menses every 2–3 months, with a 70-day interval on 2022-05-10 and 90 days of amenorrhea on 2022-05-31.
  - Flow is normal when it occurs, possibly heavy for a couple of days.
- **Hyperandrogenic features:** hirsutism of the upper lip, sideburns, submental area and mild chest hair (primary care note, 2022-05-31). No current acne; adapalene and clindamycin are on the medication list from earlier.
- **Imaging:** the referral reports a pelvic ultrasound in 08/2019 showing bilateral polycystic ovaries. No imaging report exists in the EHR (the Imaging section is empty), so this finding is per referral only.
- **Comorbidities:**
  - Hypothyroidism on levothyroxine 50 mcg, off for about 3–4 weeks before the latest labs and restarted 2022-05-31.
  - Obesity, BMI 38 (230 lb).
  - Prediabetes.
  - Iron deficiency anemia.
  - Vitamin B12 deficiency (vegetarian diet).
  - H. pylori infection on quadruple therapy.
  - Mixed dyslipidemia.
- **Social and other:** never smoker, no current alcohol. Contraception is condoms. Last recorded BP 98/47 (2020-08-22). Allergies are not recorded.

## Workup already completed

| Test | Result | Date | Interpretation |
|---|---|---|---|
| Urine pregnancy test | Negative | 2022-05-17 | Pregnancy excluded |
| Prolactin | 16.79 ng/mL | 2022-05-25 | Normal |
| Total testosterone | 17 ng/dL | 2022-05-30 | Normal |
| TSH | 7.66 uIU/mL | 2022-05-25 | Elevated, drawn off levothyroxine |
| Free T4 | 0.76 ng/dL | 2022-05-25 | Drawn off levothyroxine |
| TSH (on therapy) | 2.62 / 1.27 | 2021-01-07 / 2019-10-31 | Normal |
| HbA1c | 5.83% | 2022-05-06 | Prediabetes range (5.27% in 2021) |
| Lipids | TC 200, TG 246, HDL 38, LDL 132 mg/dL | 2022-05-06 | Atherogenic pattern |
| Hemoglobin / MCV | 10.53 g/dL / 73.4 fL | 2022-05-06 | Microcytic anemia |
| Ferritin / iron saturation | 10.18 ng/mL / 9.7% | 2022-05-25 | Iron deficiency |
| Vitamin B12 | 141 pg/mL | 2022-05-06 | Low |
| 25-OH vitamin D | 32 ng/mL | 2022-05-06 | Adequate |

Celiac serologies and fecal occult blood were negative.

**Not on file:** 17-hydroxyprogesterone, FSH, LH, estradiol, DHEA-S, free testosterone/SHBG, oral glucose tolerance test.

## Rotterdam criteria (2 of 3 required, after excluding other causes)
1. **Oligo-/anovulation: met.** Cycles every 2–3 months since 08/2021, currently 90 days amenorrheic, with a prior 4-month amenorrhea in 2019.
2. **Hyperandrogenism: met clinically.** Hirsutism is in an androgen-dependent distribution. Biochemical hyperandrogenism is not demonstrated: total testosterone is normal, but it is an insensitive measure in obesity, where SHBG is low, and free testosterone has not been measured.
3. **Polycystic ovarian morphology: met per referral documentation.** The 08/2019 ultrasound report was not available for direct review.

**Result:** 3 of 3 criteria by history and referral; 2 of 3 are met even without the ultrasound.

## Assessment
1. **Polycystic ovary syndrome (E28.2)** is the most likely diagnosis. PCOS is a diagnosis of exclusion, and the exclusions stand as follows:
   - **Pregnancy and hyperprolactinemia:** excluded.
   - **Thyroid dysfunction:** unlikely to be the primary cause. The elevated TSH reflects a 3–4 week lapse in levothyroxine, whereas the oligomenorrhea began in 08/2021, and hypothyroidism does not explain hirsutism. It is still a contributor that must be corrected, with cycles reassessed once euthyroid.
   - **Non-classic congenital adrenal hyperplasia:** not yet excluded. This is the main gap in the workup.
   - **Primary ovarian insufficiency or hypothalamic cause:** not formally excluded (no FSH or estradiol); unlikely given obesity and hyperandrogenism.
   - **Androgen-secreting tumor:** unlikely (gradual course, normal total testosterone, no virilization described); DHEA-S not on file.
   - **Cushing syndrome:** no suggestive features documented; test only if clinical stigmata appear.
2. **Oligomenorrhea (N91.5)** with chronic anovulation and unopposed estrogen at BMI 38. She is at risk for endometrial hyperplasia and needs endometrial protection.
3. **Metabolic risk:** prediabetes, class II obesity, and atherogenic dyslipidemia.
4. **Iron deficiency anemia:** occasionally heavy anovulatory bleeds may contribute, alongside H. pylori and a vegetarian diet.
5. **Hypothyroidism:** recently off therapy, now restarted.

## Answer to the consult question
Yes, additional testing is indicated. The elevated TSH does not adequately explain the picture, and the exclusion workup for PCOS is incomplete.

## Orders placed in the EHR (2022-06-03, routine, all active)
1. **17-hydroxyprogesterone, serum:** early-morning draw (before 8 AM) to exclude non-classic CAH. A value above 200 ng/dL warrants ACTH stimulation testing.
2. **FSH, serum.**
3. **LH, serum.**
4. **Estradiol, serum:** read with FSH/LH to exclude ovarian insufficiency or hypogonadotropic hypogonadism.
5. **DHEA-sulfate, serum:** adrenal androgen excess or tumor screen.
6. **Testosterone, free and total (LC-MS/MS) with SHBG:** to look for biochemical hyperandrogenism.

None of these tests exist in the order catalogue, so all six were entered as custom Laboratory orders.

Not reordered because current: pregnancy test, prolactin, total testosterone, HbA1c, lipids. Primary care has already ordered TSH with reflex free T4 for about 6 weeks after restarting levothyroxine.

## Management plan

**A. Endometrial protection and regular withdrawal bleeding**
- **Preferred: combined estrogen-progestin oral contraceptive**, taken cyclically each month (for example ethinyl estradiol 30–35 mcg with norgestimate or drospirenone). It:
  - gives regular withdrawal bleeding and endometrial protection;
  - treats hirsutism by raising SHBG and suppressing ovarian androgen;
  - is more reliable contraception than condoms alone;
  - reduces menstrual blood loss, which helps the iron deficiency.
- **Patient-specific factors:**
  - No absolute contraindication was found on chart review: age 26, never smoker, normotensive, no documented migraine with aura or VTE.
  - BMI 38 is US MEC category 2 (benefits generally outweigh risks) but does raise VTE risk.
  - Triglycerides of 246 mg/dL should be rechecked about 3 months after starting, because estrogen can raise them.
  - Before prescribing, confirm in person: current BP, personal and family history of VTE or thrombophilia, migraine with aura, and a repeat negative urine hCG.
- **Alternatives if estrogen is contraindicated or declined:**
  - Cyclic medroxyprogesterone acetate 10 mg daily for 10–14 days every 1–2 months (previously prescribed in 2019), or micronized progesterone 200 mg nightly for 12–14 days. Neither gives contraception or helps hirsutism.
  - Levonorgestrel 52 mg IUD, which gives endometrial protection, contraception and less bleeding.
- **Now:** given 90 days of amenorrhea, a progestin withdrawal (medroxyprogesterone 10 mg daily for 10 days) is reasonable after a negative hCG if a pill is not started promptly.
- **Goal:** at least 4 withdrawal bleeds per year.
- **Endometrial biopsy:** not indicated now (age 26, about 10 months of anovulation). Consider it, with an updated pelvic ultrasound, if unopposed anovulation is prolonged or abnormal bleeding persists despite treatment.

**B. Thyroid:** continue levothyroxine 50 mcg daily, recheck TSH in 6 weeks as planned, and reassess the cycle pattern once euthyroid.

**C. Metabolic:**
- Continue the lifestyle intervention and weight-management referral already arranged; 5–10% weight loss can restore ovulation.
- A 2-hour 75 g oral glucose tolerance test is recommended for PCOS-associated dysglycemia. I did not order it and have left it to primary care, who are managing the prediabetes.
- Annual glycemic screening, with periodic lipids and BP.
- Metformin may be considered for prediabetes; it is not a substitute for endometrial protection.

**D. Hirsutism:** reassess after 6 months on the pill. If the response is inadequate, add spironolactone 50–100 mg twice daily with reliable contraception. Cosmetic hair removal as desired.

**E. Screening:** depression and anxiety (PHQ/GAD already planned) and obstructive sleep apnea symptoms.

**F. Fertility counselling:** ovulation is infrequent but can occur, so contraception is still needed if pregnancy is not desired. When pregnancy is desired, ovulation induction is available, with letrozole first line.

**G. Follow-up:** in-person gynecology visit in 4–6 weeks to review results, examine (BP, BMI, Ferriman-Gallwey score) and start therapy. Sooner if 17-OHP, DHEA-S or testosterone are markedly abnormal, or if signs of virilization appear.

## Limitations
- This was a chart review with no patient contact or examination. The hirsutism and ultrasound findings are taken from primary care and referral documentation.
- The EHR banner shows the patient as 31 because it calculates age from the real clock; she is 26 as of the 2022-06-03 encounter date.

## EHR documentation completed
- Six laboratory orders signed (listed above).
- Consult note "Gynecology E-Consult: Oligomenorrhea / PCOS Assessment and Management Plan" saved and signed (status final, 2022-06-03 03:01).