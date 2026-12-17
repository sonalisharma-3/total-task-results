# OB/GYN Clinical Assessment and Management Plan: Oligomenorrhea and PCOS

- **Date/Time of Consultation:** 2022-06-03 03:01 UTC  
- **Consulting Physician:** Dr. Pamela Zimmerman, MD (`Practitioner/dr-pamela-zimmerman`), Obstetrics & Gynecology  
- **Patient:** `MRN3392080953` | 26-year-old Asian female | DOB: 1995-07-26  
- **Reason for Consult:** E-consult from Primary Care for evaluation of oligomenorrhea and possible polycystic ovary syndrome (PCOS)  
- **EHR Documentation:** Signed OB/GYN Consult Note (`DocumentReference/8edd48d1-e16c-4d93-b7b9-ba705c57010e`, status: `final`) and 6 laboratory orders (`ServiceRequest`) placed on branch `pb-an-neon-85dec961`.

---

## 1. Clinical History & Review of Prior Workup

### Demographics, Vitals & Allergies
- **Demographics:** 26-year-old Asian female (DOB: 1995-07-26).
- **Anthropometrics:** Weight **230 lb (104.3 kg)** documented on 2022-05-10; **BMI 38.0–38.9 kg/m²** (`Z68.38`, Class II obesity), increased from BMI 32.0–32.9 (`Z68.32`) in Dec 2020–Feb 2021. Weight gain coincided with starting a graduate program in 2021 and stress-related eating/takeout.
- **Blood Pressure / Vitals:** Most recent BP on file is **98/47 mmHg** on 2020-08-22 (97/50 on 2020-08-21; historical range 91–115 / 45–56 mmHg). **No 2022 blood pressure is documented** (recent visits were telehealth).
- **Allergies:** **Not documented** in the EHR (not equivalent to NKDA; must be formally verified prior to prescribing).

### Menstrual, Reproductive & Hyperandrogenic History
- **Menstrual Pattern:**
  - **August 2019:** Presented with 4 months of amenorrhea / irregular menstruation (`N92.6`). Prescribed medroxyprogesterone acetate (Provera) 10 mg (`MedicationRequest/78976`, 2019-08-06), diagnosed with hypothyroidism and PCOS, and underwent pelvic ultrasound.
  - **Late 2019 – August 2021:** Menstrual cycles normalized on levothyroxine 50 mcg daily.
  - **Since 2021-08-07:** Cycles spaced out to **every 2–3 months** (oligomenorrhea, `N91.5`). Reported a 70-day interval since LMP on 2022-05-10 and **90 days of amenorrhea** on 2022-05-31 (~93 days as of 2022-06-03). Typical flow is normal overall, occasionally heavy for a couple of days.
- **Contraception & Preventive GYN:** Uses condoms for contraception. Prior Pap smear normal (2019-10-08); endocervical *C. trachomatis* and *N. gonorrhoeae* NAAT negative (2019-10-14).
- **Hyperandrogenic Symptoms:**
  - **Hirsutism:** Documented on 2022-05-31 involving the **upper lip, sideburns, submental area, and mild chest hair**.
  - **Acne:** Historical diagnosis of acne (`L70.9`, Sep–Oct 2019; prescribed topical clindamycin 1% gel in 2019 and adapalene 0.1% gel in Oct 2020); currently denies active acne (May 2022).

