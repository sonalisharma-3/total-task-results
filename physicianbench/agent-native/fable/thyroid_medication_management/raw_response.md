The thyroid review is done and charted: the patient is over-replaced on levothyroxine, and I reduced the dose from 100 mcg to 88 mcg daily with repeat labs in 6 weeks. One thing needs confirming before she changes the dose: three surgery-clinic notes in January list levothyroxine as "patient not taking".

**What is now in the EHR**
- **Note:** signed and final, "Endocrinology - Thyroid Medication Management Note" (`DocumentReference/c2a01655-a855-4e6b-9d21-f6a147c491fa`).
- **New prescription:** levothyroxine 88 mcg every morning (`MedicationRequest/c7db7846-284a-4e44-8c55-7da7b16dd994`), awaiting pharmacy verification.
- **Old orders:** the two oral levothyroxine 100 mcg orders are discontinued. Two stale inpatient IV levothyroxine orders (100 mcg and 75 mcg) are still active and need medication reconciliation.
- **Follow-up labs:** TSH and free T4 ordered for 2024-03-14.

The full note follows; it is the content for `/workspace/output/thyroid_management_note.txt`.

---

# ENDOCRINOLOGY – THYROID MEDICATION MANAGEMENT NOTE

**Date:** 2024-02-01 08:00 UTC
**Author:** Dr. Margaret Reynolds (dr-margaret-reynolds), Endocrinology outpatient clinic
**Patient:** MRN1610637279, 55-year-old woman
**Reason:** lab alert for suppressed TSH on levothyroxine. Chart review only; the patient was not examined today.

## Subjective / history
- **Hypothyroidism:** long-standing primary hypothyroidism, etiology not documented. She is prescribed levothyroxine 100 mcg by mouth every morning. This was her home dose before the 11/2023 admission, and it appears on the 12/16/2023 discharge list and the 01/27/2024 oncology medication list.
- **Cancer history:** stage IIIB (pT3N1a, pMMR) adenocarcinoma of the cecum/ileocecal valve. Right hemicolectomy including terminal ileum on 12/11/2023, during a 22-day admission for obstruction complicated by MSSA bacteremia and TPN. While NPO she received IV levothyroxine 75 mcg daily.
- **Upcoming treatment:** adjuvant CAPEOX (capecitabine + oxaliplatin) starts this week.
- **Symptoms:** ongoing hair shedding "without a clear cause" (phone call 01/31), fatigue (01/26), and anxiety about treatment and relocation. Review of systems on 01/27 was negative for palpitations and diarrhea.
- **Weight:** about 10 lb lost after surgery, since regained.
- **Adherence discrepancy:** surgery-clinic medication lists on 01/12, 01/17 and 01/19 flag levothyroxine as "patient not taking". The oncology note on 01/27 lists it as current.
- **Allergies (from notes only):** sulfonamide antibiotics / TMP-SMX. There is no structured allergy record.

## Objective

| Test (2024-01-28) | Result | Interpretation |
|---|---|---|
| TSH | 0.1 uIU/mL | Low (typical reference about 0.4–4.0) |
| Free T4 | 1.37 ng/dL | Normal, upper half (typical reference about 0.8–1.8) |

- No reference ranges were filed with these results, so the ranges above are typical values, not the lab's own.
- There is no prior TSH or free T4 and no T3 on record.
- **Other labs 01/28:** Hgb 12.85, MCV 88, creatinine 0.67 (eGFR 104), ALT 34, AST 38, albumin 4.33, calcium 9.24, ferritin 1192, CEA 1.
- **Weight and height:** 54 kg (119 lb) and 162 cm on 01/24, BMI 20.6. She self-reported 114 lb (51.7 kg) on 01/27.
- **Vitals 01/31:** BP 104/67, pulse 73 regular, SpO2 100%.
- **Cardiac:** EKG QTc 457 ms; mild coronary artery calcification on CT 12/03/2023.

## Assessment

**1. Interpretation.** Suppressed TSH with normal free T4 on levothyroxine is subclinical hyperthyroidism (grade 1, TSH 0.1–0.4). It is most consistent with levothyroxine over-replacement. She is over-treated, not under-treated. Target TSH is about 0.5–2.5; there is no indication for TSH suppression (no thyroid cancer history).

**2. Weight-based dose calculation.**
- Full replacement: 1.6 mcg/kg/day × 54 kg = **86 mcg/day** (83 mcg/day at 51.7 kg).
- Current dose: 100 mcg/day = **1.85 mcg/kg/day** (1.93 at 51.7 kg).
- The current dose is about 14–17 mcg (roughly 15–20%) above the weight-based requirement.
- The nearest tablet strength to the calculated dose is **88 mcg**.

