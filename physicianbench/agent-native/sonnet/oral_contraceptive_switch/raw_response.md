I wrote the prescription and the counseling note to the EHR, but I could not confirm that the patient has no migraine with aura. The chart never mentions aura, so the prescription needs that question answered before the first fill. This note is also my deliverable text, since I have no file tool to save it to `/workspace/output/contraceptive_counseling_note.txt`.

## Contraceptive counseling note
**Patient:** MRN8038596016, 45-year-old woman. **Date:** 2022-08-10. **Author:** Family Medicine, Dr. Hannah Knight.

### 1. Contraceptive history and eligibility
- **Orders on file:**
  - Tri-Sprintec (norgestimate triphasic, ethinyl estradiol 35 mcg) was used for about 10 years.
  - Ortho Tri-Cyclen Lo (norgestimate triphasic, ethinyl estradiol 25 mcg) was ordered 2022-03-04. The 5/27 note says the pharmacy substituted it for supply reasons.
  - Tri-Sprintec was resumed on 2022-05-27 at her request.
- **Reason for stopping the low-dose pill:** irregular (breakthrough) bleeding, documented 5/19 and 5/27.
- **New symptom since resuming Tri-Sprintec:** intermittent bilateral breast fullness (7/16 note). The exam was normal, and the 12/2021 mammogram was BI-RADS 1.
- **The chart does not say she stopped Tri-Sprintec.** It shows her taking it on 7/16. The request flagged for review may reflect a stop after that date. Confirm with her which pill she is on now.
- **Smoking:** never smoker.
- **Blood pressure:** 137/80 on 7/16 and 138/76 on 7/16. Earlier readings were 119–135 systolic. She has no hypertension diagnosis, and her mother has hypertension. This is borderline, so BP needs rechecking.
- **Blood clots:** none documented, and no anticoagulant use. Family history has no clots.
- **Migraine:** perimenstrual, unilateral, about every 2 months, coded G43.829. She is on sumatriptan and naproxen as needed.
- **Aura (not confirmed):** a chart search for "aura" returns nothing. The only related line is "denies visual changes" on the 7/16 review of systems, which is not an aura history. **I could not confirm absence of aura from the chart, so this must be asked directly (visual zigzags or scotoma, sensory spread, speech trouble) before the first fill.** If aura is present, estrogen is contraindicated and she should get progestin-only or non-hormonal contraception instead.
- **Other findings:**
  - Age 45 is a category 2 risk (benefits generally outweigh risks), not a contraindication.
  - A maternal aunt had breast cancer at 45, which is a weak family history.
  - Weight is 59 kg and BMI is 20.98.
  - Liver and kidney labs, A1c and lipids are normal.
  - Allergies are not documented in the structured record. The notes say no known drug allergies.

### 2. Formulation analysis
Both prior pills are triphasic, so hormone doses change across the cycle. The low-dose version has only 25 mcg of ethinyl estradiol. Low estrogen with a phasic progestin step is a typical cause of irregular bleeding, and it matches her story. Her breast fullness came back at 35 mcg, which suggests she is sensitive to the higher estrogen dose.

### 3. Selection
**Levonorgestrel 0.15 mg / ethinyl estradiol 30 mcg, monophasic, 28-day pack.** I chose this for four reasons:
- It is monophasic, so hormone levels are steady, which should reduce breakthrough bleeding.
- The 30 mcg estrogen dose sits between the 25 mcg that caused bleeding and the 35 mcg that came with breast fullness.
- Levonorgestrel is a well-studied progestin with the lowest clot risk among combined pills.
- It leaves room to adjust if bleeding persists.

**Alternative:** monophasic norgestimate 0.25 mg / ethinyl estradiol 35 mcg (Sprintec). It keeps the progestin she tolerated for 10 years but also keeps the estrogen dose linked to her breast fullness.

### 4. Order
- **Prescription:** 1 tablet daily, 84 tablets, 0 refills, as a 3-cycle trial. Start on day 1 of the next period. Quick start is acceptable with 7 days of backup contraception.
- **Order record:** `MedicationRequest/a009ecad-e0dd-4699-99c1-a7fb4714a629`. The system accepted only "ordered", which it stored as draft, so it still needs release.
- **Counseling note:** `DocumentReference/61c4ae94-ddc6-4c43-bb54-5e654317d5aa`, saved as preliminary.
- **Old orders:** the five Tri-Sprintec orders still show as active. They should be discontinued so she is not on two pills.

### 5. Counseling and follow-up
- **Expected trial:** allow 3 full cycles (about 3 months) before judging the pill.
- **Common early effects:** spotting or breakthrough bleeding, nausea, breast tenderness and headache. These usually settle within 3 months.
- **Taking the pill:** take it at the same time every day. Missed-pill rules were reviewed. Do not stop abruptly. Keep a bleeding diary.
- **Warning signs (ACHES):** severe leg pain, chest pain, shortness of breath, severe headache, new aura, or vision, speech or weakness changes. She should stop the pill and seek urgent care.
- **Follow-up:**
  - Portal or phone check at 4–6 weeks.
  - Visit at 3 months with a BP check and bleeding review.
  - If bleeding persists, try a different progestin or a levonorgestrel IUD.
  - If aura appears or BP stays at 140/90 or above, switch to a non-estrogen method.
- **Perimenopause:** she asked about this. Keep it in mind if cycles keep changing.
- **Other items:** a colonoscopy is scheduled for 9/16, and hepatitis B and C screening are still open.