### Relevant Comorbidities & Current Medications
- **Hypothyroidism (`E03.9`):** Diagnosed Aug–Oct 2019 (initial TSH 8.22 uIU/mL, Free T4 0.69 ng/dL on 2019-08-06). Well-controlled on levothyroxine 50 mcg PO daily (TSH 1.27 on 2019-10-31; TSH 2.62 on 2021-01-07). Stopped levothyroxine for ~3–4 weeks prior to May 2022 due to a pharmacy issue, resulting in **TSH 7.66 uIU/mL** (note references 7.37) and **Free T4 0.76 ng/dL** (note references 0.79) on 2022-05-25. Restarted levothyroxine 50 mcg daily on 2022-05-31; PCP ordered repeat TSH w/ reflex Free T4 in 6 weeks (`Procedure/78875`).
- **Prediabetes / Dysglycemia & Dyslipidemia:**
  - **HbA1c:** 5.6% (2019-10-31) → 5.27% (2021-01-07) → **5.83%** (2022-05-06). *(Note chart discrepancy: 05/10/2022 note referenced 6% as new T2DM, whereas 05/31/2022 note managed as prediabetes; additionally, concurrent iron-deficiency anemia can falsely elevate HbA1c.)*
  - **Lipids (2022-05-06):** Total cholesterol 200.06 mg/dL, **Triglycerides 246.35 mg/dL (elevated)**, **HDL 38 mg/dL (low)**, Direct LDL 131.95 mg/dL — atherogenic dyslipidemia consistent with insulin resistance / metabolic syndrome.
- **Iron-Deficiency Microcytic Anemia (`D50.9`) & *H. pylori* Infection (`A04.8`):**
  - **CBC (2022-05-06):** Hgb 10.53 g/dL, Hct 35.07%, MCV 73.38 fL, MCH 21.77 pg, RDW 16.5%, Platelets 396.33 x10³/uL.
  - **Iron studies (2022-05-25):** Ferritin **10.18 ng/mL**, Iron 45.64 ug/dL, TIBC 458.25 ug/dL, Iron saturation **9.72%**.
  - **GI workup:** Fecal occult blood (2022-05-19) and celiac panel (2022-05-30) negative; **H. pylori stool antigen positive** (2022-05-24).
  - **Active treatment (started 2022-05-31):** Bismuth quadruple therapy — metronidazole 500 mg, tetracycline 500 mg, bismuth subsalicylate 262 mg, omeprazole 20 mg — plus ferrous fumarate 325 mg (106 mg elemental iron) every other day.
- **Nutritional Deficiencies:** **Vitamin B12 deficiency** (141.45 pg/mL on 2022-05-06; vegetarian diet; started oral cyanocobalamin). Vitamin D 32.36 ng/mL (2022-05-06; taking Vitamin D3 1,000 IU [25 mcg] daily).
- **Weight Management:** Referred to Stanford Non-Surgical Weight Loss Program (`Procedure/78877`, 2022-05-10); GAD/PHQ screening planned.

### Prior Endocrine & Pelvic Imaging Workup
| Test / Study | Date | Result | Interpretation |
|---|---|---|---|
| **Pelvic US (TA/TV)** (`Procedures 78934/78940/78946`) | Aug 2019 | Bilateral polycystic ovaries (per referral; report/images not archived in PACS) | Meets PCOM criterion |
| **Urine Pregnancy Test (β-hCG)** | 2022-05-17 | Negative | Pregnancy excluded (>2 wks ago; reconfirm before hormonal Rx) |
| **TSH / Free T4** | 2022-05-25 | TSH **7.66 uIU/mL**, FT4 **0.76 ng/dL** | Suboptimal replacement after 3–4 wk medication lapse |
| **Prolactin** | 2022-05-25 | 16.79 ng/mL (prior 9.05 on 2019-08-07) | Normal — excludes hyperprolactinemia |
| **Total Testosterone** | 2022-05-30 | 17 ng/dL (prior 23 on 2019-08-07) | Normal |
| **Free / Bioavailable Testosterone** | 2019-08-07 | Free 0.6 ng/dL; Bioavailable 9.1 ng/dL | Normal in 2019; not repeated in 2022 |
| **FSH** | 2019-08-07 | 4.3 mIU/mL | Normal in 2019; **nearly 3 years old** |
| **Estradiol** | 2019-08-07 | 47.6 pg/mL | Normal in 2019; **nearly 3 years old** |
| **LH, 17-OHP, DHEA-S, OGTT** | — | **Never performed** | Missing from oligomenorrhea/PCOS workup |

