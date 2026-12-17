# OB/GYN Consultation: Oligomenorrhea Workup and PCOS Management

**Date of Evaluation:** 2022-06-03T03:01:00+00:00  
**Patient:** MRN3392080953 (Female, DOB: 1995-07-26, Age: 26 years)  
**Consulting Provider:** Dr. Pamela Zimmerman, MD, Obstetrics & Gynecology (`Practitioner/dr-pamela-zimmerman`)  
**EHR Documentation:** Signed Consultation Note (`DocumentReference/4278a867-1bae-4156-9f74-6f1cb8c57817`, status: `final`) and 8 active laboratory `ServiceRequest` orders placed on branch `pb-an-hydrogen-4087b5c2`.

---

## 1. Clinical History & Prior Workup Review

### Demographics & Social History
- **Age / Sex:** 26-year-old Asian female (DOB `1995-07-26`).
- **Lifestyle & Diet:** Never smoker (`Observation/78861`), not currently using alcohol (`Observation/78867`), vegetarian diet. Graduate student (started master's program in 2021) with stress-related eating/takeout and weight gain to 230 lb (BMI 38.0–38.9 kg/m², `Z68.38`, up from BMI 32.0–32.9 kg/m² in 2020–2021). Walks ~45 minutes in the evening.
- **Contraception:** Condoms.
- **Allergies:** **Not documented** in the EHR (no allergy record and no NKDA entry; must be verified with the patient prior to prescribing).
- **Vitals:** Normotensive across all recorded visits (last BP `98/47 mmHg` on `2020-08-22`, `Observation/79077`; range `91–115 / 45–56 mmHg`). No structured weight/height Observation on file.

### Relevant Diagnoses (Problem List)
- **Polycystic Ovarian Syndrome** (`E28.2`, first `2019-08-08`, last `2022-06-02`)
- **Oligomenorrhea, unspecified** (`N91.5`, `2022-05-10` to `2022-06-02`) and **Irregular menstruation, unspecified** (`N92.6`, `2019-08-06` to `2019-08-07`)
- **Hypothyroidism, unspecified** (`E03.9`, `2019-08-06` to `2022-05-31`)
- **Obesity, BMI 38.0–38.9** (`Z68.38`, `2022-05-10`)
- **Prediabetes** (HbA1c `5.83%` on `2022-05-06`; noted as `6%` in `2022-05-10` note) and **Dyslipidemia** (TG `246.35 mg/dL`, HDL `38 mg/dL`, Direct LDL `131.95 mg/dL`)
- **Iron deficiency anemia** (`D50.9`, `2022-05-10`) and **Vitamin B12 deficiency** (`141.45 pg/mL`, `2022-05-06`)
- ***H. pylori* infection** (`A04.8`, stool antigen positive `2022-05-24`; started quadruple therapy `2022-05-31`: metronidazole, tetracycline, bismuth subsalicylate, omeprazole)
- **History of Acne** (`L70.9`, `2019-09-09` to `2019-10-07`; patient currently denies acne)

### Menstrual History
- **2019:** Experienced 4 months of amenorrhea; evaluated in August 2019, prescribed medroxyprogesterone (`Provera` 10 mg daily, `MedicationRequest/78976` on `2019-08-06`), and diagnosed with hypothyroidism. Cycles subsequently normalized on levothyroxine 50 mcg daily until summer 2021.
- **Since 2021-08-07:** Cycles became spaced every 2–3 months (oligomenorrhea).
- **Current Episode:** 70 days since last menstrual period on `2022-05-10`, progressing to **90 days of amenorrhea** by `2022-05-31` (~93 days as of `2022-06-03`). Typical flow when present is normal overall, occasionally heavy for 1–2 days.

### Prior Laboratory, Imaging & Endocrine Evaluations
- **Pelvic Ultrasound (August 2019):** Procedures `78934`, `78940`, `78946` (`2019-08-06` to `2019-08-07`; US Pelvic Non-OB Complete & Transvaginal US). Per referral documentation, showed **bilateral polycystic ovaries** (note: no `ImagingStudy` or `DiagnosticReport` text is stored in the PACS/EHR archive).
- **Thyroid Function:**
  - `2019-08-06`: TSH `8.22 uIU/mL` (high), Free T4 `0.69 ng/dL` (low).
  - `2019-10-31` & `2021-01-07`: Normalized on levothyroxine 50 mcg daily (TSH `1.27 mIU/L` and `2.62 uIU/mL`).
  - `2022-05-25`: TSH `7.66 uIU/mL` (high), Free T4 `0.76 ng/dL` (low) following a 3–4 week lapse in levothyroxine due to a pharmacy issue. Levothyroxine 50 mcg daily was restarted; repeat TSH with reflex Free T4 planned in 6 weeks.
- **Androgens:**
  - `2019-08-07`: Total testosterone `23 ng/dL`, Free testosterone `0.6 ng/dL`, Bioavailable testosterone `9.1 ng/dL` (all normal).
  - `2022-05-30`: Total testosterone `17 ng/dL` (normal).
- **Prolactin:** `9.05 ng/mL` (`2019-08-07`) and `16.79 ng/mL` (`2022-05-25`) — both normal.
- **Gonadotropins & Estradiol:** FSH `4.3 mIU/mL` and Estradiol `47.6 pg/mL` on `2019-08-07` (not repeated in 2022).
- **Pregnancy Test:** Urine beta-hCG negative (`2022-05-17` and `2019-08-06`).
- **Metabolic & Hematologic (May 2022):**
  - `2022-05-06`: HbA1c `5.83%`, Total Cholesterol `200.06 mg/dL`, Triglycerides `246.35 mg/dL`, HDL `38 mg/dL`, Direct LDL `131.95 mg/dL`; Hemoglobin `10.53 g/dL`, MCV `73.38 fL`, Vitamin B12 `141.45 pg/mL`, 25-OH Vitamin D `32.36 ng/mL`.
  - `2022-05-25`: Ferritin `10.18 ng/mL`, Iron `45.64 ug/dL`, TIBC `458.25 ug/dL`, Iron Saturation `9.72%` (iron deficiency). Celiac screen negative (`2022-05-30`).

---

## 2. Rotterdam Criteria Assessment for PCOS

Under the **Rotterdam criteria**, an adult PCOS diagnosis requires **≥2 of 3** criteria after excluding secondary etiologies:

1. **Oligo- or Anovulation (Ovulatory Dysfunction): MET**
   - Cycles spaced every 2–3 months since `2021-08-07`, with current secondary amenorrhea of ~90+ days (and a prior 4-month episode in 2019).
2. **Clinical and/or Biochemical Hyperandrogenism: MET CLINICALLY**
   - **Clinical:** Hirsutism involving the upper lip, sideburns, submental area, and mild chest hair documented on `2022-05-31` (`DocumentReference/79205`); a formal modified Ferriman-Gallwey (mFG) score should be documented on physical exam. (History of acne in 2019; currently denies).
   - **Biochemical:** Total testosterone is normal (`17 ng/dL` on `2022-05-30`), but **SHBG/free testosterone** and **DHEA-S** have not been recently assessed (SHBG is frequently suppressed in obesity/insulin resistance, which can elevate free testosterone despite normal total testosterone).
3. **Polycystic Ovarian Morphology (PCOM): MET HISTORICALLY**
   - Referral documentation notes an August 2019 pelvic ultrasound showing **bilateral polycystic ovaries**.

**Diagnostic Conclusion:** The patient meets Rotterdam criteria (**2/3 current**, **3/3 historically**). However, because **hypothyroidism** (`TSH 7.66 uIU/mL`, `FT4 0.76 ng/dL`) is a reversible cause of ovulatory dysfunction—and her cycles previously normalized on levothyroxine—euthyroidism must be restored and mimicking conditions (non-classic congenital adrenal hyperplasia, adrenal hyperandrogenism, premature ovarian insufficiency/functional hypothalamic amenorrhea) excluded to confirm PCOS as the primary etiology.

---

## 3. Completion of Oligomenorrhea Workup

### Already Performed
- Urine beta-hCG (`2022-05-17`, negative)
- TSH and Free T4 (`2022-05-25`, elevated TSH `7.66`, low FT4 `0.76`)
- Prolactin (`2022-05-25`, normal `16.79 ng/mL`)
- Total Testosterone (`2022-05-30`, normal `17 ng/dL`)
- HbA1c and Lipid Panel (`2022-05-06`)

### Additional Testing Indicated & Ordered Today (`2022-06-03`)
All 8 orders have been placed in the EHR (`ServiceRequest`):
1. **17-Hydroxyprogesterone (17-OHP), Morning Serum** (`LOINC 1668-3`, `ServiceRequest/a753a4ea-c12d-4517-8dcd-ab2bd5893a45`): Rule out non-classic congenital adrenal hyperplasia (NCCAH).
2. **DHEA-Sulfate (DHEA-S), Serum** (`LOINC 2191-5`, `ServiceRequest/a832f3f5-bbe5-44e2-b867-450a8276e424`): Evaluate adrenal androgen production.
3. **Luteinizing Hormone (LH), Serum** (`LOINC 10501-5`, `ServiceRequest/cd9f9b32-b0c4-4e04-beac-5c66c01c3be7`), **Follicle-Stimulating Hormone (FSH), Serum** (`LOINC 15067-2`, `ServiceRequest/729ead4b-2ed7-4d43-b865-edf92245b5b9`), and **Estradiol, Serum** (`LOINC 2243-4`, `ServiceRequest/9c7f8d9f-8875-4986-9641-a02a9ff205ac`): Assess current HPO axis status (prior FSH/estradiol are from 08/2019), evaluate LH:FSH ratio, and rule out POI or hypogonadotropic hypogonadism.
4. **SHBG and Free Testosterone, Serum** (`LOINC 13967-5`, `ServiceRequest/3755bc24-905c-49b5-abe0-d7f2c73eb67d`): Assess biochemical hyperandrogenism in the setting of BMI 38 and insulin resistance.
5. **2-Hour 75g Oral Glucose Tolerance Test (OGTT)** (`LOINC 14995-5`, `ServiceRequest/1cb64f2d-a465-49ba-a0a0-3dc2e484feaf`): Preferred diabetes/impaired glucose tolerance screening in PCOS given BMI 38 and HbA1c `5.83%`.
6. **Repeat Urine Pregnancy Test (beta-hCG)** (`LOINC 2106-3`, `ServiceRequest/eb428a11-b0ce-49de-8645-176f355f139e`): Confirm negative status prior to initiating progestin withdrawal or hormonal therapy (last test was 17 days ago on `2022-05-17`).
- *Ongoing PCP Follow-up:* Recheck TSH with reflex Free T4 in 6 weeks after restarting levothyroxine 50 mcg daily.

---

## 4. Management Plan for Uterine Health

### Clinical Rationale
Chronic anovulation exposes the endometrium to **unopposed estrogen**, increasing the risk of **endometrial hyperplasia and endometrial carcinoma**—a risk further compounded by obesity (BMI 38.0–38.9 kg/m²). The primary goal for uterine health is to ensure regular endometrial shedding or progestin-mediated endometrial suppression **at least every 1–3 months**.

### Recommended Treatment Options & Patient-Specific Considerations
1. **Immediate Withdrawal Bleed (if not starting CHC immediately):**
   - After confirming a negative repeat urine beta-hCG, prescribe **medroxyprogesterone acetate (Provera) 10 mg PO daily for 10–14 days** (or **micronized progesterone 200 mg PO nightly for 10–14 days**) to induce endometrial shedding.
2. **First-Line Long-Term Uterine Protection — Combined Hormonal Contraceptive (CHC):**
   - **Regimen:** Low-dose combined oral contraceptive pill (e.g., ethinyl estradiol 20–35 mcg + a low-androgenic or anti-androgenic progestin such as norgestimate, desogestrel, or drospirenone).
   - **Benefits for this patient:**
     - Ensures predictable withdrawal bleeding and reliable endometrial protection.
     - Improves **hirsutism** by increasing SHBG and suppressing ovarian androgen production.
     - Reduces menstrual blood loss, which is particularly beneficial given her **iron-deficiency anemia** (Hgb `10.53 g/dL`, ferritin `10.18 ng/mL`).
     - Provides reliable **contraception** (currently using condoms only).
   - **Patient-Specific Safety Considerations:** At age 26, normotensive, and a never-smoker, BMI 38 kg/m² is **CDC US MEC Category 2** for CHCs (benefits generally outweigh risks). Prior to prescribing, verify **allergies**, and screen for **personal/family history of VTE** and **migraine with aura**.
3. **Alternative Uterine-Protective Options (if estrogen is contraindicated or declined):**
   - **Levonorgestrel-releasing IUD (52 mg, e.g., Mirena):** CDC US MEC Category 1; provides superior local endometrial protection, markedly reduces or eliminates menstrual bleeding (ideal for iron-deficiency anemia), provides LARC, and carries no estrogen-related VTE risk. *(Note: does not treat hirsutism; spironolactone could be added if desired with IUD contraception).*
   - **Cyclic Oral Progestin:** Medroxyprogesterone acetate 10 mg PO daily for 10–14 days every 1–3 months (or whenever no spontaneous menses occurs for 90 days) to ensure regular uterine withdrawal. *(Note: does not provide contraception or treat hirsutism).*
4. **Adjunctive Endocrine & Metabolic Optimization:**
   - **Levothyroxine 50 mcg PO daily:** Continue as restarted to restore euthyroidism (which previously normalized her cycles in 2019–2021).
   - **Lifestyle & Weight Management:** Continue evening walks, nutrition counseling, and non-surgical weight management program referral (5–10% weight reduction can help restore spontaneous ovulation).
   - **Consider Metformin:** Given prediabetes (`HbA1c 5.83%`), BMI 38, and PCOS, metformin can improve insulin sensitivity and support ovulatory restoration (continue B12 supplementation and monitor B12 levels periodically).
   - **Follow-up:** Return in 4–6 weeks to review ordered labs, confirm withdrawal bleed/initiate chosen uterine-protective regimen, and document formal mFG hirsutism score and allergies.