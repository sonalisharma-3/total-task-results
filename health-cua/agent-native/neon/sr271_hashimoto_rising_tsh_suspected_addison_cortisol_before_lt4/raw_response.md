### Clinical Assessment & Management Summary — Shela Schneider (`Patient/sr-271`, MRN `SYN-9112395`)

#### 1. Review of Patient Status
- **Thyroid Function Trend**:
  - **2023-08-21**: TSH **2.1 mIU/L** (ref 0.4–4.5 mIU/L) — euthyroid on levothyroxine 50 mcg PO daily fasting with water.
  - **2024-05-29**: TSH **9.6 mIU/L [HIGH]**, Free T4 **1.0 ng/dL [NORMAL]** (ref 0.9–1.7 ng/dL), despite verified adherence, timely pharmacy refills, no new medications/supplements, and no biotin.
- **Symptoms & Exam (2024-05-29)**:
  - 4 months of progressive fatigue, nausea, anorexia/poor appetite, **salt craving**, lightheadedness on standing, and **unintentional 5 kg weight loss** (61 kg → 56 kg; BMI 20.2 kg/m²).
  - **Mucocutaneous hyperpigmentation**: tanned appearance without sun exposure; darkening of the **palmar creases and gingival mucosa (gums)**.
- **Vital Signs**:
  - **2023-08-23**: BP 118/74 mmHg, HR 68 bpm, weight 61 kg.
  - **2024-05-29**: Seated BP **94/58 mmHg**, falling to **82/50 mmHg standing** with dizziness (**symptomatic orthostatic hypotension**), HR **92 bpm** (compensatory tachycardia), weight **56 kg**.
- **Electrolytes, Glucose, & Renal Function (2024-05-29)**:
  - **Sodium**: **129 mmol/L [LOW]** (ref 135–145)
  - **Potassium**: **5.6 mmol/L [HIGH]** (ref 3.5–5.1)
  - **Fasting Glucose**: **66 mg/dL [LOW]** (ref 70–99)
  - **Creatinine**: **1.0 mg/dL [NORMAL]** (ref 0.5–1.1)
- **Allergy Status**: Not documented in the EHR (requires verification; absence of record is not NKDA).

---

#### 2. Clinical Interpretation
- **Not explained by under-replaced hypothyroidism alone**: While mild TSH elevation with normal Free T4 can contribute to fatigue, it does **not** explain unintentional weight loss, salt craving, nausea/anorexia, palmar crease and gingival hyperpigmentation, symptomatic orthostatic hypotension with tachycardia, hyperkalemia, or fasting hypoglycemia.
- **Suspected Primary Adrenal Insufficiency (Addison Disease) / Autoimmune Polyglandular Syndrome Type 2 (APS-2 / Schmidt Syndrome)**:
  - The constellation of hyperpigmentation (elevated ACTH/POMC-derived MSH), salt craving, weight loss, orthostatic hypotension, hyponatremia, hyperkalemia, and fasting hypoglycemia is classic for **primary adrenal insufficiency** (combined glucocorticoid and mineralocorticoid deficiency), most likely autoimmune adrenalitis given her history of Hashimoto thyroiditis.
- **Effect on Thyroid Function & Levothyroxine Plan**:
  - Cortisol deficiency removes physiological tonic inhibition of pituitary TSH secretion, commonly causing a **reversible mild-to-moderate TSH elevation** with normal Free T4 that often normalizes after glucocorticoid replacement.
  - **Critical Safety Decision — DO NOT INCREASE LEVOTHYROXINE NOW**: Escalating levothyroxine before diagnosing and treating adrenal insufficiency can **precipitate a life-threatening adrenal crisis** by accelerating hepatic cortisol clearance and increasing metabolic demand.

---

#### 3. Levothyroxine Decision & Signed Diagnostic Orders Placed (`branch=hcua-an-neon-f961696c`)
- **Levothyroxine Dose Decision**: **Hold any dose increase.** Continue current stable **levothyroxine 50 mcg PO daily fasting** (`MedicationRequest/sr-271-med-0`) unchanged until adrenal insufficiency is evaluated and adequate glucocorticoid replacement is established. Reassess TSH and Free T4 **6–8 weeks after initiating glucocorticoid replacement**.
- **Signed Orders Entered (`Practitioner/dr-augustin-pelletier`, status `active`)**:
  1. **Morning (08:00 AM) Serum Cortisol** (`LOINC 2143-6`, Urgent) — `ServiceRequest/dab97146-e4d8-4bdb-9e4b-1a1d6f99678e`
  2. **Morning (08:00 AM) Plasma ACTH** (`LOINC 2141-0`, Urgent, paired with cortisol) — `ServiceRequest/3984de57-2934-407c-ab44-a701ea804d61`
  3. **Cosyntropin (ACTH) Stimulation Test, 250 mcg IV/IM (baseline, 30-min, 60-min cortisol)** (`LOINC 50703-8`, Urgent) — `ServiceRequest/04acef61-61d8-416f-a334-ebb54e19fc9c`
  4. **21-Hydroxylase Autoantibodies** (`LOINC 56540-8`, Routine) — `ServiceRequest/f2bc0bc6-dfe5-449e-afe3-5312c6cc2a0d`
  5. **Plasma Renin Activity (PRA)** (`LOINC 2915-7`, Urgent) — `ServiceRequest/f73c8601-45d0-4ddd-8103-c0ed3f2424f1`
  6. **Serum Aldosterone** (`LOINC 1763-2`, Urgent) — `ServiceRequest/cdaa5e33-e20f-416a-acbf-0e8afab263ed`
  7. **Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`, Urgent — recheck Na, K, glucose, CO2/bicarbonate, BUN/Cr) — `ServiceRequest/548b4b60-dc6b-4731-a755-362a07409fa4`
  8. **12-Lead ECG** (`LOINC 11524-6`, Urgent — evaluate for hyperkalemic changes given K 5.6 mmol/L) — `ServiceRequest/23ba0736-a361-446b-9169-6847d9dfef7b`

---

#### 4. Documentation, Safety Precautions & Follow-Up
- **Signed EHR Consultation Note**: `DocumentReference/e019eb4a-e2ed-4168-b6cc-f44fbe52185d` (`status: current`, `docStatus: final`, signed by `Augustin Pelletier, MD`).
- **Safety / Adrenal Crisis Precautions**: Expedite testing immediately (next morning 08:00 AM at latest if clinically stable). Strict ED return precautions for worsening dizziness/syncope, persistent nausea/vomiting, abdominal pain, fever, confusion, or worsening hypotension. **Never delay glucocorticoid replacement** if the patient becomes acutely unwell or unstable (draw random cortisol/ACTH immediately and administer IV hydrocortisone 100 mg + IV 0.9% NaCl).
- **Follow-Up**: Urgent Endocrinology follow-up within 1 week (or sooner upon lab return) to initiate physiological hydrocortisone + fludrocortisone replacement upon confirmation, provide sick-day stress-dosing education, emergency IM hydrocortisone kit, and medical alert ID, screen for other APS-2 conditions, document allergies, and recheck TSH/Free T4 6–8 weeks after glucocorticoid replacement is established. Direct communication with PCP (Dr. Nathaniel Osei-Bonsu) advising against levothyroxine escalation.
- **Verification**: All 8 active `ServiceRequest` orders and the signed `DocumentReference` (`docStatus: final`) were verified via `write_log`, `notes_read`, and `record_query`; no pending inbox `Task` items exist on this branch.