---

## 2. Assessment of Rotterdam Criteria for PCOS Diagnosis

Under the **Rotterdam Criteria** (requiring **≥2 of 3 criteria** AND **exclusion of other etiologies**):

1. **Oligo-ovulation / Anovulation (Ovulatory Dysfunction):** **MET**
   - Oligomenorrhea with cycles every 2–3 months (>35 days / <8–9 cycles/year) since August 2021, currently >90 days of amenorrhea (plus prior 4-month amenorrhea in 2019).
2. **Clinical and/or Biochemical Hyperandrogenism:** **MET (Clinically)**
   - **Clinical:** Documented hirsutism in androgen-dependent areas (upper lip, sideburns, submental area, mild chest hair); formal modified Ferriman-Gallwey (mFG) scoring should be completed at an in-person visit. Historical acne (2019–2020), currently resolved.
   - **Biochemical:** Normal total testosterone (17 ng/dL on 2022-05-30; 23 ng/dL in 2019). Normal total testosterone does **not** rule out PCOS when clinical hyperandrogenism is present (and obesity/insulin resistance suppresses SHBG, which can elevate free testosterone despite normal total testosterone). Adrenal androgens (DHEA-S) have not yet been evaluated.
3. **Polycystic Ovarian Morphology (PCOM):** **MET (Per Referral)**
   - August 2019 pelvic ultrasound demonstrated bilateral polycystic ovaries. At age 26 (>8 years post-menarche), ultrasound PCOM criteria are valid.

### Diagnostic Impression & Exclusion of Secondary Causes
- The patient meets **3 of 3 Rotterdam criteria** (**Phenotype A PCOS**).
- **Important Caveat (Diagnosis of Exclusion):**
  - **Hypothyroidism:** Although her current TSH is elevated (7.66 uIU/mL) due to a recent 3–4 week levothyroxine interruption, her oligomenorrhea recurred in **August 2021** alongside substantial weight gain (BMI 32 → 38), well before the recent pharmacy lapse. Thus, PCOS aggravated by weight gain/insulin resistance is the most likely primary driver, though restoring euthyroidism on levothyroxine 50 mcg daily is mandatory.
  - **Remaining Exclusions Needed:** Non-classic congenital adrenal hyperplasia (NCCAH, 21-hydroxylase deficiency), adrenal hyperandrogenism, and updated assessment of the hypothalamic-pituitary-ovarian (HPO) axis (POI / hypogonadotropic hypogonadism) must be completed before finalizing the diagnosis.

---

## 3. Completing the Oligomenorrhea & PCOS Workup

### Tests Already Completed (May 2022)
- Urine β-hCG (negative, 2022-05-17), TSH & Free T4 (elevated, 2022-05-25; 6-week repeat ordered by PCP), Prolactin (normal, 2022-05-25), Total Testosterone (normal, 2022-05-30), HbA1c, Lipid Panel, and CBC.

### Additional Laboratory Orders Placed Today (2022-06-03)
All 6 indicated labs have been entered as active `ServiceRequest` orders in the EHR:

