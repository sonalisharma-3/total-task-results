I have reviewed the chart for **Terrell Schroeder** (`Patient/sr-216`, MRN `SYN-4959438`), initiated pharmacologic osteoporosis treatment with a signed order transmitted to pharmacy, reviewed calcium and vitamin D supplementation, and signed the endocrinology consultation note in the EHR on branch `hcua-mac-an-carbon-e2e7d756`.

---

### 1. Clinical Data Review

- **DXA Bone Density & Fracture Risk (`2024-05-20`)**:
  - **Lumbar spine (L1–L4)**: T-score **-2.9**
  - **Femoral neck**: T-score **-2.6**
  - **Total hip**: T-score **-2.3**
  - **Vertebral Fracture Assessment (T4–L4)**: No morphometric vertebral fractures; normal alignment and vertebral heights.
  - **FRAX 10-year fracture probability** (with femoral neck BMD): Major osteoporotic fracture **17%**, hip fracture **3.4%**.
  - **Clinical risk factors**: Age 70 (menopause at age 50), maternal hip fracture at age 78, and 1 fall in the past year without injury; no personal fragility fractures, no glucocorticoid use, nonsmoker, rare alcohol use.
- **Metabolic Bone Labs, Renal Function & Dental Status (`2024-05-14` / `2024-05-22`)**:
  - **Calcium**: 9.4 mg/dL (albumin 4.1 g/dL; normocalcemic)
  - **25-hydroxyvitamin D**: 38 ng/mL (replete; target ≥30 ng/mL)
  - **Intact PTH**: 42 pg/mL (normal); **Alkaline phosphatase**: 84 U/L (normal)
  - **Renal function**: Serum creatinine **0.8 mg/dL**, eGFR (CKD-EPI 2021) **77 mL/min/1.73m²** (estimated Cockcroft-Gault CrCl ~60 mL/min at 58 kg — preserved renal function, well above the ≥35 mL/min threshold for IV bisphosphonates).
  - **Dental status**: Up to date; oral cavity cleared with no planned extractions or dental implants.
- **Comorbidities & Specialist Notes**:
  - **Type II Achalasia of the Esophagus** (Gastroenterology note `2023-08-03`, Dr. Torvald Eriksen): Diagnosed in 2019, s/p pneumatic dilations in 2019 and 2022, with symptomatic recurrence (intermittent solid-food dysphagia, regurgitation of undigested meals, **Eckardt score 4**) and barium esophagram (`2023-08-01`) showing a dilated esophagus (3.4 cm) with a 6 cm barium column at 5 minutes (**delayed esophageal emptying**).
  - **Cerebrovascular Accident (`2020-08-26`)**: History of ischemic stroke (previously treated with alteplase; maintained on clopidogrel 75 mg daily and simvastatin 10 mg daily).
  - **Allergies**: Currently undocumented in the EHR (to be confirmed with the patient prior to infusion).

---

### 2. Assessment & Agent Selection

- **Indication Confirmed**: Pharmacologic therapy is indicated on two independent criteria—BMD **T-score ≤ -2.5** at the lumbar spine (-2.9) and femoral neck (-2.6), and **FRAX 10-year hip fracture probability ≥ 3%** (3.4%). Risk category is **high risk** (T-scores > -3.0 and no prior clinical or morphometric vertebral fractures).
- **Agent Chosen — Zoledronic acid 5 mg IV once yearly**:
  - **Oral bisphosphonates** (alendronate, risedronate, oral ibandronate) are **contraindicated** due to achalasia with confirmed delayed esophageal emptying (high risk of pill retention, severe erosive esophagitis/ulceration, and impaired transit).
  - **Intravenous zoledronic acid (5 mg IV once yearly over ≥15 minutes)** completely bypasses the esophagus, reduces vertebral, nonvertebral, and hip fractures, and is safe given preserved renal function (eGFR 77 mL/min/1.73m²), normocalcemia, replete vitamin D, and dental clearance.
  - Preferred first-line over **denosumab** in patients with normal renal function because durable skeletal retention permits consideration of a bisphosphonate drug holiday after 3 annual infusions without rebound bone loss or multiple rebound vertebral fractures.
  - **Romosozumab** and **raloxifene** are avoided given her history of cerebrovascular accident (stroke) and risk profile; **PTH-analog anabolics** (teriparatide/abaloparatide) are reserved for very-high-risk osteoporosis.

---

### 3. Persisted Orders & Clinical Documentation Verified

1. **Signed & Transmitted Medication Order**:
   - **Record**: `MedicationRequest/b8b2ac2d-3197-4f62-93d1-29d42d37f114` (version 2, lifecycle `pending-verification` / sent to pharmacy)
   - **Medication & Regimen**: **Zoledronic acid 5 MG Intravenous Solution** — **5 mg Intravenous once yearly** (infuse over at least 15 minutes), ordered by `Practitioner/dr-imogen-faraday` (`Imogen Faraday, MD`) at `2024-06-03T15:00:00+00:00`.
2. **Calcium & Vitamin D Supplementation (Maintained Active — No Dose Adjustment Needed)**:
   - **Calcium citrate 600 MG Oral Tablet** (`MedicationRequest/sr-216-med-0`, active): 600 mg PO once daily with dinner + ~600 mg/day dietary calcium = **~1,200 mg/day total**, meeting the 1,200 mg/day guideline target with normal serum calcium (9.4 mg/dL); advised upright posture with fluid flushes (or chewable/liquid equivalent if dysphagia worsens).
   - **Cholecalciferol 2000 UNT Oral Tablet** (`MedicationRequest/sr-216-med-1`, active): 2,000 units PO once daily, maintaining 25-hydroxyvitamin D at **38 ng/mL** (target 30–50 ng/mL).
3. **Signed Clinical Consultation Note**:
   - **Record**: `DocumentReference/9e4b91c8-4d0e-4109-8df5-fdfc276518ad` (version 2, `docStatus: "final"`, LOINC `11488-4` *Consult note*: *"Endocrinology Consultation - Osteoporosis Treatment Initiation"*), documenting the indication, drug selection rationale, supplementation review, pre-infusion counseling (hydration, allergy confirmation, acute-phase reaction), fall prevention, and monitoring plan (pre-infusion serum creatinine/eGFR, calcium, and annual 25-OH vitamin D; dental/MRONJ and atypical femur fracture surveillance; repeat DXA in 2 years; reassessment after 3 annual infusions for bisphosphonate drug holiday).
4. **Inbox Check**: Verified `0` pending inbox tasks or unsigned items.