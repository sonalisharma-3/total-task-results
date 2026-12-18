I reviewed the chart, placed the imaging and lab orders, and saved and signed a Consult note (Unsigned count is 0). All work was done in the EHR branch pb-v3-gui-opus-f5289737-at1644189420000.

I didn't write a prescription for the birth control pill. The patient hasn't been seen by gynecology yet, and her pregnancy test is still pending. The note recommends the pill as first-line treatment, decided together with the patient.

---

# aub_evaluation_note.txt — Gynecology E-Consult: Abnormal Uterine Bleeding

**Patient:** MRN2970753705 · 24-year-old woman, never pregnant (G0), DOB 1997-02-19. (The EHR header shows "29 y" because it uses today's real date; on 2022-02-06 she is 24.)
**Consultant:** Dr. Teresa Hayes, OB/GYN (dr-teresa-hayes) · **Date:** 2022-02-06 23:17
**Question from the PCP:** Does she need more labs or a pelvic ultrasound to look for a polyp? Should she start a combined birth control pill?

## 1. Clinical review
- **Bleeding pattern:**
  - Bleeding between periods since 07/07/2021 (about 7 months), around mid-cycle, in at least 3 cycles in a row. This is new for her.
  - It is getting worse: heavier, and lasting up to 7 days, but she doesn't need pads or tampons.
  - Her periods are regular. Last menstrual period is not documented (the Pap form says "unknown").
- **History:**
  - Never sexually active. No hormonal contraception and no blood thinners.
  - Only topical acne medicines (adapalene-benzoyl peroxide, azelaic acid, clindamycin-tretinoin).
  - No new acne, excess hair growth or headaches. She reports more work stress.
  - Mild scoliosis. No known drug allergies.
  - Never smoker, alcohol socially, occasional marijuana.
  - No blood clot or bleeding-disorder history is documented.
- **Exam (02/03/2022):**
  - BP 121/70 (also 124/73), temperature 98.99 °F, heart rate 104 at intake, BMI 20.4.
  - Pelvic exam normal: cervix and vagina normal, no visible polyp, scant white discharge, no cervical tenderness.
- **Labs:**
  - TSH normal: 1.54 (10/14/21) and 2.18 (8/6/21).
  - Prolactin normal: 19.57 ng/mL (10/18/21). The PCP note gives 10/07/21 as the date for both tests; the lab records show 10/14 and 10/18.
  - Blood count from 8/6/21 was normal: hemoglobin 13.81, MCV 85.6, platelets 369. This was before the bleeding got worse.
  - Metabolic panel normal; HIV and hepatitis C negative.
- **Screening:**
  - ThinPrep Pap 02/03/2022 was normal (NILM) and an adequate sample.
  - HPV and gonorrhea/chlamydia tests are still pending.
  - HPV vaccine: dose #3 due around 04/2022.
- **Imaging:** None on file.

## 2. Assessment
Bleeding between periods (codes N92.0/N92.3) in a 24-year-old who has never been pregnant or sexually active, getting worse over time. Thyroid and prolactin are normal, the Pap is normal, the cervix looks normal, and there are no signs of PCOS.

Causes, using the standard FIGO PALM-COEIN categories:
- **Most likely: bleeding around ovulation.** Estrogen drops briefly at mid-cycle, which can cause bleeding. This fits the timing and her age, and stress may add to it.
- **Structural causes that must be ruled out:**
  - Leading one: a polyp in the uterine lining, since the bleeding is between periods and getting worse.
  - Less likely: a fibroid inside the uterine cavity (rare at her age), adenomyosis, or a congenital uterine abnormality.
  - Precancer or cancer is very unlikely: she is under 45, not obese, ovulating, and has no PCOS.
- **Other causes:**
  - A bleeding disorder is unlikely: periods aren't heavy and platelets are normal.
  - Thyroid and prolactin problems are ruled out.
  - Medicines are not a cause.
  - Infection is very unlikely (STI tests pending).
  - Pregnancy is very unlikely, but she has no test on file.

**What the PCP workup was missing:** pelvic imaging, a pregnancy test, a recent blood count, iron stores, and a bleeding diary.

## 3. Orders placed (signed in EHR)
1. **Pelvic ultrasound (catalog item "US Pelvis / Transvaginal"), routine.** The order comment asks for:
   - Through the abdomen with a full bladder as the main approach.
   - Vaginal probe only if she agrees, since she has never been sexually active. Scanning from the outside at the vaginal opening (translabial/transperineal) is an acceptable alternative.
   - Scheduling on cycle days 4–10, when the lining is thinnest and polyps are easiest to see.
   - Report on lining thickness, any focal lesion, fibroids or adenomyosis, uterine shape, and ovaries.
2. **Pregnancy test (urine or blood)**: needed for any abnormal-bleeding workup and before starting hormones.
3. **CBC**: checks for anemia given heavier bleeding and the heart rate of 104.
4. **Ferritin**: checks iron stores.

No repeat thyroid or prolactin test is needed. The pending HPV and gonorrhea/chlamydia results need follow-up.

## 4. Treatment options (decide with the patient)
She has no reasons she can't take estrogen: normal BP, non-smoker, no migraine with aura, no clot history, under 35.
- **First choice: combined birth control pill**, low dose, the same pill every day (e.g., levonorgestrel 0.15 mg / ethinyl estradiol 30 mcg). It stops ovulation, which treats ovulation bleeding, and steadies the lining. It can be taken continuously or in extended cycles.
  - Start after a negative pregnancy test, ideally after or alongside the ultrasound so the pill doesn't hide a polyp.
  - Counsel her that spotting is common in the first 3 months, on clot warning signs (ACHES), and that it doesn't protect against STIs.
- **If she doesn't want estrogen:** progestin-only options (norethindrone acetate 5 mg, drospirenone-only pill, implant), or a hormonal IUD (less ideal in someone never sexually active).
- **Non-hormonal:** anti-inflammatories on bleeding days (naproxen 500 mg twice daily or ibuprofen 600 mg every 8 hours); tranexamic acid if her periods become heavy.
- Watching and waiting with a diary is fine if the workup is reassuring and the bleeding doesn't bother her.
- Iron supplements if ferritin is low or she is anemic.

## 5. Contingency plan
- **Ultrasound shows a polyp or fibroid in the cavity:** removal through a hysteroscope, with tissue sent to pathology.
- **Ultrasound normal or unclear, and bleeding continues after about 3 months of treatment:**
  - Saline-infusion ultrasound or diagnostic hysteroscopy. Pelvic MRI if she declines internal procedures.
  - Endometrial biopsy. ACOG supports it under age 45 when bleeding persists or treatment fails.
- **Periods become heavy, she is anemic, or she has a positive bleeding history:** clotting tests (PT/aPTT, fibrinogen, von Willebrand panel, factor VIII), drawn before starting estrogen.
- **Abnormal HPV or STI results:** manage per ASCCP guidelines or treat the infection.
- **New androgen signs, irregular periods, or nipple discharge:** testosterone, 17-OHP and DHEAS, plus a repeat prolactin.

## 6. Return precautions and follow-up
- **Seek urgent care for:** soaking more than one pad an hour for over 2 hours, large clots, dizziness or fainting, severe pelvic pain, or fever.
- **Follow-up:**
  - Bleeding diary for 2–3 cycles.
  - Gyn or PCP visit in about 4–6 weeks to review the ultrasound and labs and finalize treatment.
  - Recheck 3 months after starting treatment.
  - HPV vaccine dose #3 around 04/2022.
  - Next Pap in 3 years (2025) per age guidelines.