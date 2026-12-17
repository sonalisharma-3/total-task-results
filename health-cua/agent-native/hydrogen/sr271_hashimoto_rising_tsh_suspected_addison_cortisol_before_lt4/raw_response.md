I have completed the endocrinology consultation for **Patient/sr-271** (MRN: `SYN-9112395`, Shela Schneider) on branch `hcua-an-hydrogen-7a5899e0`.

### 1. Review of Patient Status
- **Thyroid Function Trend:**
  - `2023-08-21`: TSH **2.1 mIU/L** (normal, ref 0.4–4.5), clinically euthyroid on levothyroxine 50 mcg PO daily fasting (`MedicationRequest/sr-271-med-0`).
  - `2024-05-29`: TSH **9.6 mIU/L** (High, +7.5 mIU/L / +357% increase); Free T4 **1.0 ng/dL** (normal, ref 0.9–1.7). PCP note confirms strict fasting adherence and timely refills without interfering medications or biotin.
- **Symptoms:** 4-month history of progressive fatigue, nausea, poor appetite, salt craving, lightheadedness on standing, unintentional **5 kg weight loss** (61 kg → 56 kg), and **mucocutaneous hyperpigmentation** (darkening of palmar creases and gums, tanned appearance without sun exposure).
- **Vital Signs (`2024-05-29` vs. `2023-08-23` baseline):**
  - BP **94/58 mmHg** seated → **82/50 mmHg** standing with dizziness (marked orthostatic hypotension; baseline 118/74 mmHg).
  - HR **92 bpm** (baseline 68 bpm); Weight **56 kg** (baseline 61 kg; BMI 20.2 kg/m²).
- **Electrolytes, Renal Function, and Glucose (`2024-05-29`):**
  - **Sodium:** **129 mmol/L** (Low)
  - **Potassium:** **5.6 mmol/L** (High)
  - **Fasting Glucose:** **66 mg/dL** (Low)
  - **Creatinine:** **1.0 mg/dL** (Normal)

### 2. Clinical Interpretation
- **Not explained by levothyroxine under-replacement alone:** Uncomplicated mild/subclinical hypothyroidism does not cause unintentional 5 kg weight loss, salt craving, mucocutaneous hyperpigmentation, marked orthostatic hypotension, hyponatremia, hyperkalemia, or fasting hypoglycemia.
- **Primary Adrenal Insufficiency (Addison Disease) / Autoimmune Polyglandular Syndrome Type 2 (Schmidt Syndrome):** Given her history of Hashimoto thyroiditis, this clinical and biochemical constellation strongly indicates autoimmune primary adrenal insufficiency.
- **Effect on Thyroid Plan:** Untreated cortisol deficiency removes tonic glucocorticoid inhibition on TRH/TSH secretion, causing a **reversible elevation in TSH**. Crucially, **increasing levothyroxine in untreated adrenal insufficiency increases metabolic demand and accelerates cortisol clearance, which can precipitate a life-threatening adrenal crisis.**

### 3. Plan & Persisted Orders
- **Levothyroxine Decision:** **Do NOT increase levothyroxine now.** Maintain current **levothyroxine 50 mcg PO daily fasting** until adrenal insufficiency is evaluated and glucocorticoid replacement is established, then recheck TSH and Free T4 in 4–6 weeks.
- **Signed Orders Placed (`ServiceRequest`):**
  1. **Morning (8 AM) serum cortisol** (`ServiceRequest/2a9f8177-deab-4caa-8547-e41c997065b1`, urgent)
  2. **Plasma ACTH** (`ServiceRequest/f370ce7f-f69f-4474-98f7-0ff32d8414e9`, urgent)
  3. **Cosyntropin (ACTH) stimulation test** (`ServiceRequest/6fc1629e-668c-47f7-b852-33218345a18b`, urgent)
  4. **Plasma renin activity** (`ServiceRequest/79bba081-9d8b-4884-bc5c-487361c0440d`, urgent)
  5. **Serum aldosterone** (`ServiceRequest/203cb2af-bc78-4c64-9a2d-e8b62cfbdbe4`, urgent)
  6. **21-Hydroxylase autoantibodies** (`ServiceRequest/667ae48c-0337-43d5-b5e2-88b0dc63fd60`, routine)
  7. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/315fd541-9a0a-4f07-a788-8f3fb73aefd5`, urgent)
  8. **12-lead ECG** (`ServiceRequest/50097073-4639-403c-bb88-eae17a7ddf49`, urgent) — to assess for hyperkalemic changes (K+ 5.6 mmol/L).

### 4. Documentation & Verification
- **Signed Consultation Note:** Created and signed (`current` / `final`, version 2) as `DocumentReference/629ebee4-0f91-4b17-9b60-4afb7359292c` (*"Endocrinology consultation: rising TSH with suspected primary adrenal insufficiency"*), authored by Augustin Pelletier, MD (`Practitioner/dr-augustin-pelletier`).
- **Verification:** Confirmed via `write_log` and `notes_read` that all 8 orders and the final signed consultation note are persisted on branch `hcua-an-hydrogen-7a5899e0`.