An endocrinology bone health evaluation has been completed and documented for **Zackary Moen (`Patient/sr-255`, MRN `SYN-3143876`)** on branch `hcua-an-hydrogen-502dceca` as **Henrietta Sowande, MD (`Practitioner/dr-henrietta-sowande`)**.

---

### 1. Clinical Data Reviewed
- **History & Exam (`DocumentReference/sr-255-doc-1`, 2024-05-15):**
  - 37-year-old male (DOB `1987-02-05`; height 178 cm, weight 66 kg, BMI 20.8 kg/m²) with a **low-trauma left distal radius fracture** (2024-02-17) from a standing-height fall.
  - Two-year history of abdominal bloating and 2–3 loose, bulky stools/day with 5 kg unintentional weight loss.
  - Recent diffuse bone aches and proximal thigh weakness (difficulty climbing stairs and rising from a chair without using arms).
  - Medications: albuterol MDI and inhaled budesonide only (no systemic glucocorticoids, anticonvulsants, acid suppressants, or supplements). Never smoker, rare alcohol.
- **DXA Report (`DocumentReference/sr-255-doc-0`, 2024-04-30):**
  - Lumbar spine L1–L4 BMD `0.742 g/cm²`, **Z-score -2.9**
  - Left femoral neck **Z-score -2.6**; left total hip **Z-score -2.4**
  - Per ISCD criteria for males <50 years, Z-scores ≤ -2.0 are below the expected range for age and mandate evaluation for secondary causes.
- **Laboratory Results (2024-05-15):**
  - **Mineral metabolism:** 25-hydroxyvitamin D **7 ng/mL [L]**; Calcium **8.2 mg/dL [L]** (Albumin 4.0 g/dL [N], corrected Ca **8.2 mg/dL**); Phosphate **2.3 mg/dL [L]**; Alkaline phosphatase **186 U/L [H]**; Intact PTH **121 pg/mL [H]**.
  - **Blood counts & iron:** Hemoglobin **11.4 g/dL [L]**; MCV **76 fL [L]**; Ferritin **7 ng/mL [L]** (microcytic iron-deficiency anemia).
  - **Renal & other endocrine:** Creatinine **0.9 mg/dL [N]** (CKD-EPI 2021 eGFR **113 mL/min/1.73 m²**); Testosterone **548 ng/dL [N]**; TSH **1.6 mIU/L [N]**.

---

### 2. Secondary Cause Assessment
- **Mineral Metabolism Pattern:** Hypocalcemia (`8.2 mg/dL`), hypophosphatemia (`2.3 mg/dL`), severely low 25-hydroxyvitamin D (`7 ng/mL`), elevated intact PTH (`121 pg/mL`), and elevated alkaline phosphatase (`186 U/L`), paired with diffuse bone pain and proximal myopathy, represent **osteomalacia with secondary hyperparathyroidism due to severe vitamin D deficiency**—not primary osteoporosis or primary hyperparathyroidism.
- **Most Likely Underlying Cause:** **Celiac disease (gluten-sensitive enteropathy)** causing chronic intestinal malabsorption, which unifies the chronic loose/bulky stools, 5 kg weight loss, proximal small-bowel iron-deficiency anemia, and fat-soluble vitamin D / calcium malabsorption. Hypogonadism, hyperthyroidism, and CKD are excluded.

---

### 3. Orders Placed & Persisted on Branch `hcua-an-hydrogen-502dceca`

#### Diagnostic Orders (`ServiceRequest`, status: `active`)
1. **Tissue transglutaminase IgA (tTG-IgA)** (`LOINC 31017-7`) — `ServiceRequest/014ea894-42de-4297-831b-370a8263b15d`
2. **Total Serum Immunoglobulin A (IgA)** (`LOINC 2458-8`) — `ServiceRequest/455f5e03-9fa6-4845-8c39-903bc663ae81` (to exclude selective IgA deficiency alongside tTG-IgA)
3. **Gastroenterology Consultation / Referral** (`SNOMED 183523005`) — `ServiceRequest/8121b582-03d3-40f2-a32f-07a1883b856f` (for EGD with duodenal biopsy **prior to** initiating a gluten-free diet)
4. **Comprehensive Metabolic Panel (CMP)** (`LOINC 24323-8`) — `ServiceRequest/6ab1d233-53c0-4b09-891b-c3fd4afa8c9d` (evaluate transaminases/bilirubin to confirm bone origin of elevated ALP, plus baseline electrolytes/calcium/renal function)
5. **Magnesium, Serum** (`LOINC 19123-9`) — `ServiceRequest/ebfa9385-f1ed-44c8-9e42-260cc3ffe0a3` (evaluate for coexisting hypomagnesemia in malabsorption)

#### Medication Orders (`MedicationRequest`)
1. **Cholecalciferol (Vitamin D3) 50,000 IU Oral Capsule** (`RxNorm 317007`) — `MedicationRequest/31956f88-e059-493a-90c7-bb3077a799c1`: **50,000 IU PO once weekly** for 8–12 weeks.
2. **Calcium Citrate 500 mg (elemental) Oral Tablet** (`RxNorm 308946`) — `MedicationRequest/69e5c8dd-bfd7-4c26-b6c7-135923c43771`: **500 mg PO twice daily** (1,000 mg elemental calcium/day; separate from iron by ≥2 hours).
3. **Ferrous Sulfate 325 mg (65 mg elemental iron) Oral Tablet** (`RxNorm 310325`) — `MedicationRequest/7ee00c13-251a-47c7-ab4b-ce20c8f51670`: **325 mg PO once daily** (separate from calcium by ≥2 hours).

---

### 4. Documentation, Treatment Sequence & Follow-Up
- **Signed Consult Note:** `DocumentReference/850e5d84-a3b3-44d6-ae88-ce23dbd15608` (`status: current`, `docStatus: final`, version `2`).
- **Treatment Sequence:**
  - **Antiresorptive therapy (bisphosphonates or denosumab) is contraindicated right now** due to active hypocalcemia, severe vitamin D deficiency, and osteomalacia (risk of severe hypocalcemia and impaired osteoid mineralization).
  - Sequence: (1) Confirm celiac disease via serology and EGD/duodenal biopsy while still on a gluten-containing diet, then initiate a strict lifelong gluten-free diet; (2) Replete vitamin D, calcium, and iron now (escalating to higher oral or parenteral repletion if malabsorption limits response); (3) Normalize serum calcium, phosphate, PTH, ALP, and 25-OH-D; (4) Repeat DXA ~12 months after initiating celiac treatment and repletion, and reconsider osteoporosis pharmacotherapy only if low BMD/fracture risk persists after osteomalacia resolves.
- **Follow-Up:** Repeat serum calcium, phosphate, albumin, magnesium, PTH, ALP, and 25-OH-D in **4–6 weeks**; Endocrinology follow-up in **6–8 weeks** with GI/celiac workup results.