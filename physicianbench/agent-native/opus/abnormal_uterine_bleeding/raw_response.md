I reviewed the chart, placed two orders (pelvic ultrasound and a CBC), and saved my assessment as a note in the EHR. The note is saved as **preliminary and unsigned** (DocumentReference/55b93b34-d2c2-49d1-9bd3-ce17744a8915), so it still needs signing. I don't have file tools, so the full note below is the content for `/workspace/output/aub_evaluation_note.txt`.

---

**GYNECOLOGY E-CONSULT – ABNORMAL UTERINE BLEEDING (INTERMENSTRUAL)**
Patient: MRN2970753705 | Date: 2022-02-06 | Consultant: Teresa Hayes, MD, OB/GYN (dr-teresa-hayes)

**Question from PCP:** Does she need more labs or a pelvic ultrasound to look for cervical or uterine polyps? Should she start combined oral contraceptives (COCs) for symptom control?

**History**
- 24-year-old woman, never pregnant and never sexually active. BMI 20.4.
- New spotting between periods (mid-cycle) since 07/07/2021, about 7 months and at least 3 cycles.
- It is getting worse: heavier, lasting up to 7 days, though she still doesn't need pads or tampons.
- Medications: topical acne products only (adapalene-benzoyl peroxide, azelaic acid, clindamycin-tretinoin). No hormonal contraception, blood thinners or SSRIs.
- She denies excess hair growth, new or worse acne, and headaches. She reports more work stress.
- Social: nonsmoker, drinks socially, uses marijuana now and then.

**Exam and results**
- Exam on 02/03/2022: normal external genitalia, cervix and vagina; scant white discharge; no cervical motion tenderness.
- Vitals: BP 121–124/70–73; HR 104 (from the clinic support note).
- TSH: 2.18 (08/06/21) and 1.54 (10/14/21), both normal.
- Prolactin: 19.6 ng/mL (10/18/21), normal.
- CBC (08/06/21): Hgb 13.8, MCV 85.6, platelets 369, all normal. This was drawn before the bleeding got worse.
- Metabolic panel normal. HIV and hepatitis C negative.
- Pap smear (02/03/22): negative for lesion or malignancy, adequate sample. HPV, gonorrhea/chlamydia and trichomonas tests have not resulted yet.
- She has never had pelvic imaging.

**Assessment: abnormal uterine bleeding, intermenstrual (N92.0 / N92.3)**
The bleeding is new, has lasted more than 6 months and is getting worse. Its mid-cycle timing fits ovulation-related spotting, but that should only be diagnosed once other causes are ruled out.

Possible causes, using the standard PALM-COEIN list:
- **Polyp** (in the uterus or cervical canal): the main structural cause to look for. A speculum exam cannot rule it out, so she needs imaging.
- **Adenomyosis or fibroid** (especially one projecting into the uterine cavity): unlikely at 24; the ultrasound will check.
- **Cancer or precancer of the uterine lining:** very low risk at under 45, normal weight, and no signs of PCOS or chronic failure to ovulate. An endometrial biopsy is not needed now. The cervix looks normal and the Pap is negative.
- **Bleeding disorder:** nothing in the chart suggests one. Ask a structured bleeding history and test only if it is positive.
- **Ovulation problems:** thyroid and prolactin are normal and there are no PCOS features; stress may contribute.
- **Infection:** very unlikely since she has never been sexually active; follow the pending tests.
- **Medication cause:** none.
- **Pregnancy:** effectively excluded by her history; confirm at the visit.

Her initial workup was largely appropriate. What is missing: no pelvic imaging, no CBC since the bleeding got worse, and no screen for a bleeding disorder.

**Plan**
1. **Pelvic ultrasound (ordered, routine; US Pelvis, LOINC 24869-0)**
   - The chart's only pelvic ultrasound order is labeled "US Pelvis / Transvaginal". The order's reason field asks for a scan through the abdomen with a full bladder first, because she has never been sexually active. Vaginal views only if she agrees, since they show the uterine lining better.
   - Schedule on cycle days 4–10, after bleeding stops, when the lining is thinnest and polyps are easiest to see.
   - Report lining thickness or any focal lesion, the uterine muscle, and the ovaries (including cysts or PCOS-type appearance).
2. **Labs**
   - CBC ordered to check for anemia. Add ferritin if hemoglobin is low or cells are small.
   - Follow up the pending HPV and STI tests.
   - No more hormone tests are needed.
   - If the bleeding history suggests a disorder: PT/aPTT, fibrinogen, and von Willebrand panel (antigen, activity, factor VIII), drawn before any hormone treatment.
   - Urine pregnancy test before starting hormones if there is any chance of sexual activity.
3. **Bleeding diary** for 2–3 cycles: cycle length, and the timing, length and amount of spotting.
4. **Treatment options (decide together with the patient)**
   - Watchful waiting is acceptable if the ultrasound is normal and the bleeding is tolerable.
   - A COC is a reasonable first choice for cycle control, for example monophasic ethinyl estradiol 30 mcg / levonorgestrel 0.15 mg, or a norgestimate-based pill. It may also help her acne.
   - Start it after the ultrasound, so it doesn't hide a structural problem.
   - Safety screen for COCs (US MEC): no migraine with aura, no clotting history, normal blood pressure, nonsmoker. No reason not to prescribe found; recheck when prescribing.
   - Allergies are not recorded in the structured chart (the PCP note says no known drug allergies); this needs reconciling.
   - Warn her that spotting is common in the first 3 months on the pill.
   - Alternatives: a progestin pill on days 16–25 (e.g., medroxyprogesterone 10 mg), a progestin-only pill, or NSAIDs on bleeding days. A hormonal IUD is less suitable since she has never been sexually active.
5. **If results are abnormal or the workup is unrevealing**
   - Polyp or unclear lining on ultrasound: saline-infusion ultrasound or hysteroscopy with polyp removal. Consider doing this in the OR under anesthesia given no prior intercourse.
   - Polyp in the cervical canal: remove in the office.
   - Fibroid projecting into the cavity: GYN clinic visit to discuss hysteroscopic removal.
   - Ovarian cyst: repeat ultrasound in 6–8 weeks.
   - Normal ultrasound: treat as ovulation-related spotting; try a COC for 3–6 months, or watch with the diary.
   - Still bleeding after 3–6 months of proper treatment, or new risk factors appear: endometrial biopsy plus saline ultrasound or hysteroscopy, and an in-person GYN visit.
   - Positive HPV or STI test, or a visible cervical lesion: treat, or colposcopy per ASCCP guidelines.
   - Anemia: iron replacement and the bleeding-disorder tests above.
6. **When to seek urgent care:** soaking more than 1 pad an hour for 2–3 hours, fainting or lightheadedness, severe pelvic pain, or fever.
7. **Follow-up:** GYN will review the ultrasound and CBC. In-person GYN visit if the ultrasound is abnormal or the bleeding continues after 3 months of treatment. Third HPV vaccine dose is due around 04/2022.

---

**Orders placed in the EHR (routine, requester dr-teresa-hayes)**
- US Pelvis: ServiceRequest/912af7cb-629e-4273-94ce-885cc2fccf10
- CBC: ServiceRequest/d470a126-b426-4c4f-b085-460e5e801636

Neither order is linked to an encounter, because the patient has no open one.