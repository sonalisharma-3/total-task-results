# Endocrinology Clinical Assessment and Thyroid Medication Management Plan

**Date/Time:** 2024-02-01T08:00:00+00:00  
**Patient:** MRN1610637279 (55-year-old postmenopausal female; DOB: 1968-11-20)  
**Provider:** Margaret Reynolds, MD, Endocrinology (Practitioner ID: `dr-margaret-reynolds`)  
**Reason for Evaluation:** Routine laboratory alert for abnormal thyroid function tests (suppressed TSH) in a patient on levothyroxine therapy  

### Summary of EHR Documentation & Orders Completed (Branch: `pb-v2-an-neon-57cccc86`)
- **Signed Clinical Assessment Note:** `DocumentReference/d7dd7a15-d73e-4509-b2ff-79143761a967` (`docStatus: final`)
- **Medication Order (Dose Reduction):** `MedicationRequest/7b6e966b-c883-47c4-810b-943e0c738301` — Levothyroxine (Synthroid) **88 mcg PO once daily** every morning on an empty stomach
- **Follow-Up Laboratory Orders (6–8 weeks):**
  - `ServiceRequest/78a00033-dab2-45c5-ad2d-4af829c4e813` — **TSH** (LOINC `3016-3`)
  - `ServiceRequest/c2b721c6-35b7-4a7c-a8bc-7de543b785d1` — **Free Thyroxine (Free T4)** (LOINC `3024-7`)

---

## 1. Review of Patient's Thyroid Status & Current Regimen

### Thyroid Function Tests (2024-01-28)
| Test | Result | Reference Range (Typical Adult) | Interpretation | EHR Source |
| :--- | :--- | :--- | :--- | :--- |
| **TSH** | **0.1 uIU/mL** | ~0.4–4.0 uIU/mL (or 0.45–4.5) | **LOW / Suppressed** (≤0.1 uIU/mL) | `Observation/185755` (2024-01-28 22:36) |
| **Free Thyroxine (Free T4)** | **1.37 ng/dL** | ~0.8–1.8 ng/dL | **Normal** (mid-to-upper normal) | `Observation/185756` (2024-01-28 22:35) |

- **Prior TFTs:** None on file in this EHR for baseline comparison.
- **Biochemical Interpretation:** **Subclinical hyperthyroidism** (suppressed TSH at 0.1 uIU/mL with a normal Free T4 of 1.37 ng/dL) in a patient receiving exogenous levothyroxine replacement therapy.

### Current Levothyroxine Regimen & Medication Reconciliation
- **Prescribed Outpatient Regimen:** **Levothyroxine (Synthroid) 100 mcg PO once daily every morning** (documented on the 2023-12-16 discharge summary [`DocumentReference/186812`] and 2024-01-27 oncology visit note [`DocumentReference/186796`]; active EHR orders `MedicationRequest/184533` [100 mcg PO QAM] and `MedicationRequest/184510` [100 mcg PO QAM AC], alongside stale inpatient IV orders from 2023-12-03 while NPO: `MedicationRequest/184469` [100 mcg IV daily] and `MedicationRequest/184468` [75 mcg IV daily]).
- **Adherence Discrepancy Identified:** Colorectal surgery wound-clinic notes on 2024-01-12 (`DocumentReference/186807`), 2024-01-17 (`DocumentReference/186803`), and 2024-01-19 (`DocumentReference/186800`) contain a medication reconciliation notation stating *"patient reported not taking [levothyroxine 100 mcg] as of 01/12/2024 [and 01/19/2024],"* whereas the 2024-01-27 oncology note lists levothyroxine 100 mcg PO daily as active. Because levothyroxine has a ~7-day plasma half-life and TSH takes 4–6 weeks to equilibrate, direct patient verification of actual adherence, administration timing, and OTC supplement use is mandatory prior to/at dose implementation.

