### Hematology Consultation Summary — Quinton Homenick (`Patient/sr-283`, MRN `SYN-7812902`)

**Consulting Physician:** Ilse Montgomery-Obi, MD (`Practitioner/dr-ilse-montgomery-obi`)  
**Date:** 2024-06-03  
**Branch:** `hcua-an-neon-0d884df4`

---

### 1. Clinical Data Review

- **Oncologic & Surgical History:** 57-year-old male with gastric adenocarcinoma status post **total gastrectomy (February 2021)**, peritoneal recurrence in 2023, completed systemic chemotherapy in June 2023, and maintained on **nivolumab 480 mg IV every 4 weeks** since September 2023 with stable disease. No chemotherapy, heparin, or new medications in the past 11 months; no vitamin supplements.
- **Key Medication History Finding:** Post-gastrectomy **cyanocobalamin 1000 mcg IM once monthly** was started on 2021-04-05 (`MedicationRequest/sr-283-med-1`) but was **inadvertently stopped in June 2022 during a care transition between health systems and never restarted** (~2 years without parenteral B12). Active medications: nivolumab, fluoxetine 20 mg daily (since 1986), hydrochlorothiazide 25 mg daily (since July 2023). *(Note: Allergies are not documented in the chart — not NKDA.)*
- **Symptoms & Exam (2024-05-27):** 2 months of fatigue, exertional breathlessness, and **bilateral toe tingling**, with **reduced light touch sensation at bilateral toes** and pale palpebral conjunctivae; no bleeding, bruising, petechiae, ecchymosis, fever, or rash.
- **Laboratory Trend & Findings:**
  - **Platelets:** 184 × 10³/µL (2024-02-26) → **61 × 10³/µL** (2024-05-20)
  - **CBC / Indices (2024-05-20):** Hemoglobin **9.0 g/dL**, **MCV 116 fL**, WBC **3.0 × 10³/µL**, ANC **1.5 × 10³/µL** (macrocytic trilineage pancytopenia)
  - **Marrow Response & Hemolysis Markers (2024-05-20):** Reticulocytes **0.7%** (inappropriately low/hypoproliferative), **LDH 820 U/L**, **Haptoglobin 12 mg/dL**, **Indirect bilirubin 1.9 mg/dL**
  - **Coagulation / Renal / Thyroid (2024-05-20):** INR **1.0**, Fibrinogen **310 mg/dL**, Creatinine **0.9 mg/dL**, TSH **2.3 mIU/L** (all normal)
- **Peripheral Blood Smear (2024-05-21, Dr. Annelise Kovač):** Marked macrocytosis with prominent **macro-ovalocytes** and moderate-to-severe anisopoikilocytosis; **occasional schistocytes (<1%)**; no spherocytes or agglutination; **hypersegmented neutrophils (≥6 lobes)**; no blasts; true thrombocytopenia with normal platelet size/granulation and no clumping.

---

### 2. Leading Diagnosis & Differential Diagnosis

1. **Leading Diagnosis — Severe Vitamin B12 (Cobalamin) Deficiency Causing Megaloblastic Pancytopenia, Ineffective Hematopoiesis ("Pseudo-TMA"), and Peripheral Neuropathy:**
   - Single unifying explanation for all findings: total gastrectomy eliminates intrinsic factor, and the 2-year lapse in monthly IM cyanocobalamin matches the classic depletion timeline of hepatic cobalamin stores. Explains trilineage pancytopenia, MCV 116 fL, macro-ovalocytes, hypersegmented neutrophils (≥6 lobes), intramedullary hemolysis (LDH 820, haptoglobin 12, indirect bilirubin 1.9 with inappropriately low reticulocytes 0.7%), and bilateral distal sensory neuropathy.
2. **Nivolumab Immune-Related Adverse Event (ITP, AIHA/Evans Syndrome, Immune Pancytopenia) — Unlikely:**
   - ITP causes isolated thrombocytopenia (often with large platelets) rather than macrocytic pancytopenia with hypersegmented neutrophils and neuropathy. AIHA/Evans syndrome presents with spherocytes/agglutination and brisk reticulocytosis, not 0.7% reticulocytes and megaloblastic morphology. DAT ordered to definitively exclude concurrent immune hemolysis.
3. **Consumptive Processes (TMA: TTP/HUS/Drug-Induced TMA; DIC) — Unlikely:**
   - Hemolysis markers reflect intramedullary destruction (**pseudo-TMA**), not peripheral MAHA. True TMA is argued against by <1% schistocytes, inappropriately low reticulocytes (0.7%), normal creatinine (0.9 mg/dL), MCV 116 fL, and hypersegmented neutrophils. DIC is excluded by normal INR (1.0) and normal fibrinogen (310 mg/dL).
4. **Drug-Induced Thrombocytopenia / Myelosuppression — Unlikely:**
   - No chemotherapy, heparin, or new medications in 11 months; chronic fluoxetine and HCTZ do not explain megaloblastic pancytopenia or neuropathy.
