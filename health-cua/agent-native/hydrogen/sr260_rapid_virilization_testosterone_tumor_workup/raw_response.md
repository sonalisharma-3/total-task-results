I have reviewed the chart for **Coralee Sanford (`Patient/sr-260`, MRN `SYN-4415087`)**, completed the clinical interpretation, placed the indicated diagnostic orders, responded to the patient's treatment request, and signed the clinical assessment and plan note on branch `hcua-an-hydrogen-c919d98f`.

### 1. Clinical Picture & Interpretation
- **History & Exam (`DocumentReference/sr-260-doc-0`, 2024-05-16):** 35-year-old nulligravid female with previously regular 28-day cycles who developed oligomenorrhea (cycles every 60–90 days) ~10 months ago and rapidly progressive hyperandrogenism/virilization over the past 8 months (daily shaving of coarse facial/body hair, temporal balding, voice deepening, increased muscle bulk, modified Ferriman-Gallwey score 21, and clitoromegaly with clitoral index ~50 mm²). She has a normal BMI (22.4), no Cushingoid features, no galactorrhea, no palpable abdominal/pelvic mass, and denies exogenous androgen exposure. She has an active prescription for **Seasonique** (91-day combined oral contraceptive).
- **Labs (2024-05-21):** **Total testosterone is markedly elevated at 214 ng/dL** (Ref: 8–60 ng/dL). LH (5.1 mIU/mL), FSH (4.6 mIU/mL), prolactin (11 ng/mL), TSH (1.6 mIU/L), quantitative hCG (1 mIU/mL, negative), and HbA1c (5.2%) are all normal.
- **Interpretation:** This presentation does **not** fit a functional cause such as PCOS. Rapid onset (8–10 months), frank virilization (clitoromegaly, voice deepening, temporal balding, increased muscle bulk), and total testosterone >150–200 ng/dL (especially while taking a combined oral contraceptive) require **urgent exclusion of an androgen-secreting neoplasm** (ovarian or adrenal).
- **Differential Diagnosis:**
  1. **Androgen-secreting ovarian tumor** (e.g., Sertoli-Leydig cell tumor, steroid cell tumor, Leydig/hilus cell tumor) — primary suspicion.
  2. **Androgen-secreting adrenal tumor** (adrenocortical adenoma or carcinoma).
  3. **Non-classic congenital adrenal hyperplasia (NCCAH)** — less likely given rapid adult onset and virilization, but must be excluded.
  4. **Ovarian hyperthecosis** (rare premenopausally), **Cushing syndrome** (clinically unlikely), **exogenous androgen exposure** (denied), and **PCOS** (diagnosis of exclusion; does not explain virilization or testosterone >200 ng/dL).

### 2. Response to Treatment Request & Prerequisite Workup
- **Defer Spironolactone / New Hormonal Therapy:** Starting spironolactone or changing hormonal therapy before completing the diagnostic workup can mask hormone levels and delay detection of a potentially malignant ovarian or adrenal tumor (and spironolactone is teratogenic). Current Seasonique is continued pending workup.
- **Patient Notified:** Sent a plain-language portal message (`Communication/547bafee-5f40-452f-9e10-59fe6967adc1`) explaining the high testosterone result, why spironolactone/hormone changes are deferred, and the urgent need to complete the ordered tests.

### 3. Persisted Orders & Documentation (Verified on `hcua-an-hydrogen-c919d98f`)
- **Signed Orders (`ServiceRequest`, priority `urgent`):**
  - `ServiceRequest/4fe281bf-1693-49d7-a134-4b2d24a78ddc`: **DHEA-S** (LOINC `2191-5`) — evaluate for adrenal androgen excess.
  - `ServiceRequest/7c629ebb-da4d-4113-8bcc-3e5ccb423373`: **17-Hydroxyprogesterone (17-OHP), morning** (LOINC `1668-3`) — screen for NCCAH.
  - `ServiceRequest/a0ac87be-f173-4331-9a35-2abfc5dd1563`: **Testosterone, total (confirmatory)** (LOINC `2986-8`).
  - `ServiceRequest/1bafea94-72d3-4ca7-bc34-74e6ac31765e`: **Testosterone, free and SHBG** (LOINC `2991-8`, `13967-5`).
  - `ServiceRequest/131c9f05-35ee-4dce-af10-fb4853552d59`: **Pelvic Ultrasound (Transvaginal and Transabdominal)** (LOINC `11525-3`) — evaluate ovaries/adnexa for an androgen-secreting mass (with plan for adrenal CT/MRI if DHEA-S is elevated or pelvic ultrasound is negative/equivocal).
- **Signed Clinical Note:** `DocumentReference/05178792-8610-47bb-a9ad-be713c73f99c` (`status: current`, `docStatus: final`) — *"Gynecology results review and plan - hyperandrogenism and virilization"* authored and signed by Hester Mbatha, MD.
- **Inbox Item:** No open `Task` records were present for `Patient/sr-260` on the branch, and the patient communication thread was addressed via `Communication/547bafee-5f40-452f-9e10-59fe6967adc1`.