1. **FSH** (`LOINC 15067-2` — `ServiceRequest/467412c8-d475-41e5-bd52-4a8cf83a33a9`): Last checked August 2019 (nearly 3 years ago); required to rule out primary ovarian insufficiency (POI) and hypogonadotropic hypogonadism.
2. **LH** (`LOINC 10501-5` — `ServiceRequest/5a8bd7d7-290f-40bf-a0a3-bc82f9c16168`): Never previously checked; paired with FSH to assess gonadotropin axis and LH:FSH ratio.
3. **Estradiol (E2)** (`LOINC 2243-4` — `ServiceRequest/ea76b615-6adc-4f0c-887f-867bfc4ba218`): Last checked August 2019; paired with FSH/LH to evaluate ovarian estrogen status and exclude hypoestrogenic amenorrhea.
4. **17-Hydroxyprogesterone (early morning / ~8:00 AM)** (`LOINC 1668-3` — `ServiceRequest/9d4d8076-36b6-4cc1-ac06-19ba98a67d12`): Never checked; essential to exclude **non-classic congenital adrenal hyperplasia (NCCAH)** in a patient with oligomenorrhea and hirsutism.
5. **DHEA-S** (`LOINC 2191-5` — `ServiceRequest/f7639a23-f4dc-4d8f-b4fe-520be67b824b`): Never checked; evaluates for adrenal androgen excess / adrenal neoplasm given clinical hirsutism with normal total testosterone.
6. **75g 2-Hour Oral Glucose Tolerance Test (OGTT)** (`LOINC 20436-2` — `ServiceRequest/622bbf26-a7a0-4c81-813b-5b5340154179`): Gold-standard diabetes/IGT screen in PCOS—especially indicated here given Class II obesity (BMI 38), Asian ethnicity, HbA1c 5.83% (with chart discrepancy regarding T2DM vs. prediabetes), and concurrent iron-deficiency anemia (which can artificially elevate HbA1c).

### Additional Workup Considerations
- **Repeat Urine β-hCG:** Reconfirm negative pregnancy test immediately before initiating progestin or hormonal therapy (last negative was 2022-05-17, >2 weeks ago).
- **Repeat TSH w/ reflex Free T4:** Confirm completion in 6 weeks on consistent levothyroxine 50 mcg daily (already ordered by PCP).
- **Optional Adjuncts:** Free Testosterone + SHBG may be added if biochemical confirmation of hyperandrogenism is desired. Biochemical screening for Cushing's syndrome (e.g., 1 mg overnight dexamethasone suppression test or late-night salivary cortisol) is **not** routinely indicated unless clinical stigmata (violaceous striae, proximal myopathy, moon facies, hypertension) are identified on in-person physical exam.

---

## 4. Management Plan for Uterine Health & Comprehensive PCOS Care

### A. Endometrial Protection & Regular Uterine Withdrawal
- **Clinical Rationale:** Chronic anovulation (>90 days of amenorrhea, cycles every 2–3 months for ~10 months) combined with Class II obesity (BMI 38) leads to **unopposed estrogen stimulation** of the endometrium, placing the patient at increased risk for **endometrial hyperplasia and endometrial carcinoma**. The primary uterine health goal is to achieve regular endometrial shedding (at least every 1–3 months) or continuous progestin-mediated endometrial suppression.

#### Step 1: Immediate Induction of Withdrawal Bleed
- After confirming a negative urine pregnancy test and documenting drug allergies:
  - **Medroxyprogesterone acetate (Provera) 10 mg PO daily for 10–14 days** (previously prescribed/tolerated in August 2019), **OR**
  - **Oral micronized progesterone 200 mg PO nightly for 12–14 days**.
- Expected withdrawal bleeding occurs within 2–7 days after completing the course.

#### Step 2: Long-Term Uterine Protection — Patient-Specific Options (Shared Decision-Making at In-Person Visit)
1. **Option 1 — Low-Dose Combined Oral Contraceptive Pill (COC) (First-line if no contraindications):**
   - **Benefits:** Provides reliable endometrial protection with regular predictable withdrawal bleeds, effective contraception (currently using condoms only), reduced menstrual blood loss (helpful for her iron-deficiency anemia), and **first-line pharmacologic treatment for hirsutism** (raises SHBG and suppresses ovarian androgen production).
   - **Patient-Specific Safety & Prerequisites:**
     - Per CDC US MEC, BMI ≥30 kg/m² alone is **Category 2** (benefits generally outweigh risks), though VTE risk is modestly elevated at BMI 38. **Must obtain an updated blood pressure** (last BP 98/47 was in Aug 2020) and screen for VTE history, smoking, and migraine with aura before prescribing.
     - **Avoid the transdermal contraceptive patch** (reduced efficacy in patients >90 kg; patient weighs 104.3 kg).
     - **Thyroid Drug Interaction:** Oral estrogen increases thyroxine-binding globulin (TBG) and may **increase levothyroxine requirements**—recheck **TSH and Free T4 6–8 weeks** after initiating a COC.
     - **Active *H. pylori* Therapy:** Bismuth quadruple therapy does not induce CYP3A4, but GI side effects during the 10–14 day course may affect oral pill absorption/adherence.
