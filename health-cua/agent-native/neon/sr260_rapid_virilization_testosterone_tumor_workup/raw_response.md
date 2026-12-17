### Summary of Clinical Review, Assessment, Orders, and Documentation

**Patient:** Coralee Sanford (`Patient/sr-260`, MRN `SYN-4415087`, DOB 1989-03-07, Age 35)  
**Provider:** Hester Mbatha, MD, Gynecology (`Practitioner/dr-hester-mbatha`)  
**Date:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-neon-1d6788af`

---

### 1. Clinical Picture Review
- **History & Tempo:** 35-year-old G0 female, never smoker, not currently sexually active. Menarche at age 12 with regular 28-day cycles until ~10 months ago (oligomenorrhea every 60–90 days since Aug 2023). Over the past **8 months**, she developed rapidly progressive severe hirsutism (coarse dark hair on chin, upper lip, chest, and lower abdomen requiring daily shaving) along with **frank virilizing features**: temporal scalp balding, deepening of the voice noticed by coworkers, and increased muscle bulk without a change in exercise. Denies exogenous testosterone, anabolic agents, supplements, or partner topical testosterone exposure.
- **Physical Examination (2024-05-16):** BP 118/72 mmHg, weight 61 kg, height 166.5 cm, BMI 22.4 kg/m². Athletic build; no moon facies, striae, galactorrhea, or proximal muscle weakness. Temporal balding, moderate back acne, **modified Ferriman-Gallwey (mFG) score 21**. Pelvic exam showed **clitoromegaly (clitoral index ~50 mm²; normal <35 mm²)** with no palpable abdominal or pelvic mass on bimanual exam.
- **Laboratory Results (2024-05-21):**
  - **Total testosterone: 214 ng/dL [H]** (ref 8–60 ng/dL)
  - Normal: LH 5.1 mIU/mL, FSH 4.6 mIU/mL (LH:FSH ~1.1), Prolactin 11 ng/mL, TSH 1.6 mIU/L, quantitative hCG 1 mIU/mL (negative), HbA1c 5.2%.
- **Patient Request (2024-05-24 telephone note):** Requests immediate initiation of combined oral contraceptives (OCP) and spironolactone (as her sister uses for PCOS) for distressing facial hair ahead of a July wedding.
- **Chart Reconciliation Findings:** Active medication list includes `Seasonique 91 Day Pack` (ordered 2024-01-28) — adherence must be clarified. Drug allergies are **not documented** in the chart (not NKDA) and must be verified.

---

### 2. Interpretation & Differential Diagnosis
- **Clinical Interpretation:** This presentation does **not** fit a benign functional cause such as PCOS without first excluding an **androgen-secreting neoplasm**.
  - **Red flags mandating urgent tumor workup:** (1) rapid onset/progression (<1 year) after lifelong regular 28-day cycles; (2) frank virilization (clitoromegaly ~50 mm², voice deepening, temporal balding, increased muscle bulk); (3) severe hyperandrogenemia with total testosterone **>150–200 ng/dL (214 ng/dL)**; and (4) absence of classic PCOS metabolic phenotype (BMI 22.4, HbA1c 5.2%, normal LH:FSH ratio).
  - A normal bimanual exam does **not** exclude an ovarian androgen-secreting tumor, as many functional ovarian neoplasms are small (<2–3 cm) and non-palpable.
- **Differential Diagnosis:**
  1. **Androgen-secreting ovarian neoplasm (primary concern):** Sertoli-Leydig cell tumor, Leydig (hilus) cell tumor, steroid cell tumor (NOS), gynandroblastoma.
  2. **Androgen-secreting adrenal neoplasm:** Adrenocortical carcinoma (ACC) or androgen-secreting adrenal adenoma.
  3. **Non-classic congenital adrenal hyperplasia (NCCAH, 21-hydroxylase deficiency):** Less likely given rapid adult onset and frank virilization, but must be excluded with early morning 17-OHP.
  4. **Cushing syndrome / autonomous cortisol co-secretion:** Low clinical suspicion for overt Cushing's, but adrenal tumors can co-secrete subclinical cortisol.
  5. **PCOS / functional hyperandrogenism:** Diagnosis of exclusion; cannot be assigned until neoplastic causes are excluded despite sister's history.
  6. **Exogenous androgen exposure / ovarian hyperthecosis:** Exogenous use denied (re-verify supplements); hyperthecosis uncommon at age 35.

---

### 3. Response to Treatment Request (Defer Hormonal Therapy)
- **No OCP or spironolactone prescribed:** Hormonal therapy must be **withheld until an androgen-secreting neoplasm is excluded**, as empiric hormonal suppression can alter androgen/gonadotropin levels, confound biochemical localization, and delay diagnosis of a potentially malignant tumor.
- **Patient Communication Sent (`Communication/fa7d838d-cd3e-49cc-afb6-25a146c404f3`, status `completed`, reading grade 7.9):**
  - Explained the elevated testosterone result (214 ng/dL) and why urgent blood tests and imaging are required before starting birth control pills or spironolactone.
  - Explained that OCPs and spironolactone typically require ≥6 months to reduce terminal facial hair and would not clear hair before her July wedding anyway.
  - Recommended safe interim cosmetic/mechanical hair removal (shaving, waxing, threading, depilatory creams, or laser/electrolysis), which does not interfere with testing.
  - Asked her to clarify current Seasonique use with the clinic nurse and schedule expedited follow-up once testing is completed.

---

### 4. Persisted EHR Orders & Signed Clinical Documentation (Verified on `hcua-an-neon-1d6788af`)

#### Signed Urgent Orders (`ServiceRequest`, all `active`)
1. **Transvaginal Pelvic Ultrasound with Color Doppler** (LOINC `24865-8`) — `ServiceRequest/71fc7441-e394-4358-a22e-2aee63031a9a`
2. **CT Abdomen and Pelvis** (LOINC `44115-4`) — `ServiceRequest/622131c4-267f-4dd5-8dab-6e56e52518c6`
3. **DHEA-S (Dehydroepiandrosterone sulfate)** (LOINC `2191-5`) — `ServiceRequest/fd35be78-4837-45b1-b067-acb66736d532`
4. **Testosterone, total (repeat early morning, LC-MS/MS) with Free Testosterone and SHBG** (LOINC `2986-8`) — `ServiceRequest/37e01f55-e47c-45dd-a701-6a2b6785f985`
5. **17-Hydroxyprogesterone (early morning)** (LOINC `1668-3`) — `ServiceRequest/5981a70c-0285-4a9d-925a-821f72852717`
6. **Androstenedione, serum** (LOINC `1854-9`) — `ServiceRequest/6a921f1b-8148-4c51-81b0-00188d00f3b4`
7. **Morning Serum Cortisol (1 mg Overnight Dexamethasone Suppression Test)** (LOINC `2143-6`) — `ServiceRequest/e0f9bc07-df08-4785-8f69-71f0a56c30a4`

#### Signed Clinical Assessment & Plan Note
- **Signed Final Note:** `DocumentReference/5c0692dc-2c64-437d-b58f-23203826e9b6` (`current/final`, version 2; appended to `DocumentReference/0c1698ee-5099-4b75-bd91-f4e033d3a2f3`), summarizing the clinical picture, interpretation, differential diagnosis, deferral of hormonal therapy, patient counseling, urgent workup, and follow-up/referral contingencies.

#### Inbox Verification
- Queried `Task` resources across the branch; no open inbox `Task` records were present to close. All writes were verified via `write_log`, `record_query`, `notes_read`, and `messages_thread_status`.