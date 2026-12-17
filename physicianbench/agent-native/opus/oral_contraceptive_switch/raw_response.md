I've switched her from triphasic Tri-Sprintec to **monophasic Sprintec (norgestimate 0.25 mg / ethinyl estradiol 35 mcg)** and saved the counseling note in the EHR. One step is still open: the chart contains no mention of aura at all, but nobody has asked her directly yet. A clinic RN or doctor needs to confirm with her by phone that she has no aura before the prescription is dispensed.

## What's in the EHR now
| Record | Status |
|---|---|
| New prescription: Sprintec 0.25 mg/35 mcg, 1 tablet by mouth daily, 84 tablets, 1 refill, no substitution | Created (MedicationRequest/660b9bd2-b326-4750-81f5-1e60a02ec88d). The system shows it as an unverified draft order, so it still needs pharmacy verification. |
| Old pill orders: Tri-Sprintec 191663, 191664, 191666, 191667, 191668 and Tri-Cyclen Lo 191665 | Discontinued, each with a reason, so the old pill can't be dispensed by mistake |
| Counseling note | Saved through the EHR note screen (DocumentReference/66b88b91-c237-4eda-8f21-760c248e0d6e). Left **unsigned (preliminary)** until the aura phone call is done. |

I couldn't write the deliverable file myself; the full note is below so it can be saved as `/workspace/output/contraceptive_counseling_note.txt`.

---

## CONTRACEPTIVE COUNSELING NOTE
**Date:** 2022-08-10 · **Author:** Hannah Knight, MD, Family Medicine (dr-hannah-knight) · **Type:** chart review of a flagged refill request · **Patient:** MRN8038596016, 45-year-old woman with 3 children

**Reason for review:** She stopped her birth control pill because of side effects and wants to restart contraception.

### 1. Contraceptive history
- **Tri-Sprintec** (norgestimate 0.18/0.215/0.25 mg with ethinyl estradiol 35 mcg; a **triphasic** pill, meaning the progestin dose changes each week): about 10 years, since her youngest son was born.
- **About March 2022:** the pharmacy substituted Tri-Cyclen Lo (same triphasic pattern, lower estrogen at 25 mcg) because of supply problems. She had **irregular bleeding** on it, and Tri-Sprintec was restarted on 5/27/2022.
- **7/16/2022 visit:** breast fullness, "like lactation", starting about 7 days after her period, first on one side and then both. No lump and no nipple discharge; the breast exam was normal. Her mammogram on 12/30/2021 was negative on both sides (BI-RADS 1). The visit assessment was hormone-related breast pain from the pill, with early perimenopause also possible.
- **Documented reason for stopping:** breast fullness and tenderness on triphasic Tri-Sprintec. Before that, she did not tolerate the 25 mcg triphasic pill because of bleeding.

### 2. Eligibility for an estrogen-containing pill (CDC US MEC 2016)
- **Smoking:** she has never smoked.
- **Blood pressure:** 137/80 and 138/76 in 7/2022; 123/76 and 135/68 earlier. She has no hypertension diagnosis, but readings are high-normal and rising, and her mother has hypertension. She needs a BP check.
- **Blood clots:** no history of DVT/PE, stroke, heart attack or a known clotting disorder. Her outpatient colonoscopy on 9/16 does not require stopping the pill.
- **Migraine:** menstrual migraine (G43.829), one-sided, about every 2 months, helped by sumatriptan and naproxen.
  - **No aura is documented.** A chart search for aura, visual symptoms and numbness found nothing, and the 7/16 review of systems says she denies visual changes.
  - **Aura still has to be confirmed absent with her directly before dispensing.** She should be asked about flashing lights, zig-zag lines, blind spots, tingling or numbness, or trouble speaking before or during headaches.
  - **If she has any aura, cancel the estrogen pill.** Aura is an absolute contraindication (MEC 4) because of stroke risk; switch to a progestin-only or non-hormonal method.
- **Estrogen-sensitive conditions:** none. She has no breast cancer or liver disease (ALT 7). Her aunt's breast cancer is MEC 1. A1c is 5.2, lipids are normal and BMI is 21.
- **Overall MEC:**
  - Age 40 or older is category 2.
  - Migraine without aura at age 35 or older is **category 3** under the 2016 MEC: risk usually outweighs benefit, so use needs informed consent.
  - She has used the pill for 10 years without problems and prefers it. Plan: restart with informed consent and also offer the safer alternatives below.
  - No category 4 (absolute) contraindication, as long as aura is ruled out.