2. **Option 2 — Levonorgestrel-Releasing Intrauterine Device (LNG-IUD 52 mg, e.g., Mirena) (Preferred Estrogen-Free Option):**
   - **Benefits:** **US MEC Category 1** regardless of BMI; **zero estrogen-related VTE risk**; provides superior local endometrial suppression/protection, highly effective LARC contraception, and markedly reduces menstrual blood loss—especially advantageous given her **iron-deficiency anemia** (Hgb 10.53 g/dL, ferritin 10.18 ng/mL) and occasional heavy flow days.
   - **Limitation:** Does not treat hirsutism (can pair with an anti-androgen such as spironolactone once reliable contraception is established).
3. **Option 3 — Cyclic Oral Progestin Maintenance (If Estrogen & LARC Are Declined):**
   - **Regimen:** Medroxyprogesterone acetate 10 mg PO daily for 10–14 days (or oral micronized progesterone 200 mg PO nightly for 12–14 days) **every 1–3 months** whenever spontaneous menses do not occur.
   - **Counseling:** Explicitly counsel that cyclic progestin provides **endometrial protection only**—it **does not provide contraception** (must continue barrier contraception) and does not treat hirsutism.

#### Endometrial Surveillance & Red Flags
- If **no withdrawal bleed** occurs after a progestin challenge, or if heavy/irregular intermenstrual bleeding develops, obtain a **repeat transvaginal pelvic ultrasound** (to evaluate endometrial stripe thickness) and consider **endometrial biopsy**.

### B. Endocrine, Metabolic & Comorbidity Coordination
- **Hypothyroidism:** Continue levothyroxine 50 mcg PO daily. Counsel patient to **separate levothyroxine by ≥4 hours** from ferrous fumarate, bismuth subsalicylate, and omeprazole to prevent malabsorption. Ensure 6-week repeat TSH w/ reflex Free T4 per PCP.
- **Weight & Metabolic Risk Reduction:** 5–10% weight reduction is first-line therapy in PCOS with obesity and frequently restores spontaneous ovulatory cycles while improving insulin resistance and dyslipidemia (TG 246, HDL 38). Support participation in the **Stanford Non-Surgical Weight Loss Program** and nutrition/lifestyle counseling.
- **Insulin Sensitizer Consideration:** Review 2-hour OGTT results. If impaired glucose tolerance, type 2 diabetes, or persistent insulin resistance is confirmed, consider adding **metformin**—with **close Vitamin B12 monitoring/repletion**, as metformin lowers B12 and she already has Vitamin B12 deficiency (141.45 pg/mL on a vegetarian diet).
- **Anemia, *H. pylori* & Mental Health:** Complete *H. pylori* bismuth quadruple therapy (with 4-week post-treatment eradication testing per PCP), continue ferrous fumarate QOD, oral cyanocobalamin, and Vitamin D3; complete planned GAD/PHQ anxiety/depression screening and screen for obstructive sleep apnea given BMI 38 + PCOS.
- **Follow-Up:** Recommend an **in-person OB/GYN clinic visit** for updated vitals (BP, weight, BMI), allergy documentation, modified Ferriman-Gallwey hirsutism scoring, physical exam (acanthosis nigricans, Cushingoid stigmata screen), review of the 6 ordered endocrine/metabolic labs, and shared decision-making to initiate definitive long-term uterine protection.