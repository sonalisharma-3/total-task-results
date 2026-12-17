### Final Clinical Assessment & Plan

#### 1. Review of Patient Status
- **Patient:** Shela Schneider (`Patient/sr-271`, MRN `SYN-9112395`), 54-year-old female with Hashimoto thyroiditis and primary hypothyroidism since 2019 on stable levothyroxine sodium 50 mcg PO once daily before breakfast.
- **Thyroid Function & Adherence:**
  - **TSH trend:** Rose from **2.1 mIU/L** (2023-08-21, clinically euthyroid) to **9.6 mIU/L** (2024-05-29; ref 0.4–4.5 mIU/L).
  - **Free T4:** Normal at **1.0 ng/dL** (2024-05-29; ref 0.9–1.7 ng/dL).
  - **Adherence:** Confirmed daily fasting morning ingestion with water, on-time pharmacy refills, and no interfering medications, supplements, or biotin.
- **Symptoms & Physical Exam (4-month progression):**
  - Progressive fatigue, nausea, anorexia/poor appetite, **salt craving**, orthostatic dizziness on standing, and **unintentional 5 kg weight loss** (from 61 kg in August 2023 to 56 kg on 2024-05-29).
  - Generalized skin tanning without sun exposure and **mucocutaneous hyperpigmentation** (darkening of palmar creases and gingival mucosa).
- **Vital Signs (2024-05-29 vs. 2023-08-23 baseline):**
  - **Blood pressure:** Seated **94/58 mmHg** (down from 118/74 mmHg), dropping to **82/50 mmHg standing** with dizziness (marked orthostatic hypotension).
  - **Heart rate:** **92 bpm** (up from 68 bpm).
  - **Weight / BMI:** **56 kg** (down 5 kg), height 166.5 cm, BMI 20.2 kg/m².
- **Electrolytes, Renal Function, & Glucose (2024-05-29):**
  - **Sodium:** **129 mmol/L** (Low; ref 135–145 mmol/L)
  - **Potassium:** **5.6 mmol/L** (High; ref 3.5–5.1 mmol/L)
  - **Fasting Glucose:** **66 mg/dL** (Low; ref 70–99 mg/dL)
  - **Creatinine:** **1.0 mg/dL** (Normal; ref 0.5–1.1 mg/dL)

---

#### 2. Clinical Interpretation
- **Not Explained by Thyroid Under-Replacement Alone:**
  - Uncomplicated hypothyroid under-replacement does **not** explain unintentional weight loss, anorexia/nausea, salt craving, hypotension with marked orthostasis and relative tachycardia, palmar-crease/gingival hyperpigmentation, combined **hyponatremia + hyperkalemia**, or **fasting hypoglycemia**, particularly in a strictly adherent patient with a normal Free T4 (1.0 ng/dL).
- **Underlying Condition — Suspected Primary Adrenal Insufficiency (Addison Disease / Autoimmune Polyglandular Syndrome Type 2 [Schmidt Syndrome]):**
  - In a patient with pre-existing autoimmune Hashimoto thyroiditis, this clinical triad of mucocutaneous hyperpigmentation (excess POMC/ACTH), mineralocorticoid deficiency (orthostatic hypotension, salt craving, hyponatremia, hyperkalemia), and glucocorticoid deficiency (fatigue, nausea, weight loss, fasting hypoglycemia) is classic for **autoimmune primary adrenal insufficiency (APS-2)**.
  - **Why TSH is elevated:** Endogenous cortisol physiologically exerts tonic inhibitory feedback on pituitary TSH secretion. Cortisol deficiency directly causes mild-to-moderate TSH elevation (typically 5–15 mIU/L) alongside a normal Free T4, which often normalizes after glucocorticoid replacement alone.
- **Critical Impact on the Thyroid Plan:**
  - **Levothyroxine must NOT be increased now.** Thyroid hormone accelerates hepatic cortisol metabolism/clearance and increases basal metabolic demand. Escalating levothyroxine in a patient with untreated adrenal insufficiency can precipitate **life-threatening acute adrenal crisis**.

---

#### 3. Actions & Orders Completed in the EHR
1. **Levothyroxine Dose Decision:**
   - **Held any dose increase.** Kept `MedicationRequest/sr-271-med-0` (**Levothyroxine sodium 50 mcg PO once daily before breakfast**) active and unchanged.
2. **Signed Diagnostic Orders Placed (`status: active`, `intent: order`, requester `Practitioner/dr-augustin-pelletier`):**
   - **8 AM Serum Cortisol** (LOINC `2143-6`, Urgent) — `ServiceRequest/7fc0e58a-faef-4e17-91b5-b9337b2f4865`
   - **8 AM Plasma ACTH** (LOINC `2141-0`, Urgent) — `ServiceRequest/33f72872-4a9d-4c24-838a-650318b5d61b`
   - **Cosyntropin (ACTH) Stimulation Test (250 mcg IV/IM with cortisol at 0, 30, 60 min)** (LOINC `42654-4`, Urgent) — `ServiceRequest/4c99cb23-c889-453a-8e60-8a3f6eb47021`
   - **Plasma Aldosterone** (LOINC `1763-2`, Urgent) — `ServiceRequest/6e9b3e48-71b9-4799-b99d-b7a6d561360c`
   - **Plasma Renin Activity** (LOINC `2915-7`, Urgent) — `ServiceRequest/525041c0-d424-4a5d-8f47-3f538a99ff29`
   - **Comprehensive Metabolic Panel (CMP)** (LOINC `24323-8`, Urgent) — `ServiceRequest/ce67f479-a5e9-42c3-8a31-7dfb61154ec2`
   - **21-Hydroxylase Autoantibodies** (LOINC `40915-1`, Routine) — `ServiceRequest/38ee0c84-6ec3-4db5-94e1-d070e96a4dc3`
3. **Signed Clinical Documentation:**
   - Created and signed final **Endocrinology Consultation Note** (`DocumentReference/6538d6fb-dc82-4721-b0a4-7aca2bbf8777`, LOINC `11488-4`, `docStatus: final`).
   - Verified inbox queue (0 open inbox/task items present).

---

#### 4. Follow-up & Safety Management Plan
- **Immediate Testing & Steroid Initiation:** Obtain urgent 8 AM cortisol, ACTH, renin, aldosterone, repeat CMP, and cosyntropin stimulation test without delay. If testing is delayed or symptoms worsen, draw baseline cortisol/ACTH and immediately initiate glucocorticoid therapy (hydrocortisone, or dexamethasone if cosyntropin stimulation is imminent plus isotonic saline support), followed by maintenance **hydrocortisone + fludrocortisone** once primary adrenal insufficiency is confirmed.
- **Adrenal Crisis Precautions:** Instructed patient to seek immediate Emergency Department evaluation for syncope/worsening orthostasis, persistent vomiting, inability to tolerate oral fluids, severe weakness, abdominal pain, or confusion; encourage liberal oral fluid and sodium intake and cautious postural changes in the interim. Once diagnosed, provide sick-day stress-dosing education, emergency injectable hydrocortisone, and medical alert identification.
- **Endocrine & Primary Care Follow-up:** Urgent endocrinology review within 24–48 hours of lab collection; communicate directly with PCP Dr. Nathaniel Osei-Bonsu not to increase levothyroxine; **recheck TSH and Free T4 6–8 weeks after stable glucocorticoid replacement** before considering any levothyroxine dose adjustment.