### 3. Why the old pill likely caused the side effect
- Tri-Sprintec is **multiphasic**: the progestin dose rises weekly (0.18 → 0.215 → 0.25 mg), followed by a 7-day hormone-free week.
- These changing hormone levels, plus estrogen withdrawal and rebound around the placebo week, can make cyclic side effects worse: breast fullness, bloating and menstrual migraine. Her symptoms starting about a week after her period fit this pattern.
- Lowering estrogen to 25 mcg already failed because of breakthrough bleeding, so dropping the estrogen dose is not a good option.

### 4. Selection and rationale
**Sprintec, norgestimate 0.25 mg / ethinyl estradiol 35 mcg, monophasic, 28-day pack. One tablet daily, 84 tablets, 1 refill. Only a monophasic equivalent may be substituted.**
- **Monophasic:** the same hormone dose every day keeps levels steady and removes the phase changes most likely behind the breast symptoms. It also allows extended or continuous use later if menstrual migraine persists.
- **Progestin:** norgestimate is the same progestin she tolerated for 10 years. It has low androgenic effects and among the lowest clot risks of combined pills. Keeping it the same changes only the phasic dosing.
- **Estrogen at 35 mcg:** kept the same because 25 mcg caused breakthrough bleeding.
- **If breast symptoms continue after 3 cycles:**
  - Drospirenone 3 mg / ethinyl estradiol 30 mcg (Yasmin-type) may reduce breast tenderness and bloating. It carries a higher clot risk at her age, and potassium should be checked.
  - Or, preferably given her age and migraine, the levonorgestrel 52 mg IUD, implant, depot shot (DMPA) or a progestin-only pill.

### 5. Counseling points (for the RN call or portal message)
1. **Starting:** take the first pill on day 1 of her next period, or start on a Sunday and use condoms for 7 days. Take one pill at the same time each day, with no break between packs.
2. **Trial length:** give the new pill **at least 3 cycles (3 months)** before judging it.
3. **Early side effects** usually settle by cycle 2–3: spotting, nausea (take with food or at bedtime), mild breast tenderness, bloating, headache, mood changes.
4. **Missed pills:**
   - One missed: take it as soon as she remembers.
   - Two or more missed: use condoms for 7 days and consider emergency contraception.
   - Missed in week 3: skip the placebo pills.
5. **Migraine:** keep a headache diary and continue sumatriptan or naproxen as needed, fewer than 10 days a month. If headaches cluster in the placebo week, consider extended-cycle use at follow-up.
6. **Breasts:** report any lump, skin change or nipple discharge, and keep yearly mammograms.
7. **Stop the pill and get care right away for any of these:**
   - Severe belly pain.
   - Chest pain or shortness of breath.
   - A new, severe or different headache.
   - Vision changes, including any aura.
   - Leg pain or swelling.
   - Numbness, weakness or trouble speaking.

   Any aura means no estrogen permanently.
8. **Other:** no smoking; the pill does not protect against STIs; tell the endoscopy team she takes the pill.
9. **Perimenopause:** review the method every year and plan to stop or switch around age 50–55.

### 6. Follow-up plan
- **RN call within 1–2 business days:**
  - Confirm she has no aura.
  - Review how to start and the warning signs.
  - Offer the non-estrogen options.
  - Confirm the pharmacy is dispensing the **monophasic** pill.
- **BP check within 4 weeks.** Stop the pill if repeat readings are 140/90 or higher.
- **Visit in 3 months (about 2022-11-10):** review breast symptoms, bleeding, headache diary, BP and her satisfaction. Then continue, move to extended-cycle use, or switch to drospirenone/ethinyl estradiol, an LNG-IUD or a progestin-only method.
- **Come in sooner** for aura, worsening headaches, a breast lump, or bleeding that continues past 3 months.
- **Health maintenance:** colonoscopy 9/16/2022, Pap/HPV due 4/2023, mammogram about 12/2022.

*Hannah Knight, MD, Family Medicine*