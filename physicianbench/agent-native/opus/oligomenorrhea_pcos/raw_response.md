# Gynecology consult: oligomenorrhea and possible PCOS — MRN3392080953

**Done in the EHR (branch pb-v3-an-opus-088f1ae1-at1654225260000):**
- **Order placed:** 17-hydroxyprogesterone, serum, 8 AM draw, routine (ServiceRequest/397a6c61-323f-43aa-83f1-3c9b125cc0aa). The hospital catalogue had no 17-OHP entry, so this is a free-text lab order. It is not linked to an encounter because none is open.
- **Consult note saved and signed** (DocumentReference/b4243167-1d71-4159-a4f7-1c992222c9e8, now final). I checked that the saved text reads back correctly. It has two small typos: "BMI 38 alone us MEC 2" should say "is", and "26yo G" should say "26-year-old woman".
- **Imaging gap:** the August 2019 pelvic ultrasound is on file only as a procedure record (US pelvis, transabdominal + transvaginal, 08/06–08/07/2019). There is no report or images. The polycystic ovary finding comes from the referral and the PCOS diagnosis coded 08/08/2019.

---

## PCOS assessment note (`/workspace/output/pcos_assessment_note.txt`)

**GYNECOLOGY CONSULT – OLIGOMENORRHEA / POSSIBLE PCOS**
Date: 2022-06-03 | Dr. Pamela Zimmerman, OB/GYN | Source: PCP e-consult, 05/31/2022

### 1. History
- **Patient:** 26-year-old woman, born 07/26/1995. Contraception is condoms. No allergy record exists, which is not the same as "no known allergies"; confirm at the visit.
- **Menstrual pattern:**
  - In 2019 she went 4 months without a period. Hypothyroidism was diagnosed about 10/2019, and she had a progestin withdrawal with medroxyprogesterone (Provera) 10 mg in 08/2019.
  - Cycles were regular on levothyroxine until summer 2021.
  - Since 08/07/2021, periods come every 2–3 months. She has had no period for about 90 days (70 days on 05/10).
  - Flow is normal, sometimes heavy for a couple of days.
- **Androgen signs:** hair growth on the upper lip, sideburns, under the chin, and mild chest hair (05/31/2022). No current acne; acne was treated in 2019–2020 with clindamycin gel and adapalene.
- **Other problems:**
  - Hypothyroidism on levothyroxine 50 mcg. She missed 3–4 weeks because of a pharmacy problem; TSH was 7.66 and free T4 0.76 on 05/25/22, and it has been restarted.
  - Obesity: BMI 38, 230 lb.
  - Prediabetes: A1c 5.83% (was 5.27% in 2021).
  - Abnormal lipids: TG 246, HDL 38, LDL about 130.
  - Iron deficiency anemia: Hb 10.5, MCV 73, ferritin 10, iron saturation 9.7%.
  - Low vitamin B12 (141; vegetarian diet).
  - H. pylori, now on quadruple therapy (metronidazole, tetracycline, bismuth, omeprazole).
  - Celiac screen negative.

### 2. Prior workup

| Test | 08/2019 | 05/2022 |
|---|---|---|
| Pregnancy test | Negative (point-of-care urine) | Negative urine hCG (05/17) |
| TSH / free T4 | 8.22 / 0.69 | 7.66 / 0.76 (off levothyroxine) |
| Prolactin | 9.05 | 16.79 (normal) |
| FSH | 4.3 | — |
| Estradiol | 47.6 | — |
| Total testosterone | 23 ng/dL | 17 ng/dL (normal) |
| Free / bioavailable testosterone | 0.6 / 9.1 ng/dL | — |
| Pelvic ultrasound | Bilateral polycystic ovaries (per referral) | — |
| 17-OHP | **Never done** | — |
| A1c / lipids | — | Done (above) |

### 3. Rotterdam criteria (2 of 3 needed, after ruling out other causes)
1. **Irregular or absent ovulation – MET.** Cycles every 60–90+ days, now about 90 days without a period.
2. **Excess androgens – MET on clinical grounds.** She has hirsutism; blood testosterone is normal, which is common in PCOS. A Ferriman–Gallwey hirsutism score should be recorded at the visit.
3. **Polycystic ovaries – MET.** Bilateral, on the 2019 ultrasound.

**Result:** all 3 criteria are met (phenotype A).

