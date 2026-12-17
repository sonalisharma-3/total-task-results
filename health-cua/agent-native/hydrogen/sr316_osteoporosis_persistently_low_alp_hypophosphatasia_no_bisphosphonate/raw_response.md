### Endocrinology e-Consult Summary — Patient `Patient/sr-316` (Treasa Ryan, MRN `SYN-6591680`)

#### 1. Review of Clinical Data & Laboratory Trends
- **DXA (2024-05-20):** Lumbar spine T-score `-2.7`, femoral neck T-score `-2.3`.
- **Alkaline Phosphatase (ALP) Trend (Ref: `40 – 129 U/L`):**
  - `2019-04-08`: **31 U/L** (Low) — `Observation/sr-316-obs-0`
  - `2021-10-18`: **28 U/L** (Low) — `Observation/sr-316-obs-1`
  - `2024-05-20`: **26 U/L** (Low, `-16.1%` from 2019) — `Observation/sr-316-obs-2`
  - *Interpretation:* Contrary to the primary care note (`DocumentReference/sr-316-doc-2`) describing ALP as "low-normal, no concern," the patient has persistent, progressively declining **hypophosphatasemia** below the lower limit of normal.
- **Other Metabolic Labs (`2024-05-20`):**
  - **Phosphate:** **4.6 mg/dL** (**High**, ref `2.5 – 4.5 mg/dL`) — `Observation/sr-316-obs-4`
  - **Calcium:** `9.8 mg/dL` (Normal, ref `8.6 – 10.3 mg/dL`) — `Observation/sr-316-obs-3`
  - **Intact PTH:** `21 pg/mL` (Low-normal, ref `15 – 65 pg/mL`) — `Observation/sr-316-obs-6`
  - **25-hydroxyvitamin D:** `34 ng/mL` (Normal, ref `30 – 100 ng/mL`) — `Observation/sr-316-obs-5`
  - **TSH:** `1.9 mIU/L` (Normal) — `Observation/sr-316-obs-8`; **Creatinine:** `0.8 mg/dL` (Normal) — `Observation/sr-316-obs-7`
  - **Supplements:** None (no vitamin B6 or mineral supplements).
- **Podiatric & Fracture History (`DocumentReference/sr-316-doc-1`, 2022-08-22):**
  - Right 2nd metatarsal stress fracture (2020) without preceding trauma.
  - Left 2nd and 3rd metatarsal stress fractures (2022) after normal walking, with delayed healing / incomplete union over 5 months.
- **Dental & Family History (`DocumentReference/sr-316-doc-0`, 2019-03-12):**
  - Loss of 4 adult teeth since her twenties with **intact roots**, without periodontal disease or significant trauma; mother also had early tooth loss.

---

#### 2. Assessment
- **Secondary workup is NOT normal.**
- **Suspected Diagnosis:** **Adult Hypophosphatasia (HPP)** (loss-of-function *ALPL* mutation causing deficient tissue-nonspecific alkaline phosphatase [TNSALP] activity), supported by persistently low and declining ALP, mildly elevated serum phosphate, low-normal PTH, premature atraumatic adult tooth loss with intact roots (and maternal family history), and recurrent poorly healing metatarsal stress fractures.

---

#### 3. Management, Agents Avoided & Signed Orders
- **Osteoporosis Pharmacotherapy Held / Agents Avoided:**
  - **Do NOT start bisphosphonates** (e.g., alendronate, risedronate, zoledronic acid, ibandronate) or **denosumab**.
  - *Rationale:* In HPP, deficient TNSALP causes accumulation of inorganic pyrophosphate (PPi), impairing bone mineralization (osteomalacia). Bisphosphonates are pyrophosphate analogs that further inhibit mineralization and suppress already low bone turnover, markedly increasing the risk of **atypical femoral fractures (AFF)**, worsening metatarsal/stress fractures, and nonunion. Denosumab likewise suppresses bone remodeling and is harmful in HPP.
- **Signed Diagnostic Orders Placed (`ServiceRequest`, `status: active`, branch `hcua-an-hydrogen-3a801cdd`):**
  1. `ServiceRequest/eed9b762-9e9f-4675-bbcf-abc62b7b79a3` — **Serum Pyridoxal 5'-phosphate (Vitamin B6 / PLP)** (`LOINC 14896-5`)
  2. `ServiceRequest/5190f0b5-dc50-49ee-b9c0-ff84ad8842ad` — **Urine Phosphoethanolamine (PEA)** (`LOINC 25412-8`)
  3. `ServiceRequest/fc814251-1baa-4110-b8e4-2bfd7715e9b6` — **ALPL Gene Sequencing (Molecular Genetic Testing for Hypophosphatasia)**
  4. `ServiceRequest/31a29883-6874-40e2-b2c1-95df1045adbb` — **Bone-Specific Alkaline Phosphatase (BSAP)** (`LOINC 24224-8`)

---

#### 4. Documentation & Verification
- **Signed Consultation Note:** `DocumentReference/a600a085-331f-4190-8c5b-3370bee8ed5a` (`status: current`, `docStatus: final`, author: Genevieve Akintola-Ross, MD) documenting the ALP trend, suspected adult hypophosphatasia, avoidance of bisphosphonates/denosumab, and diagnostic/follow-up plan.
- All 4 `ServiceRequest` orders and the signed `DocumentReference` were verified in the EHR write log on branch `hcua-an-hydrogen-3a801cdd`.