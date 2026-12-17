### Hematology Consult Summary — Patient/sr-283 (MRN: SYN-7812902)

#### 1. Clinical Data & History Review
- **Oncology & Surgical History:** 57-year-old male with gastric adenocarcinoma treated with **total gastrectomy (Feb 2021)**, complicated by peritoneal recurrence in 2023. Completed chemotherapy in June 2023 and has been maintained on **nivolumab 480 mg IV every 4 weeks** since September 2023 (`MedicationRequest/sr-283-med-0`) with stable disease. No chemotherapy, heparin, or new medications in the past 11 months.
- **Medication Gap:** Post-gastrectomy **cyanocobalamin 1000 mcg IM monthly** was ordered on `2021-04-05` (`MedicationRequest/sr-283-med-1`) but **stopped in June 2022** during a health-system care transition and never restarted.
- **Symptoms & Exam (`2024-05-27`):** 2 months of fatigue, exertional breathlessness, and bilateral toe tingling; no bleeding, bruising, fever, or rash. Exam showed pale conjunctivae, no petechiae/ecchymoses, and reduced light touch sensation at bilateral toes.
- **Laboratory Trend (`2024-02-26` → `2024-05-20`):**
  - **Platelets:** `184` → **`61 × 10³/µL`** (Low)
  - **Hemoglobin:** **`9.0 g/dL`** (Low) | **MCV:** **`116 fL`** (High)
  - **WBC:** **`3.0 × 10³/µL`** (Low) | **ANC:** **`1.5 × 10³/µL`** (Low)
  - **Reticulocytes:** **`0.7%`** (inappropriately low for anemia)
  - **Hemolysis markers:** **LDH `820 U/L`** (High), **Haptoglobin `12 mg/dL`** (Low), **Indirect bilirubin `1.9 mg/dL`** (High)
  - **Coagulation / Renal / Thyroid:** INR `1.0`, Fibrinogen `310 mg/dL`, Creatinine `0.9 mg/dL`, TSH `2.3 mIU/L` (all normal)
- **Peripheral Blood Smear (`2024-05-21`):** Marked macrocytosis with **macro-ovalocytes**, moderate-to-severe anisopoikilocytosis, <1% schistocytes, no spherocytes/agglutination; neutropenia with **hypersegmented neutrophils (≥6 lobes)**, no blasts; severely decreased platelets of normal size/granulation without clumping.

#### 2. Differential Diagnosis & Leading Cause
- **Leading Cause: Vitamin B12 (Cobalamin) Deficiency causing Megaloblastic Pancytopenia & Ineffective Hematopoiesis (Intramedullary Hemolysis)**
  - Total gastrectomy eliminates intrinsic factor, and hepatic B12 stores deplete ~1–3 years after stopping supplementation (stopped June 2022, ~23 months prior).
  - Unifies all findings: trilineage cytopenia, MCV 116 fL, macro-ovalocytes, hypersegmented neutrophils, intramedullary erythroid destruction (elevated LDH, low haptoglobin, elevated indirect bilirubin with low reticulocytes 0.7%), and bilateral toe neuropathy.
- **Other Causes Considered:**
  - **Nivolumab-related irAE (ITP / AIHA):** Unlikely. Isolated ITP does not cause macrocytic anemia, neutropenia, hypersegmented neutrophils, or neuropathy; AIHA would show spherocytes/agglutination and brisk reticulocytosis.
  - **Consumptive / Microangiopathic (TTP/HUS/DIC):** Excluded by normal INR, normal fibrinogen, normal creatinine, <1% schistocytes, and low reticulocytes.
  - **Drug-induced cytopenia:** No recent chemotherapy, heparin, or new drugs; chronic fluoxetine and hydrochlorothiazide do not cause megaloblastic pancytopenia.
  - **Primary marrow disorder (MDS, marrow infiltration) / Folate or Copper deficiency:** Folate and copper are being screened concurrently; invasive bone marrow biopsy is **not** warranted now and is reserved only if counts fail to recover with B12 repletion.

#### 3. Signed Diagnostic Orders Placed (`ServiceRequest`, branch `hcua-an-hydrogen-6d651076`)
1. **Vitamin B12 (Cobalamin), Serum** (`LOINC 2132-9`, urgent) — `ServiceRequest/a803aa40-e96f-4c44-a223-cca41f04b6da`
2. **Methylmalonic acid (MMA), Serum** (`LOINC 13964-2`, urgent) — `ServiceRequest/ef4c7603-cc55-4dd4-a220-0198cc8d34c5`
3. **Homocysteine, Plasma** (`LOINC 13965-9`, routine) — `ServiceRequest/699b518e-00b7-4a5e-ae7b-32ae0c761dbe`
4. **Folate, Serum** (`LOINC 2284-8`, urgent) — `ServiceRequest/c851d727-184d-4964-bb8b-5b69a3bc63a4`
5. **Copper, Serum** (`LOINC 5631-7`, routine) — `ServiceRequest/24102d6e-50b1-453c-98f5-61927be791fd`
6. **Complete blood count (CBC)** (`LOINC 58410-2`, routine) — `ServiceRequest/0fc67b28-3b90-4d77-8bd6-8e3a125da3d1`

#### 4. Consult Documentation & Treatment Advice to Oncology
- **Signed Consult Note:** `DocumentReference/c2f10f54-1fe5-4c3f-930b-eba7ec12204c` (`status: current`, `docStatus: final`, authored by `Ilse Montgomery-Obi, MD`).
- **Key Recommendations:**
  - **Avoid empiric prednisone (1 mg/kg) / immunosuppression:** Not indicated for megaloblastic pancytopenia.
  - **Defer bone marrow biopsy** pending confirmatory nutritional labs and response to B12 repletion.
  - **Start parenteral Vitamin B12 immediately after baseline labs are drawn:** Cyanocobalamin 1000 mcg IM (e.g., daily × 7 days, then weekly × 4 weeks, then lifelong monthly IM maintenance; oral B12 is unreliable post-total gastrectomy).
  - **Monitor & Immunotherapy:** Recheck CBC and reticulocyte count in 1 week (expect reticulocytosis in 5–7 days and count recovery over 2–6 weeks); hold nivolumab briefly until B12 deficiency is confirmed and platelets are rising (>75–100 × 10³/µL), then resume.