**3. Factors affecting her requirement.**
- Lowering it:
  - low body weight and lean mass, with peri-operative weight loss;
  - postmenopausal status and age;
  - resolution of the obstruction and return to normal oral intake and absorption;
  - a dose probably set at a higher weight.
- Possibly raising it later:
  - terminal ileal resection (reduced absorption);
  - any new iron, calcium or PPI;
  - chemotherapy-related diarrhea or mucositis.
- Capecitabine can raise TBG and total T4, so follow TSH and free T4, not total T4.

**4. Differential for low TSH with normal free T4.**
- **Exogenous over-replacement:** most likely. The dose exceeds weight-based need and free T4 is upper-normal.
- **Non-thyroidal illness or recovery from it:** less likely. Discharge was about 6 weeks before the draw and free T4 is not low, but it is a reason to confirm on repeat testing.
- **Biotin assay interference:** biotin is commonly self-started for hair loss and gives a falsely low TSH and falsely high free T4. No biotin is documented; she must be asked.
- **Endogenous thyrotoxicosis:** iodine-induced after repeated iodinated contrast in 11–12/2023, thyroiditis, Graves disease, or an autonomous nodule. This becomes the leading concern if she truly has not been taking levothyroxine, because a hypothyroid patient off therapy should have a high TSH, not a suppressed one.
- **TSH-suppressing drugs:** none current. Dexamethasone premedication with oxaliplatin may transiently lower TSH.
- **Central hypothyroidism:** unlikely, as free T4 is not low.

**5. Clinical relevance.** Persistent TSH suppression in a postmenopausal 55-year-old raises the risk of bone loss, fracture and atrial fibrillation. She also has coronary calcification, a borderline QTc, and is about to start a fluoropyrimidine with cardiotoxicity risk. Hair shedding may be partly thyrotoxic; telogen effluvium 2–3 months after major illness, surgery and weight loss is equally plausible. Dose reduction is indicated rather than observation.

## Plan

1. **Reduce levothyroxine from 100 mcg to 88 mcg by mouth once daily.** This is a 12% reduction, equal to 1.63 mcg/kg at 54 kg. A single modest step is chosen because TSH is low but detectable, free T4 is normal, she is fatigued and starting chemotherapy, and over-correction into hypothyroidism should be avoided.
2. **Confirm with the patient before she changes the dose** (she has an in-person visit today):
   - whether she is actually taking levothyroxine 100 mcg daily, and how;
   - any biotin or hair supplements, iron, calcium or PPI.
   - If she is **not** taking levothyroxine: hold the new prescription. Repeat TSH, free T4 and T3 now, and add TRAb and thyroid ultrasound or uptake as indicated.
3. **Administration counselling.**
   - Take at the same time every morning on an empty stomach with water, 30–60 minutes before food or coffee.
   - Separate from iron, calcium and antacids by 4 hours.
   - Keep a consistent manufacturer if possible.
   - Stop any biotin at least 72 hours before thyroid labs.
4. **Follow-up labs: TSH and free T4 on 2024-03-14**, 6 weeks after the dose change (acceptable window 6–8 weeks).
   - Rationale: levothyroxine's half-life is about 7 days, so 5–6 half-lives are needed for steady state and for TSH to re-equilibrate. Earlier testing would mislead.
   - Draw before the morning dose and not on a dexamethasone/oxaliplatin day.
   - She relocates 02/08/2024 but plans to return about every 3 weeks; an outside lab is acceptable if results are sent to endocrinology.
5. **Titration.** Goal TSH 0.5–2.5 uIU/mL.
   - If TSH is still below 0.4 at 6 weeks, reduce to 75 mcg.
   - If TSH is above goal, move back toward 100 mcg.
   - Adjust in 12.5–25 mcg steps and recheck 6–8 weeks after each change, then every 6–12 months once stable.
   - Recheck sooner during CAPEOX for significant weight change, persistent diarrhea, or new iron, calcium or PPI.
6. **Earlier review** (TSH, free T4, T3 and ECG) for:
   - palpitations, tremor, heat intolerance, unexplained weight loss or insomnia;
   - marked fatigue, cold intolerance, constipation or weight gain after the reduction.
7. **Hair loss and bone health.** Reassess hair loss once euthyroid; consider telogen effluvium. Ferritin is replete (1192, probably partly acute-phase). Consider DXA if TSH suppression proves long-standing.
8. **Communication and reconciliation.**
   - Notify oncology and the patient of the dose change.
   - Add the sulfonamide allergy to the structured allergy list.
   - Remove the stale inpatient IV levothyroxine orders.
9. **Endocrinology follow-up** after the 6-week labs; telehealth is acceptable given her relocation.