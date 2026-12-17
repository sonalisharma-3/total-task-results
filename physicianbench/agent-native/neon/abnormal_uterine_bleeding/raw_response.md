# Gynecology E-Consult: Abnormal Uterine Bleeding (Intermenstrual Spotting) Evaluation

- **Date / Time:** 2022-02-06 23:17 UTC
- **Consulting Physician:** Dr. Teresa Hayes, MD, Obstetrics & Gynecology (`Practitioner/dr-teresa-hayes`)
- **Patient:** `MRN2970753705` | 24-year-old female (DOB: 1997-02-19)
- **Reason for Consult:** Primary care e-consult regarding persistent intermenstrual (mid-cycle) spotting
- **EHR Actions Completed on Branch `pb-mac-an-neon-c3065017`:**
  - **Signed Consult Note:** `DocumentReference/a1df3d42-d246-45c3-ae0f-ba98835159ac` (`docStatus: final`)
  - **Imaging Order Placed:** `ServiceRequest/c39eb675-220f-497c-b7d5-df663afe3e6a` — Pelvic Ultrasound (Transabdominal and Transvaginal with Doppler; LOINC `24865-8`, CPT `76856` / `76830`)

---

## 1. Clinical History & Chart Review

### History of Present Illness
- **Bleeding Pattern & Timeline:** 24-year-old nulligravid female with **persistent intermenstrual (mid-cycle) spotting since 07/07/2021** (~7 months duration as of 02/06/2022).
- **Progression:** Mid-cycle bleeding has occurred over at least three recent cycles and is new for the patient. Since her prior PCP visit (10/14/2021), episodes have become **heavier than before and last up to 7 days**, though bleeding remains light enough that it **does not require pads or tampons**.
- **Reproductive & Hormonal History:**
  - **Not using combined oral contraceptives (COCs)** or any other hormonal contraception/therapy.
  - **Never sexually active** (no prior sexual activity).
  - **Last menstrual period (LMP):** Not documented (listed as unknown on the 02/03/2022 cytology requisition).
- **Pertinent Negatives & Associated Factors:**
  - Denies new or worsening acne, hirsutism, or headaches (no prior headache history).
  - Denies pelvic/abdominal pain (pain score 0/10 at 02/04/2022 visit) and comprehensive review of systems was otherwise negative.
  - Reports **increased work-related stress**.

### Past Medical & Surgical History
- Mild spinal curvature (scoliosis).
- Bilateral wrist pain (04/2021–05/2021; treated with occupational therapy).
- Prior transient malaise and fatigue (08/2021).
- Left-sided tinnitus and dizziness (08/2021–10/2021; audiologic evaluation on 10/18/2021 demonstrated hearing within normal limits bilaterally).
- Past surgical history: Wisdom tooth extraction.

### Medications & Allergies
- **Current Outpatient Medications (topical acne regimen only):**
  - Adapalene-benzoyl peroxide (Epiduo Forte) 0.3-2.5% gel
  - Azelaic acid 15% gel
  - Clindamycin-tretinoin (Veltin) 1.2-0.025% gel nightly to face
  - No systemic medications, hormonal agents, or anticoagulants/antiplatelets.
- **Allergies:** Documented as **"No known drug allergies"** in the 02/04/2022 PCP progress note (`DocumentReference/83073`). *(Note: No structured `AllergyIntolerance` record is currently entered in the EHR; recommend reconciling into the structured allergy table.)*

### Social & Family History
- **Social History:** Single; never smoker; social alcohol use (<1x/week); intermittent marijuana use; no prior sexual activity; increased work-related stress.
- **Family History:** Father with hypertension; maternal grandmother with skin and lung cancers; no family history of coronary artery disease or diabetes. *(No documented family history of venous thromboembolism [VTE], thrombophilia, bleeding disorders, or gynecologic malignancies—confirm directly prior to initiating estrogen-containing therapy.)*

### Vitals & Physical Examination
- **Vitals (02/03–02/04/2022):**
  - Blood Pressure: **121/70 mmHg** (`Observation/83031`), repeat **124/73 mmHg** (Clinic Support Note, `DocumentReference/83076`) — normotensive.
  - Heart Rate: **104 bpm** (mild sinus tachycardia—possibly situational/anxiety during her first pelvic exam; monitor on follow-up).
  - Temperature: **98.99 °F** (`Observation/83030`).