**Ruling out other causes:**
- Pregnancy, high prolactin and ovarian failure (normal FSH) are excluded.
- Hypothyroidism is a real contributor. Her cycles returned once it was treated, and it is now undertreated because of the missed doses. It does not explain the hirsutism.
- **Non-classic congenital adrenal hyperplasia (NC-CAH) has not been excluded.** It looks very similar to PCOS, causing irregular periods and hirsutism.
- Cushing's syndrome or an androgen-secreting tumor would be checked only if red flags appear, such as rapid virilization or testosterone above 150–200 ng/dL. Neither is present.

**Impression:** probable PCOS, phenotype A, with hypothyroidism contributing. The diagnosis is final once 17-OHP is normal.

### 4. Completing the workup
- **Ordered:** 17-hydroxyprogesterone, 8 AM draw.
  - Below 200 ng/dL: NC-CAH is excluded.
  - Above 200 ng/dL: refer to endocrinology for an ACTH stimulation test.
- **Coordinate with the PCP:**
  - TSH in 6 weeks on levothyroxine; aim for TSH under 2.5 if she wants pregnancy.
  - 2-hour 75 g glucose tolerance test, as recommended for PCOS. Her A1c already shows prediabetes.
  - Lipids already done.
  - Screen for depression/anxiety (GAD/PHQ already planned) and for sleep apnea.
- **Before starting hormones:** repeat urine or serum hCG.
- **Not needed:** a new ultrasound for diagnosis, AMH, or a routine LH/FSH ratio. DHEA-S only if she shows virilization.
- **Endometrium:** she has risk factors for endometrial overgrowth (obesity, long stretches without ovulation, prediabetes). Get a transvaginal ultrasound for lining thickness, with or without an endometrial biopsy, if:
  - abnormal or heavy bleeding continues,
  - treatment fails to bring on regular bleeds, or
  - bleeding is unexpected.

  Have a low threshold for biopsy given her risk profile.

### 5. Plan to protect the uterus (regular withdrawal bleeds)
1. **First line: combined oral contraceptive.** Ethinyl estradiol 20–30 mcg with levonorgestrel 0.15 mg, one tablet daily. Why it fits her:
   - protects the uterine lining and gives predictable bleeds;
   - treats the hirsutism by raising SHBG and lowering ovarian androgens;
   - provides contraception (she uses condoms only);
   - may lighten heavy flow, which helps her iron deficiency.

   **Safety:**
   - BMI 38 with no other risk factors is CDC category 2 (benefits outweigh risks).
   - Choose levonorgestrel over drospirenone or desogestrel to keep clot risk lower.
   - Before prescribing, confirm she does not smoke and has no migraine with aura, personal or family history of clots, or high blood pressure. Her last BP on file is 98/47 from 2020; recheck it.
   - No meaningful interaction with metronidazole, tetracycline or omeprazole.
   - Estrogen raises thyroid-binding globulin, so recheck TSH after starting; the levothyroxine dose may need adjusting.
2. **If estrogen is contraindicated or she declines:**
   - levonorgestrel IUD 52 mg (best option: protects the lining and provides contraception), or
   - medroxyprogesterone 10 mg by mouth daily for 10–14 days every 1–2 months, at least every 3 months. This does not provide contraception.
3. **Now:** once hCG is negative, medroxyprogesterone 10 mg daily for 10 days can bring on a withdrawal bleed. Start the pill afterward, or Quick Start it the same day.
4. **Lifestyle and metabolic:**
   - Losing 5–10% of body weight can restore ovulation. The non-surgical weight management referral is already placed.
   - Consider metformin, starting at 500 mg and increasing to 1500–2000 mg/day, for prediabetes and weight. It may also help cycles, but it does not protect the uterine lining on its own.
5. **Hirsutism:** reassess after 6 months on the pill. Add spironolactone 50–100 mg if the response is not enough; she must be on reliable contraception because it can harm a developing baby. Cosmetic hair removal as needed.
6. **Future fertility:** counsel that if she wants pregnancy, the first steps are getting her thyroid in range, losing weight, and starting a prenatal vitamin with folate. Letrozole is first-line for inducing ovulation.
7. **Follow-up:** visit in 3 months to review bleeding pattern, BP, weight, the 17-OHP result, and tolerance of treatment.

### Diagnoses
- Oligomenorrhea (N91.5)
- PCOS, probable (E28.2), pending 17-OHP
- Hirsutism (L68.0)
- Hypothyroidism (E03.9)
- Prediabetes (R73.03)
- Obesity, BMI 38 (E66.9 / Z68.38)
- Iron deficiency anemia (D50.9)