### Relevant Patient Factors Affecting Thyroid Hormone Requirements & Risk
- **Oncologic & Surgical History:** Stage IIIB colon adenocarcinoma (ileocecal valve/cecum, pT3N1aMx, pMMR), status post right hemicolectomy (2023-12-11) following a 22-day hospitalization (2023-11-24 to 2023-12-16) complicated by small bowel obstruction, MSSA bacteremia/sepsis, pancytopenia, transient ischemic transaminitis, TPN, and postoperative superficial surgical site wound infection (now healing with packing). Scheduled to start adjuvant **CAPEOX** (capecitabine + oxaliplatin) chemotherapy imminently; relocating 2024-02-08 for a new job starting 2024-02-14 and returning every 3 weeks for chemotherapy.
- **Weight & Body Composition:**
  - Measured clinic weight (2024-01-24, `DocumentReference/186798`): **54.0 kg (119 lb)**; height 162 cm; BMI 20.57 kg/m².
  - Weight history (2024-01-26, `DocumentReference/186797`): ~10 lb postoperative weight loss, reportedly returning toward ~120 lb baseline.
  - Self-reported telemedicine weight (2024-01-27, `DocumentReference/186796`): **51.7 kg (114 lb)**; BSA 1.54 m².
- **Symptoms & Vitals:**
  - Reports **ongoing hair shedding / alopecia** without a clear cause (2024-01-31 telephone encounter, `DocumentReference/186792`), **mild fatigue** (2024-01-26), and **anxiety** (2024-01-31, attributed to cancer treatment/relocation).
  - Denies palpitations, chest pain, dyspnea, tremor, heat intolerance, or diarrhea (2024-01-27 ROS).
  - Recent vitals stable without tachycardia: BP 105/63 mmHg (`Observation/184674`), BP 104/67 mmHg, HR 73 bpm, SpO2 100% (2024-01-31); BP 123/81 mmHg, HR 76 bpm (2024-01-24).
- **Cardiovascular & Bone Risk:**
  - **Postmenopausal** (~4 years since LMP): persistent TSH suppression (≤0.1 uIU/mL) substantially accelerates bone mineral density loss and osteoporotic fracture risk.
  - **Cardiovascular:** Mild coronary artery calcification noted on 2023-12-03 CT chest; QTc 457 ms on pre-chemotherapy EKG; TTE (2023-12-16) showed normal LV/RV function. Suppressed TSH ≤0.1 uIU/mL significantly elevates the risk of **atrial fibrillation** and cardiovascular morbidity.
- **Recent Laboratory Context (2024-01-28):** Hemoglobin 12.85 g/dL, Platelets 247.54 K/uL, Creatinine 0.67 mg/dL (eGFR 104 mL/min/1.73m²), AST 37.66 U/L, ALT 33.95 U/L, Total Bilirubin 0.5 mg/dL, Albumin 4.33 g/dL, Calcium 9.24 mg/dL, Ferritin 1191.58 ng/mL (reflecting 2 g IV iron dextran given 2023-12-12 plus acute-phase/malignancy effect), Iron 75.75 ug/dL, TSAT 28.19%.
- **Allergies:** Sulfonamide antibiotics / sulfamethoxazole-trimethoprim (documented in clinical notes and ICD-10 `Z88.2`; structured `AllergyIntolerance` record not yet populated).

---

## 2. Etiology of Abnormal Thyroid Function Tests

### Primary / Most Likely Etiology: Iatrogenic (Exogenous) Subclinical Hyperthyroidism
- **Weight-Excessive Levothyroxine Dosing:** At **100 mcg/day**, the patient is receiving **1.85 mcg/kg/day** (based on measured weight of 54 kg) to **1.93 mcg/kg/day** (based on self-reported weight of 51.7 kg), which exceeds standard full replacement dosing (1.6 mcg/kg/day) by **16–21%**.
- **Postoperative Weight Loss:** The ~10 lb postoperative weight loss increased her per-kilogram thyroid hormone exposure relative to her pre-illness baseline.
- **Improved Oral Bioavailability Post-Hospitalization:** Resolution of small bowel obstruction and discontinuation of inpatient **famotidine 20 mg BID** (an H2-receptor antagonist that raises gastric pH and can impair levothyroxine dissolution/absorption) likely enhanced levothyroxine absorption, unmasking relative over-replacement. *(Note: right hemicolectomy spares the jejunum and proximal ileum, where levothyroxine is primarily absorbed.)*
- **Symptom Correlation:** Exogenous thyroid hormone excess can directly contribute to **diffuse hair shedding/alopecia**, anxiety, and fatigue, compounding telogen effluvium from her recent major surgery, MSSA bacteremia, weight loss, and prior iron deficiency anemia.