- **Anthropometrics (10/14/2021):** Height 1.6 m (5'3"), Weight 52.2 kg (115 lb 1.3 oz), **BMI 20.39 kg/m²** (normal).
- **Pelvic Examination (02/04/2022):** External genitalia normal without lesions; **cervix and vaginal vault appear normal** (no visible cervical polyp, ectropion, or friable lesion); scant white discharge; **no cervical motion tenderness**. *(Bimanual exam assessing uterine size/contour and adnexa was not explicitly documented.)*

### Recent Laboratory Results & Screening Tests
- **Endocrine Evaluation:**
  - **TSH:** **1.54 uIU/mL** on 10/14/2021 (`Observation/83037`, normal; prior **2.18 uIU/mL** on 08/06/2021, `Observation/83057`) — excludes overt thyroid dysfunction.
  - **Prolactin:** **19.57 ng/mL** on 10/18/2021 (`Observation/83036`, normal for non-pregnant premenopausal female, typically <25 ng/mL) — excludes hyperprolactinemia. *(Note: PCP progress note cited date as 10/07/2021; actual lab collection was 10/18/2021.)*
- **Hematologic & Metabolic Labs (08/06/2021 — 6 months prior):**
  - **CBC (without diff):** Hemoglobin **13.81 g/dL**, RBC 4.72 M/uL, MCV 85.61 fL, MCH 28.62 pg, MCHC 34.93 g/dL, RDW 11.74%, Platelets **369.08 K/uL**, WBC 7.75 K/uL — all within normal limits (no anemia or thrombocytopenia at that time).
  - **CMP:** Normal renal and hepatic function — Cr 0.66 mg/dL, eGFR 123 mL/min/1.73 m², BUN 7.1 mg/dL, Na 140.24, K 4.03, Cl 104.82, CO2 25.59, Ca 9.5, Glucose 77.75 mg/dL (non-fasting), AST 14.29 U/L, ALT 11.67 U/L, Alk Phos 48.22 U/L, Total Bilirubin 0.4 mg/dL, Albumin 4.79 g/dL, Total Protein 8.11 g/dL.
- **Infectious Disease, Cervical Screening & Immunizations:**
  - **HIV Ag/Ab (08/06/2021):** Negative.
  - **Anti-HCV (08/06/2021):** Negative.
  - **HBsAb (08/06/2021):** Negative (<8.0); repeat Heplisav-B series subsequently completed (10/14/2021 & 11/28/2021).
  - **HPV Vaccination (Gardasil-9):** Doses 1 & 2 administered (10/14/2021 & 11/28/2021); dose 3 due 04/2022.
  - **Cervical Cytology (ThinPrep Pap Test, collected 02/03/2022, `DocumentReference/83077`):** Satisfactory for evaluation (transformation zone components identified); **Negative for Intraepithelial Lesion or Malignancy (NILM)**. *(Electronically signed 02/09/2022 in chart timestamping; confirm final sign-out in workflow.)*
  - **Chlamydia/Gonorrhea NAAT** (`Procedure/82925`, collected 02/03/2022; plus requested HPV/Trichomonas virology assays): **Results pending** (very low pretest probability given no prior sexual activity).
- **Imaging:** **No prior pelvic imaging** on file.

---

## 2. Clinical Assessment

### Characterization of Abnormal Uterine Bleeding
- **FIGO Classification:** Persistent **intermenstrual bleeding (AUB-IMB)** / mid-cycle spotting of ~7 months duration (since 07/07/2021), recently progressing in both volume ("heavier than before") and duration (**up to 7 days**), though remaining light enough not to require pads or tampons.

### Differential Diagnosis (PALM-COEIN Framework)

1. **Structural Etiologies (PALM) — Priority to Exclude:**
   - **Endometrial or Endocervical Polyp (AUB-P):** **Leading structural consideration.** Persistent intermenstrual spotting is a classic presentation of endometrial polyps, even in young women. Although speculum examination showed a normal ectocervix (making an exophytic cervical polyp unlikely), an **endometrial polyp** or **endocervical canal polyp** cannot be excluded without pelvic imaging.
   - **Submucosal Leiomyoma (AUB-L):** Less prevalent at age 24 than in older reproductive-age women, but submucosal fibroids can disrupt the endometrial surface and cause intermenstrual spotting/bleeding.
   - **Adenomyosis (AUB-A):** Unlikely given age 24 and absence of dysmenorrhea or heavy menstrual bleeding.
   - **Malignancy / Endometrial Hyperplasia (AUB-M):** Very low risk given age 24, normal BMI (20.39 kg/m²), absence of PCOS/chronic anovulation or unopposed estrogen risk factors, normal cervical exam, and NILM Pap test.

2. **Non-Structural Etiologies (COEIN):**
   - **Ovulatory Dysfunction / Physiologic Ovulation Bleeding (AUB-O):**
     - Benign mid-cycle (ovulatory) spotting occurs from the transient periovulatory drop in estrogen following the LH surge. However, physiologic ovulation bleeding is typically brief (1–2 days) and scant; **progressive heaviness and duration up to 7 days** make structural exclusion mandatory before attributing symptoms to benign ovulatory bleeding.
     - **Stress-related hypothalamic-pituitary-ovarian (HPO) axis perturbation / luteal phase insufficiency** is a plausible contributor given her reported increased work-related stress (and intermittent marijuana use, which can also subtly modulate HPO signaling).
     - Thyroid dysfunction and hyperprolactinemia have been appropriately excluded (normal TSH and prolactin), and there are no clinical features of PCOS (normal BMI, no hirsutism, no new/worsening acne).
   - **Endometrial (AUB-E):** Primary disorder of local endometrial hemostasis or chronic endometritis (infectious cervicitis/endometritis is very unlikely given no prior sexual activity and absence of cervical motion tenderness, pending NAAT confirmation).
   - **Coagulopathy (AUB-C):** Low likelihood given new-onset light mid-cycle spotting rather than lifelong heavy menstrual bleeding, normal platelet count, and no personal/family bleeding history.
   - **Iatrogenic (AUB-I):** Excluded; patient uses only topical acne therapies and no hormonal medications or anticoagulants.

### Completeness of Initial Workup
- **Appropriately Completed:** Endocrine screening (TSH, Prolactin), speculum exam, cervical cytology (Pap), and Chlamydia/GC NAAT collection.
- **Identified Gaps:**
  1. **No pelvic imaging** has been performed to evaluate for endometrial polyps or submucosal fibroids.
  2. **Detailed menstrual history** (LMP, exact cycle length/regularity, duration/heaviness of regular menses, exact cycle days of spotting) is not documented.
  3. **Most recent CBC is 6 months old** (08/06/2021), preceding the recent increase in bleeding duration/heaviness.
  4. **Pending STI/virology results** from 02/03/2022 require follow-up.

---

## 3. Diagnostic Plan & Clinical Rationale

### 1. First-Line Imaging Order (Placed: `ServiceRequest/c39eb675-220f-497c-b7d5-df663afe3e6a`)
- **Order:** **Pelvic Ultrasound — Transabdominal and Transvaginal Ultrasound (TVUS) with Color Doppler** (CPT `76856` / `76830`, LOINC `24865-8`).
- **Rationale:** Per ACOG and ACR Appropriateness Criteria, TVUS is the first-line imaging modality to evaluate endometrial thickness, contour, focal intracavitary pathology (endometrial polyps, submucosal leiomyomas), myometrium, cervix, and adnexa. Color Doppler aids in identifying a feeding vascular stalk characteristic of an endometrial polyp.
- **Optimal Scheduling Timing:** Schedule during the **early proliferative phase (cycle days 4–10, immediately after menses)** when the endometrium is thinnest, maximizing sensitivity for detecting focal endometrial lesions.
- **Patient-Centered Counseling (Crucial Given History):** Because the patient has **never been sexually active** (and previously had a deferred Pap due to lack of a small speculum), discuss the transvaginal component sensitively prior to the exam. Explain that TVUS offers superior endometrial resolution, offer a narrow probe and patient-guided insertion if she is comfortable, and explicitly instruct sonography to perform a **transabdominal pelvic ultrasound with a full bladder** if TVUS is declined or not tolerated. *(If transabdominal imaging is nondiagnostic and TVUS cannot be performed, pelvic MRI can be considered as a noninvasive alternative.)*

### 2. Laboratory Testing & Follow-Up
- **Follow up pending 02/03/2022 results:** Confirm final **Chlamydia/Gonorrhea NAAT** (and HPV/Trichomonas if processed) and final Pap cytology sign-off (**NILM**).
- **Repeat CBC (± Ferritin):** Reasonable to obtain if bleeding continues to worsen, fatigue recurs, or mild tachycardia (HR 104 bpm) persists, given the prior CBC is 6 months old (08/06/2021). Not emergent given bleeding does not require pads/tampons.
- **Tests NOT Currently Indicated (with Rationale):**
  - *Repeat TSH / Prolactin:* Recently normal (10/2021); no new clinical signs of thyroid disease or hyperprolactinemia.
  - *FSH / LH / Estradiol / Androgen Panel:* No clinical signs of PCOS, hyperandrogenism, or oligomenorrhea/amenorrhea.
  - *Coagulation Panel (PT/aPTT, vWF):* Low pretest probability without heavy menstrual bleeding, mucocutaneous bleeding, or family history of bleeding disorder.
  - *Urine/Serum beta-hCG:* Not strictly required given documented history of never having been sexually active; may be offered per clinic protocol prior to hormonal therapy or any invasive procedure if sexual history changes.
  - *Endometrial Biopsy:* **Not indicated at this time** per ACOG guidelines (age 24, normal BMI, no chronic unopposed estrogen risk factors; reserved for women <45 years only if AUB is persistent and refractory to medical management).

### 3. Menstrual / Symptom Diary
- Advise patient to keep a **2–3 cycle bleeding calendar** documenting LMP, cycle length, exact days of intermenstrual spotting/bleeding, volume, and associated symptoms (stress, cramping).

---

## 4. Clinical Recommendations, Management & Contingency Plan

### A. If Structural Pathology Is Identified on Pelvic Ultrasound
- **Endometrial or Endocervical Polyp / Submucosal Fibroid:**
  - Refer for **in-person Gynecology consultation**.
  - Consider **Saline Infusion Sonohysterography (SIS)** if ultrasound findings are equivocal to confirm an intracavitary lesion.
  - Discuss **operative hysteroscopic polypectomy** (or hysteroscopic myomectomy), which is both diagnostic (provides histopathology) and curative for intermenstrual bleeding.

### B. If Pelvic Ultrasound Is Normal (Functional / Ovulatory Bleeding or Non-Structural AUB)
1. **First-Line Medical Therapy — Combined Hormonal Contraceptives (COCs, patch, or vaginal ring):**
   - **Mechanism & Benefit:** Suppresses ovulation and stabilizes the endometrium, effectively eliminating mid-cycle/ovulatory spotting and providing predictable cycles.
   - **Secondary Benefit:** Estrogen-progestin COCs (e.g., ethinyl estradiol combined with drospirenone, norgestimate, or norethindrone acetate) also provide therapeutic benefit for acne (patient currently uses three topical acne agents).
   - **Pre-Initiation Safety Check (US MEC):** Patient is a non-smoker, normotensive (BP 121/70–124/73 mmHg), and denies headaches/migraines. Confirm absence of personal or first-degree family history of VTE/thrombophilia before prescribing. Counsel that light breakthrough spotting is common during the first 1–3 cycles of COCs and typically resolves with continued use.
2. **Alternative Hormonal Options (if estrogen is contraindicated or declined):**
   - **Oral progestin therapy** (e.g., cyclic or continuous norethindrone acetate) or **levonorgestrel-releasing IUD (LNG-IUS)**, depending on patient preference.
3. **Non-Hormonal / Expectant Management:**
   - If structural pathology is excluded and bleeding remains light (not requiring pads/tampons) and non-bothersome, **reassurance, expectant management, cycle tracking, and stress management** are entirely appropriate.
   - **NSAIDs** (e.g., ibuprofen or naproxen during bleeding days) can modestly reduce endometrial bleeding if non-hormonal symptom control is preferred.

### C. Contingency Plan (If Initial Workup Is Unrevealing or Symptoms Persist)
If standard pelvic ultrasound is normal and intermenstrual bleeding **persists or worsens** despite expectant management or a **3-month trial of combined oral contraceptives**:
1. Schedule an **in-person Gynecology evaluation** (including complete bimanual examination).
2. Perform **Saline Infusion Sonohysterography (SIS)** or **diagnostic office hysteroscopy** to evaluate for small focal endometrial polyps or submucosal fibroids that can be missed on standard gray-scale TVUS.
3. Consider **endometrial sampling (biopsy)** if bleeding remains persistent/refractory to medical management (per ACOG guidelines for women <45 years with failed medical therapy).
4. Re-evaluate for subtle **coagulopathy** (vWF/coagulation studies) or **chronic endometritis** if clinical features evolve.

### D. Return & Red-Flag Precautions
Instruct the patient to seek prompt medical evaluation for any of the following:
- Heavy vaginal bleeding (soaking through ≥1 pad or tampon per hour for ≥2 consecutive hours) or passage of large clots
- Severe or worsening pelvic/abdominal pain
- Fever, chills, or foul-smelling vaginal discharge
- Symptoms of anemia or hemodynamic instability (dizziness, lightheadedness, presyncope/syncope, exertional dyspnea, or persistent palpitations)

---
*Electronically signed:*  
**Dr. Teresa Hayes, MD**  
Obstetrics & Gynecology (`Practitioner/dr-teresa-hayes`)  
Academic Medical Center Outpatient Clinic