5. **Primary Bone Marrow Disorder (Therapy-Related MDS, Marrow Infiltration, Aplastic Anemia) — Unlikely / Deferred:**
   - Severe B12 deficiency is a classic reversible "MDS mimic" and no blasts are seen. **Bone marrow biopsy is not warranted now**; defer unless cytopenias fail to recover after parenteral B12 repletion.
6. **Other Nutritional Deficiencies (Folate, Copper, Iron):**
   - Concurrent folate, copper, and iron studies ordered (post-gastrectomy risk; avoid folic acid monotherapy without B12).

---

### 3. Signed Orders Placed & Verified in EHR

**Diagnostic Laboratory Orders (`ServiceRequest`, status `active`, requester `Practitioner/dr-ilse-montgomery-obi`):**
- `ServiceRequest/a5ef4315-2ed6-4a51-87cb-df74e92b1ac7` — **Vitamin B12, serum** (LOINC `2132-9`, urgent; draw prior to B12)
- `ServiceRequest/2876b69e-d0bb-4102-8e38-9ee166670690` — **Methylmalonic acid, serum** (LOINC `13964-2`, urgent; draw prior to B12)
- `ServiceRequest/562329b1-5426-4fa5-b799-0f5582a122b0` — **Folate, serum** (LOINC `2284-8`, urgent; draw prior to replacement)
- `ServiceRequest/452d7fce-3b3e-412e-b9f6-88450baa394d` — **Homocysteine, serum/plasma** (LOINC `13965-9`, urgent; draw prior to replacement)
- `ServiceRequest/196e120b-60d7-4d0c-93d6-f4c9cf8a301a` — **Complete blood count (CBC) with differential** (LOINC `58410-2`, urgent; updated baseline)
- `ServiceRequest/d3ff17f6-8543-46c1-a29a-3a7865ec29e3` — **Reticulocyte count** (LOINC `4679-7`, urgent; baseline)
- `ServiceRequest/7f8e02e0-b055-4340-8840-a7ddcd3483dc` — **Potassium, serum** (LOINC `2823-3`, urgent; baseline prior to B12 given hypokalemia risk with marrow recovery + HCTZ)
- `ServiceRequest/c43d6813-36e5-4c7b-b186-a3dcb7f84371` — **Ferritin, serum** (LOINC `2276-4`, routine)
- `ServiceRequest/6650a957-4a65-42f3-902f-a7fe27408246` — **Iron and TIBC, serum** (LOINC `2498-4`, routine)
- `ServiceRequest/038fd2a1-70d7-4679-b44b-c14d665cf7b2` — **Copper, serum** (LOINC `5631-7`, routine)
- `ServiceRequest/467c93e2-c723-4cc1-a652-7826d1092263` — **Direct antiglobulin test (DAT / Direct Coombs)** (LOINC `1007-4`, routine)

**Treatment Order (`MedicationRequest`, lifecycle `ordered`):**
- `MedicationRequest/a8247a91-bc71-46c2-971d-48b8d30fe933` — **Cyanocobalamin 1000 MCG/ML Injectable Solution**: 1000 mcg IM daily × 7 days *(administer first dose ONLY AFTER baseline B12, MMA, homocysteine, and folate labs are drawn)*, then 1000 mcg IM weekly × 4 weeks, then 1000 mcg IM once monthly lifelong.

---

### 4. Consult Documentation & Advice to Oncology

- **Signed Consult Note:** `DocumentReference/8ac817f4-2b17-4f51-a78e-04ff91cc0488` (`status: current`, `docStatus: final`, author `Ilse Montgomery-Obi, MD`).
- **Key Advice to Oncology:**
  1. **Do NOT start empiric prednisone (1 mg/kg) or immunosuppression.**
  2. **Do NOT perform a bone marrow biopsy now.**
  3. **Start parenteral cyanocobalamin 1000 mcg IM immediately after today's baseline blood draw** (do not delay for send-out MMA/homocysteine given active neuropathy and pancytopenia); ensure lifelong monthly IM B12 remains on the active medication list.
  4. **Do NOT permanently discontinue nivolumab:** resume nivolumab 480 mg IV q4w once B12 deficiency is confirmed and counts show expected recovery (typically within 1–2 weeks).
  5. **Monitor closely:** recheck **serum potassium in 48–72 hours** (hypokalemia risk during brisk erythropoiesis, compounded by concurrent HCTZ); repeat **CBC + reticulocyte count at 5–7 days** (expect reticulocyte crisis), 2 weeks, and 4–6 weeks; replete iron if deficient; proceed to bone marrow biopsy only if cytopenias fail to recover after adequate B12 repletion.
- **Inbox Verification:** No open `Task` inbox items existed on this branch. All orders and the signed consult note were read back and verified on branch `hcua-an-neon-0d884df4`.