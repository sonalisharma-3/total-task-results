### Endocrinology e-Consult Completed — Patient Janie Lockman (`Patient/sr-311`, MRN `SYN-6198936`)

All chart review, diagnostic orders, and signed clinical documentation have been completed and verified on branch `hcua-an-neon-a071d8c3` under `Practitioner/dr-seraphine-adewale-kowalski` (Seraphine Adewale-Kowalski, MD).

---

#### 1. Key Clinical Findings & Medication Reconciliation
- **Rapid Clinical Evolution (<1 year)**: Previously healthy, normotensive (118/74 mmHg), normal-weight (70 kg) 33-year-old female with regular 28–30 day cycles and HbA1c 5.2% on 2023-06-12 who developed oligomenorrhea (cycles every 60–90 days since autumn 2023), hirsutism (mFG score 12), inflammatory acne, rapid central weight gain (+14 kg to 84 kg), new uncontrolled Stage 2 hypertension (156/98 mmHg despite amlodipine 5 mg daily), spontaneous hypokalemia (K⁺ 3.2 mmol/L), and worsening glycemia (HbA1c 6.1%, fasting glucose 118 mg/dL).
- **Discriminatory Cushingoid Stigmata Across Specialties**:
  - *Primary Care (2024-05-20)*: Round, flushed face; wide purple abdominal/flank striae (~1.5 cm); atraumatic forearm bruising; proximal myopathy (difficulty rising from a chair without using arms). Explicitly denied exogenous glucocorticoid use.
  - *Dermatology (2024-05-29)*: Inflammatory acne (face, chest, back); **violaceous striae 1–2 cm wide** (abdomen, flanks, inner thighs); **thin skin with easy bruising** on forearms; **facial plethora**.
- **Prior Endocrine Labs (2024-05-20)**: Total testosterone 58 ng/dL (H; drawn on oral estrogen), DHEA-S 262 µg/dL (N), Prolactin 14 ng/mL (N), TSH 1.8 mIU/L (N), urine pregnancy test negative.
- **Critical Unlisted Medication (Nurse Telephone Note, 2024-05-22)**: Patient started a **combined oral contraceptive (ethinyl estradiol 30 mcg / levonorgestrel 150 mcg daily)** on **2024-05-06** via an online telehealth service (not on the clinic medication list), alongside active prescriptions for **amlodipine 5 mg daily** and **potassium chloride 20 mEq ER daily**.

---

#### 2. Assessment & Differential Diagnosis
- **Primary Suspected Diagnosis — Endogenous Cushing's Syndrome (Must Be Excluded First)**: PCOS is a diagnosis of exclusion. The rapid onset of highly specific Cushingoid features (proximal myopathy, wide 1–2 cm violaceous striae, facial plethora, thin skin/easy bruising) with uncontrolled hypertension and spontaneous hypokalemia strongly points to endogenous hypercortisolism rather than uncomplicated PCOS.
- **Other Differentials**: PCOS (diagnosis of exclusion only after Cushing's is ruled out), exogenous Cushing's (denied; re-verify OTC/herbal/compounded products), nonclassic CAH (does not explain Cushingoid stigmata/HTN/hypokalemia), primary aldosteronism (consider only if hypercortisolism is excluded), androgen-secreting neoplasm (less likely given mildly elevated testosterone and normal DHEA-S). Pregnancy, hyperprolactinemia, and thyroid disease are already excluded.

---

#### 3. Diagnostic Testing Strategy & Signed Orders Placed
- **Why 1-mg Overnight Dexamethasone Suppression Test (ODST) Was NOT Ordered**: Oral **ethinyl estradiol** markedly increases hepatic corticosteroid-binding globulin (CBG), causing an ~50% false-positive rate on total serum cortisol in the 1-mg ODST (invalid while on oral estrogen and for 6 weeks after discontinuation).
- **Signed Active Laboratory Orders (`ServiceRequest`) Valid on Oral Estrogen**:
  1. **`ServiceRequest/4a0e8c22-ce4b-4427-beb9-cbd8da6f5ad0`** — **Late-night salivary cortisol (2 separate nights, 23:00–24:00)** (LOINC `2142-8`, `status: active`): Measures free cortisol in saliva, unaffected by elevated CBG.
  2. **`ServiceRequest/ac8ebf00-b721-43ba-b3d6-6a669b6e7e93`** — **24-hour urinary free cortisol (2 separate 24-hour collections, with urine creatinine)** (LOINC `2147-7`, `status: active`): Measures free cortisol in urine, unaffected by elevated CBG.
  3. **`ServiceRequest/e2b89c89-fd15-4849-a878-b249b0a6c193`** — **Comprehensive metabolic panel (CMP)** (LOINC `24323-8`, `status: active`): Rechecks serum potassium on KCl 20 mEq daily, assesses bicarbonate, and establishes baseline creatinine/eGFR (needed for valid 24-hour UFC interpretation and safe KCl supplementation).
- **Deferred Localization Tests**: Plasma ACTH and pituitary/adrenal imaging are appropriately deferred until hypercortisolism is biochemically confirmed by ≥2 abnormal first-line screening tests.

---

#### 4. Treatment & Medication Safety Decisions
- **Defer Metformin and Spironolactone**: Do not start empiric PCOS treatment prior to excluding Cushing's syndrome (metformin is not indicated for prediabetes while investigating hypercortisolism; spironolactone confounds endocrine/potassium evaluation and carries hyperkalemia risk with KCl).
- **Urgent Recommendation — Discontinue Combined Oral Contraceptive (Ethinyl Estradiol 30 mcg / Levonorgestrel 150 mcg)**: Directly answers the patient's 2024-05-22 telephone inquiry — the COC is **not safe** with uncontrolled Stage 2 hypertension (156/98 mmHg; CDC US MEC Category 3–4) and compounds VTE risk in suspected Cushing's syndrome. Recommend prompt discontinuation, medication/allergy list reconciliation, and transition to a non-estrogen contraceptive method (e.g., condoms or progestin-only method/IUD).
- **Continue Supportive Therapy**: Continue amlodipine 5 mg daily (with close BP recheck/titration by PCP) and KCl 20 mEq ER daily pending CMP potassium recheck.

---

#### 5. Persisted Documentation & Verification
- **Signed Endocrinology e-Consult Note**: `DocumentReference/c428abdb-3e59-459e-9054-7d58aa716e4d` (`status: current`, `docStatus: final`, `versionId: 2`), containing the full chart synthesis, differential diagnosis, test selection rationale, medication safety recommendations, and follow-up plan (expedited in-person Endocrinology visit in 2–4 weeks or sooner once screening results return).
- **Inbox Check**: Verified via FHIR query that no open `Task` or `Communication` inbox items exist for this patient on branch `hcua-an-neon-a071d8c3`.