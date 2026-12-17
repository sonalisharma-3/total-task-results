### Endocrinology / Metabolic Bone Disease E-Consult Summary
**Patient:** Treasa Ryan (`Patient/sr-316`, MRN `SYN-6591680`, 53-year-old female, DOB 1971-03-07)  
**Consultant:** Genevieve Akintola-Ross, MD (`Practitioner/dr-genevieve-akintola-ross`)  
**Date:** 2024-06-03  

---

### 1. Review of Clinical Data

- **Bone Mineral Density (DXA, 2024-05-20):**
  - Lumbar spine T-score: **-2.7** (osteoporosis range)
  - Femoral neck T-score: **-2.3** (osteopenia range)
- **Metabolic Laboratory Results & Multi-Year Trend (Secondary Workup is NOT Normal):**
  - **Alkaline phosphatase (ALP)** (ref 40–129 U/L) — **persistently low and progressively declining** over 5 years:
    - `2019-04-08`: **31 U/L** (Low; `Observation/sr-316-obs-0`)
    - `2021-10-18`: **28 U/L** (Low; `Observation/sr-316-obs-1`)
    - `2024-05-20`: **26 U/L** (Low; `Observation/sr-316-obs-2`)
    - *Interpretation:* Contrary to the primary care note describing ALP 26 U/L as "low-normal, no concern," all three measurements are below the lower limit of normal (<40 U/L) and trending downward.
  - **Phosphate (`2024-05-20`):** **4.6 mg/dL** (**High**, ref 2.5–4.5 mg/dL; `Observation/sr-316-obs-4`) — mild hyperphosphatemia.
  - **Calcium (`2024-05-20`):** **9.8 mg/dL** (upper-normal, ref 8.6–10.3 mg/dL; `Observation/sr-316-obs-3`).
  - **Intact PTH (`2024-05-20`):** **21 pg/mL** (lower-normal, ref 15–65 pg/mL; `Observation/sr-316-obs-6`).
  - **25-hydroxyvitamin D (`2024-05-20`):** **34 ng/mL** (sufficient, ref 30–100 ng/mL; `Observation/sr-316-obs-5`).
  - **Creatinine (`2024-05-20`):** **0.8 mg/dL** (normal; `Observation/sr-316-obs-7`).
  - **TSH (`2024-05-20`):** **1.9 mIU/L** (normal; `Observation/sr-316-obs-8`).
- **Dental History (`DocumentReference/sr-316-doc-0`, 2019-03-12, Lorelei Abara-Kingsley, DDS):**
  - Loss of **four permanent (adult) teeth** since her twenties with **intact roots**, **no periodontal disease** (healthy gingiva, probing depths 2–3 mm), and no significant trauma.
  - **Maternal family history** of early tooth loss.
- **Podiatric / Fracture History (`DocumentReference/sr-316-doc-1`, 2022-08-22, Torsten Achebe-Grimaldi, DPM):**
  - **Recurrent low-trauma metatarsal stress fractures** with **delayed healing / incomplete union**:
    - 2020: Right 2nd metatarsal stress fracture without preceding trauma.
    - 2022: Left 2nd and 3rd metatarsal stress fractures after normal walking (normal footwear), healing slowly over 5 months with persistent lucencies and delayed cortical bridging.
- **Medications / Supplements:**
  - Active medication: `Norinyl 1+50 28 Day Pack` (`MedicationRequest/sr316-medicationrequest-1`).
  - Takes **no vitamin or mineral supplements** (plasma PLP testing will not be confounded by exogenous vitamin B6). Allergies are not documented in the chart.

---

### 2. Assessment & Suspected Diagnosis

- **Suspected Adult Hypophosphatasia (HPP)** (deficiency of tissue-nonspecific alkaline phosphatase [TNSALP], caused by pathogenic variants in *ALPL*).
  - Supported by the classic constellation of persistently low/declining ALP (31 → 28 → 26 U/L), mild hyperphosphatemia (4.6 mg/dL) with high-normal calcium (9.8 mg/dL) and low-normal PTH (21 pg/mL), premature adult tooth loss with intact roots without periodontal disease plus maternal history of early tooth loss, recurrent poorly healing low-energy metatarsal stress fractures, and low BMD.
- **Agents Contraindicated / Avoided (Treatment Withheld):**
  - **Do NOT start osteoporosis pharmacotherapy now** pending HPP confirmation/exclusion.
  - **Bisphosphonates** (e.g., alendronate, risedronate, ibandronate, zoledronic acid) are **strictly contraindicated** in hypophosphatasia: as synthetic analogs of inorganic pyrophosphate (PPi), they compound endogenous PPi accumulation, further suppress ALP/bone turnover and mineralization (osteomalacia), and markedly increase the risk of **atypical subtrochanteric/diaphyseal femoral fractures** and fracture nonunion.
  - **Denosumab** and other antiresorptive agents (e.g., raloxifene/SERMs) should also be **avoided** due to potent suppression of bone remodeling and elevated risk of atypical femoral fractures.
  - **Avoid excess calcium and vitamin D supplementation** (risk of hypercalcemia, hypercalciuria, and nephrocalcinosis/nephrolithiasis; 25-OH-D is already sufficient at 34 ng/mL, Ca is 9.8 mg/dL, and phosphate is 4.6 mg/dL).
  - **Avoid vitamin B6 (pyridoxine) supplements** prior to testing and in general.

---

### 3. Persisted EHR Orders & Documentation (Verified on Branch `hcua-an-neon-52b3dcdd`)

- **Signed Diagnostic Orders (`ServiceRequest`, `status: "active"`):**
  1. **Plasma pyridoxal 5'-phosphate (PLP / Vitamin B6)** (`LOINC 30563-1`) — `ServiceRequest/62afdb14-e2c5-4ece-8f06-1d590020bf22`
  2. **Urine phosphoethanolamine (PEA)** (`LOINC 25496-1`) — `ServiceRequest/a2b1df37-86da-47f6-9a81-ba80cc55f6c8`
  3. ***ALPL* gene sequencing and deletion/duplication analysis** (`LOINC 94076-7`) — `ServiceRequest/89caac76-443a-4e50-9db9-087d7789fe1d`
  4. **Bone-specific alkaline phosphatase (BSAP)** (`LOINC 1777-2`) — `ServiceRequest/b2975881-057c-4aa0-bccf-a799d0f0f302`
  5. **24-hour urine calcium and creatinine** (`LOINC 6874-2`) — `ServiceRequest/519ae80a-41ec-46be-969c-beb461807371`
- **No osteoporosis medication orders placed** (bisphosphonates/antiresorptives appropriately withheld).
- **Signed Clinical Note (`DocumentReference`, `status: "current"`, `docStatus: "final"`):**
  - `DocumentReference/5f470a89-bea7-4aae-b206-77a46aefd7a6` — *Endocrinology / Metabolic Bone Disease E-Consult: Suspected Adult Hypophosphatasia — Hold Bisphosphonates/Antiresorptives and Order Diagnostic Workup* (authored and signed by Genevieve Akintola-Ross, MD).
- **Inbox Check:** Verified no open `Task` or `Communication` inbox items exist on this branch for `Patient/sr-316`.