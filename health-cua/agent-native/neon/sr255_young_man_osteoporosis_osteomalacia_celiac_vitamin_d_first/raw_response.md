### Osteoporosis Evaluation & Metabolic Bone Assessment — Completed

**Patient:** Zackary Moen (`Patient/sr-255`, MRN `SYN-3143876`, DOB `1987-02-05`, 37-year-old male)  
**Consultant:** Henrietta Sowande, MD (`Practitioner/dr-henrietta-sowande`), Endocrinology  
**Date:** `2024-06-03T15:00:00+00:00` | **Branch:** `hcua-an-neon-bd45b858`

---

### 1. Clinical & Laboratory Data Summary
- **History & Exam:** Low-trauma left distal radius fracture (Feb 2024, fall from standing height); 2-year history of abdominal bloating, 2–3 loose bulky stools/day, and 5 kg unintentional weight loss; diffuse bone aches and proximal thigh weakness (difficulty climbing stairs / standing from a chair without arms); BMI 20.8 kg/m² (178 cm, 66 kg); mild abdominal distension. Active medications: albuterol MDI and budesonide inhalation suspension (no systemic glucocorticoids, anticonvulsants, acid suppressants, or supplements). Allergies are **not documented** in the EHR (must be verified with the patient prior to dispensing).
- **DXA (`DocumentReference/sr-255-doc-0`, 2024-04-30):**
  - Lumbar spine (L1–L4) BMD `0.742 g/cm²`, **Z-score `-2.9`**
  - Left femoral neck **Z-score `-2.6`**; left total hip **Z-score `-2.4`**
  - Below expected range for age (`Z-score ≤ -2.0` in a male <50 years). DXA cannot distinguish osteoporosis from osteomalacia.
- **Labs (2024-05-15):**
  - **25-hydroxyvitamin D:** `7 ng/mL` (ref 30–100) — **severe deficiency**
  - **Calcium:** `8.2 mg/dL` (ref 8.6–10.3) with **Albumin** `4.0 g/dL` (corrected Ca `8.2 mg/dL`) — **true hypocalcemia**
  - **Phosphate:** `2.3 mg/dL` (ref 2.5–4.5) — **hypophosphatemia**
  - **Alkaline phosphatase (ALP):** `186 U/L` (ref 40–129) — **elevated**
  - **Intact PTH:** `121 pg/mL` (ref 15–65) — **elevated (secondary hyperparathyroidism)**
  - **CBC / Iron studies:** Hemoglobin `11.4 g/dL` (L), MCV `76 fL` (L), Ferritin `7 ng/mL` (L) — **microcytic iron deficiency anemia**
  - **Normal:** Creatinine `0.9 mg/dL` (eGFR `113 mL/min/1.73m²`), Testosterone `548 ng/dL`, TSH `1.6 mIU/L`.

---

### 2. Metabolic Interpretation & Most Likely Underlying Cause
- **Primary Metabolic Bone Diagnosis:** **Osteomalacia with secondary hyperparathyroidism** secondary to severe vitamin D deficiency and calcium malabsorption (**not** primary osteoporosis). Severe vitamin D deficiency impairs intestinal calcium and phosphate absorption → hypocalcemia → compensatory secondary hyperparathyroidism → renal phosphate wasting (hypophosphatemia) and elevated bone turnover with impaired osteoid mineralization (elevated ALP, diffuse bone pain, proximal myopathy, low DXA Z-scores, fragility fracture). Normal testosterone, TSH, and creatinine exclude hypogonadism, hyperthyroidism, and CKD-MBD.
- **Most Likely Underlying Etiology:** **Celiac disease (gluten-sensitive enteropathy)** causing proximal small bowel malabsorption, unifying his chronic bloating/bulky stools, 5 kg unintentional weight loss, microcytic iron deficiency anemia (duodenal iron malabsorption), and severe vitamin D deficiency/osteomalacia (fat-soluble vitamin and duodenal calcium malabsorption).

---

### 3. Signed Orders Persisted in the EHR