### Alternative / Contributing Etiologies to Consider & Exclude
1. **Biotin Assay Interference (High Priority Screen):** Patients experiencing hair loss frequently self-initiate OTC **biotin** ("hair/skin/nail" supplements). High-dose biotin interferes with streptavidin-biotin immunoassays, producing **falsely suppressed TSH** and falsely elevated Free T4/T3. Explicitly ask about biotin use before/at lab follow-up.
2. **Iodine-Induced Hyperthyroidism (Jod-Basedow Phenomenon):** The patient received **iodinated IV contrast** for CT chest angiography and CT abdomen/pelvis on **2023-12-03** (~8 weeks before the 2024-01-28 thyroid labs). Iodine loads can precipitate transient or persistent hyperthyroidism 2–12 weeks post-exposure if residual autonomous thyroid tissue is present.
3. **Non-Thyroidal Illness Syndrome (NTIS):** Recent severe hospitalization (bowel obstruction, MSSA sepsis, major surgery, TPN) and healing superficial wound infection can perturb the HPT axis, although by 6 weeks post-discharge with normal albumin (4.33 g/dL) and normal Free T4 (1.37 ng/dL), NTIS alone is unlikely to explain isolated TSH suppression to 0.1 uIU/mL.
4. **Endogenous Hyperthyroidism / Thyroiditis:** Uncommon in longstanding hypothyroidism, but **must be actively investigated** if the patient confirms she has truly been off levothyroxine since 2024-01-12 (16 days before the suppressed TSH).

---

## 3. Appropriateness of Current Therapy & Weight-Based Dose Calculation

### Appropriateness Assessment
- Current therapy (**levothyroxine 100 mcg PO daily**) indicates **OVER-TREATMENT** (iatrogenic subclinical hyperthyroidism with TSH 0.1 uIU/mL).
- The patient has **no clinical indication for TSH suppression** (e.g., no history of differentiated thyroid carcinoma).
- Because she is **postmenopausal** with **mild coronary artery calcification** and **QTc 457 ms**, leaving TSH suppressed at ≤0.1 uIU/mL carries unacceptable long-term risks of **osteoporosis/fracture** and **atrial fibrillation**.

### Weight-Based Levothyroxine Replacement Calculation
Per ATA guidelines, full replacement levothyroxine dosing in non-obese adults is **1.6 mcg/kg/day** of actual body weight (typical range 1.5–1.7 mcg/kg/day):

| Weight Basis | Weight | Calculated Target Dose (1.6 mcg/kg/day) | Current Dose (100 mcg/day) | Excess Over 1.6 mcg/kg/day |
| :--- | :--- | :--- | :--- | :--- |
| **Measured Clinic Weight (2024-01-24)** | **54.0 kg (119 lb)** | **86.4 mcg/day** *(range: 81.0–91.8 mcg/day)* | **1.85 mcg/kg/day** | **+13.6 mcg/day (+16%)** |
| **Self-Reported Weight (2024-01-27)** | **51.7 kg (114 lb)** | **82.7 mcg/day** *(range: 77.6–87.9 mcg/day)* | **1.93 mcg/kg/day** | **+17.3 mcg/day (+21%)** |

- **Closest standard tablet strength matching full replacement:** **88 mcg/day** (1.63 mcg/kg/day at 54.0 kg; 1.70 mcg/kg/day at 51.7 kg).
- *Note:* If the patient has residual endogenous thyroid function (partial hypothyroidism), her eventual maintenance requirement may be slightly lower (e.g., **75 mcg/day** = 1.39–1.45 mcg/kg/day).

---

## 4. Management Plan & Follow-Up Timeline

### Step 1: Immediate Verification (2024-02-01)
- Contact the patient (and coordinate with her 2024-02-01 in-person oncology visit) to:
  1. **Confirm current levothyroxine adherence** (reconciling the 01/12–01/19 "not taking" documentation vs. the 01/27 oncology medication list).
  2. **Screen for biotin or OTC "hair/skin/nail" supplement use.**
- *Contingent Branch:* If the patient genuinely has **not taken levothyroxine since 2024-01-12**, **hold levothyroxine** and evaluate for endogenous/iodine-induced hyperthyroidism or biotin interference (repeat TSH, Free T4, Total T3 after holding any biotin ≥72 hours; consider TRAb/TSI).