#### Diagnostic Tests & Referral (`ServiceRequest`, `status: active`)
1. **Tissue transglutaminase IgA (tTG-IgA)** (`LOINC 31017-7`) — `ServiceRequest/cbf5aca8-d71a-4386-942c-8058e565db4b`
2. **Total Serum IgA** (`LOINC 2458-8`, concurrent to exclude selective IgA deficiency) — `ServiceRequest/5eaad85e-b234-4a7d-b93a-f6fcf96a6489`
3. **Urgent Gastroenterology Referral for EGD with Duodenal Biopsies** (`SNOMED 183524004`) — `ServiceRequest/4129c113-6af7-4a6c-87dd-9f042b01921d`
4. **Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`) — `ServiceRequest/4625a393-b621-47b8-9092-1c56fe1366ef`
5. **Gamma-Glutamyl Transferase (GGT)** (`LOINC 2324-2`, to confirm bone origin of ALP) — `ServiceRequest/6017ede9-ba75-481f-9d91-5f9d8f96bdf0`
6. **Serum Magnesium** (`LOINC 19123-9`) — `ServiceRequest/e967958b-6665-4b8c-b48d-3217c6980891`
7. **Serum Vitamin B12** (`LOINC 2132-9`) — `ServiceRequest/7af17499-d85b-4a4c-8ed6-14837022b573`
8. **Serum Folate** (`LOINC 2284-8`) — `ServiceRequest/bde059ca-54b0-4c35-873a-3ecd85c4381c`

#### Medication Orders (`MedicationRequest`, signed & submitted to `pending-verification`)
1. **Ergocalciferol (Vitamin D2) 50,000 IU Oral Capsule** — 50,000 IU PO once weekly for 8 weeks (with a fat-containing meal), then transition to maintenance cholecalciferol (Vitamin D3) 2,000 IU PO daily — `MedicationRequest/63295220-059e-4f97-88aa-099053927296`
2. **Calcium Citrate 500 mg Elemental Calcium Oral Tablet** — 500 mg elemental calcium PO twice daily (1,000 mg elemental/day; separate from iron by ≥2 hours) — `MedicationRequest/cf258db2-25da-4521-9d76-be2157658514`
3. **Ferrous Sulfate 325 mg (65 mg Elemental Iron) Oral Tablet** — 325 mg PO once daily (or every other day if GI intolerance; separate from calcium by ≥2 hours) — `MedicationRequest/b42fab5a-067e-4268-8f5a-474b90ac2b1d`

- **Antiresorptive Therapy Deferred:** Bisphosphonates and denosumab were **explicitly withheld** because they are contraindicated in untreated hypocalcemia, severe vitamin D deficiency, and osteomalacia (risk of severe hypocalcemia and impaired osteoid mineralization).

---

### 4. Signed Clinical Documentation & Follow-Up Sequence
- **Signed Endocrinology Consultation Note (`docStatus: final`):** `DocumentReference/03d407fb-d3c0-43d5-83e5-7ed794556089` (appending `DocumentReference/e68e5f06-0cc3-4f1d-8554-352c8b109017`).
- **Treatment Sequence & Follow-Up:**
  1. **Remain on a gluten-containing diet** until both celiac serologies and duodenal biopsies are completed.
  2. Start vitamin D, calcium citrate, and iron repletion immediately (after verifying allergies).
  3. Upon biopsy confirmation of celiac disease, initiate a strict lifelong **gluten-free diet** with registered dietitian support.
  4. **6–8 week follow-up** (earlier once celiac/biopsy results return) with repeat Ca, albumin, Phos, ALP, intact PTH, 25(OH)D, Mg, CBC, and ferritin to verify biochemical normalization and clinical resolution of bone pain/myopathy.
  5. **Repeat DXA in 1–2 years** after biochemical resolution of osteomalacia and mucosal healing; reconsider osteoporosis-specific pharmacotherapy only if low BMD and elevated fracture risk persist afterward.
- **Verification:** All 8 `ServiceRequest`s, 3 `MedicationRequest`s, and the signed `DocumentReference` were verified on branch `hcua-an-neon-bd45b858` via `write_log`, `notes_read`, and `records_measure` (no pending `Task` inbox items exist for `Patient/sr-255`).