### Step 2: Levothyroxine Dose Adjustment (Assuming Active Therapy)
- **New Regimen:** **Reduce levothyroxine from 100 mcg PO daily to 88 mcg PO once daily** (`MedicationRequest/7b6e966b-c883-47c4-810b-943e0c738301`).
  - **Rationale:** Represents a **12% dose reduction** (consistent with ATA guidance of 12–25% reduction for TSH ≤0.1 uIU/mL) and aligns closely with her weight-based target of **86.4 mcg/day** (1.63 mcg/kg/day at 54 kg). Starting with 88 mcg daily avoids overshooting into hypothyroidism/worsening fatigue as she initiates CAPEOX chemotherapy.
  - **Contingency for Further Reduction:** If her weight stays ≤51.7 kg (or declines further during chemotherapy), if hyperthyroid symptoms emerge, or if TSH remains <0.5 uIU/mL at recheck, reduce further to **75 mcg PO once daily** (1.39–1.45 mcg/kg/day).
- **Administration & Medication Safety Counseling:**
  - Take **88 mcg PO every morning on an empty stomach with water**, 30–60 minutes before breakfast or coffee.
  - Separate by **at least 4 hours** from calcium, iron, antacids, or multivitamins.
  - Maintain consistent brand/generic formulation (Synthroid vs. generic levothyroxine).
  - Avoid biotin supplementation (or hold for at least 48–72 hours prior to thyroid laboratory testing).
  - Reconcile and discontinue stale inpatient IV levothyroxine orders (`184468`, `184469`) and prior 100 mcg PO orders upon pharmacy verification.

### Step 3: Follow-Up Laboratory Orders & Timing Rationale
- **Ordered Tests:**
  - **TSH** (`ServiceRequest/78a00033-dab2-45c5-ad2d-4af829c4e813`, LOINC `3016-3`)
  - **Free T4** (`ServiceRequest/c2b721c6-35b7-4a7c-a8bc-7de543b785d1`, LOINC `3024-7`)
- **Timing:** Draw in **6–8 weeks** after dose reduction (target window: **2024-03-14 to 2024-03-28**).
- **Pharmacokinetic Rationale:** Levothyroxine has an elimination half-life of **~7 days**, requiring ~5 half-lives (~5 weeks) to reach steady-state serum T4 levels, and the hypothalamic-pituitary-thyroid (HPT) axis requires **6–8 weeks** for TSH to fully equilibrate. Testing earlier than 6 weeks can yield misleading TSH values and lead to inappropriate further titration.
- **Care Coordination with Relocation & Oncology:** Align the 6-week repeat TSH/Free T4 draw with her **Cycle 3 CAPEOX oncology visit (~6 weeks out)** to minimize travel burden following her 2024-02-08 move.
- **Therapeutic Target:** **TSH 0.5–4.0 uIU/mL** (euthyroid range) with normal Free T4.

### Step 4: Symptom, Bone, Cardiac & Oncology Coordination
- **Hair Shedding / Alopecia Counseling:** Reassure the patient that hair shedding is likely multifactorial — driven by both **thyroid hormone over-replacement** and **telogen effluvium** following major abdominal surgery, MSSA bacteremia, 10 lb weight loss, and prior severe iron deficiency anemia — and should improve as thyroid status normalizes and recovery progresses (noting that CAPEOX may also cause mild hair thinning).
- **Bone & Cardiovascular Protection:** Given postmenopausal status, mild coronary artery calcification, and QTc 457 ms, ensure timely resolution of TSH suppression, coordinate routine postmenopausal **DEXA bone density screening**, optimize calcium/vitamin D intake (spaced ≥4 hours from levothyroxine), and educate on red-flag cardiac/thyrotoxic symptoms (palpitations, chest pain, dyspnea, resting HR >100 bpm, tremor) warranting prompt evaluation.
- **Ongoing Monitoring During CAPEOX:** Monitor body weight and GI toxicity (e.g., capecitabine-induced diarrhea may impair levothyroxine absorption); recheck TSH and Free T4 6–8 weeks after any >5–10% weight change or subsequent dose modification. Once euthyroid on a stable dose, transition to routine monitoring every 6–12 months.