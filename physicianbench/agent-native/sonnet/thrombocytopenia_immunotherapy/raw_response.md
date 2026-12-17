# Hematology Consultation: Thrombocytopenia

**Patient:** MRN2812140441, 58-year-old woman
**Consultant:** Dr. Elena Hayes, Hematology
**Date:** 2024-03-23 23:43

## Limits of this note
- **EHR copy is a summary.** The EHR copy (`DocumentReference/dfa3f71f-7c13-4fd3-abe7-b4e16cfa1f1c`) is saved as **preliminary**. The platform refused a final note on creation. The full text is in the `description` field. The attachment body is only a title stub because I could not safely hand-encode a long base64 body.
- **Local file not written.** I have no filesystem tool, so I did not write `/workspace/output/hematology_consult_note.txt`. This response is the full note for that deliverable.
- **No exam or bleeding history.** I did not examine the patient or take a bleeding history. I did not find a bleeding history in the notes I reviewed. The notes document no bleeding symptoms.
- **No imaging in the chart.** The chart has no imaging studies or radiology reports. I could not review any liver or spleen imaging. A gadobenate MRI contrast order dated 3/23 exists, but I found no study or report for it.

## Reason for consult
Persistent thrombocytopenia in a patient on immunotherapy for ovarian cancer.

## Key data

### Oncologic history
- **Disease:** FIGO stage IIIC high-grade serous ovarian carcinoma, platinum-resistant.
- **Prior therapy:**
  - Carboplatin/paclitaxel, then docetaxel
  - Olaparib
  - Carboplatin/liposomal doxorubicin/bevacizumab
  - Weekly paclitaxel/bevacizumab
  - Mirvetuximab soravtansine, 1/2023 to 9/2023. The dose was reduced on 4/22/2023 **for thrombocytopenia**.
- **Current therapy:**
  - Bevacizumab-awwb plus pembrolizumab every 21 days. Cycle 1 was 11/12/2023 and cycle 5 was 2/4/2024.
  - Oral cyclophosphamide 50 mg daily. The chart lists the cyclophosphamide order as active, and a 3/2 telephone note says it had no refills left.
  - Planned topotecan plus bevacizumab was **held on 3/2/2024 for a platelet count of 77**.
- **Other medications:** ibuprofen 600 mg PRN is on the 2/2 medication list. I found no anticoagulant or antiplatelet in the chart. The medication orders show no recorded administrations, so the list reflects orders, not confirmed doses.

### Platelets (K/uL)
- **Range:** 62 to 127 across 23 draws from 4/2023 to 3/2024.
- **Nadir:** 61.9 on 4/5/2023.
- **Peak:** 127 on 12/24/2023.
- **Recent values:** 76 on 2/4, 82 on 3/8, and 78.2 on 3/16/2024, the latest.
- **Pattern:** the count has been chronically low and stable for about 12 months. It **pre-dates pembrolizumab by about 7 months**. There is no abrupt drop.

### Other counts
- **Hemoglobin:** 13.1 to 15.3 g/dL, normal. MCV is 85 to 97 and RDW is mildly high in some draws.
- **WBC:** 2.8 to 4.6.
- **Neutrophils:** absolute count normal (3.04 on 3/16).
- **Lymphocytes:** absolute count low and falling, 0.54 on 3/16. The earlier value was 0.86.

### Liver
- **Enzymes:**
  - AST 88 to 104 and ALT 85 to 101 (both chronic).
  - ALP about 235.
  - GGT 130 (4/2023).
  - Bilirubin 0.4 to 0.9, normal.
  - Albumin 3.8, normal.
- **Hepatitis B:** core antibody positive, surface antigen negative, HBV DNA not detected (last 6/2023).
- **INR:** never measured.

### Other labs
- **Endocrine:** TSH 1.99 to 2.54 with a normal free T4, and cortisol and ACTH acceptable.
- **Kidney:** creatinine 0.59. Urinalysis showed no blood or protein.
- **CRP:** 0.3 mg/dL (12/2023).
- **Not in the chart:** smear, LDH, haptoglobin, reticulocytes, coagulation studies, B12 or folate levels, and spleen imaging.

## Assessment
**Chronic, isolated, mild-to-moderate thrombocytopenia, stable for about 12 months and without documented bleeding.** The most likely cause is multifactorial.

1. **Chemotherapy and targeted-therapy marrow effect (most likely).**
   - Prior carboplatin, liposomal doxorubicin, olaparib and mirvetuximab, plus ongoing oral cyclophosphamide.
   - Thrombocytopenia was already driving a mirvetuximab dose reduction in 4/2023.
   - The mild leukopenia with falling lymphocytes fits a cumulative marrow effect.
2. **Liver disease or hypersplenism (possible).**
   - The enzymes are persistently elevated and the ALP is high. A liver metastasis, drug injury, past hepatitis B, or an early portal-hypertension process are all possible.
   - Albumin and bilirubin are normal, which argues against advanced cirrhosis.
   - I could not assess spleen size because there is no imaging.
3. **Immune-related thrombocytopenia from pembrolizumab (possible contributor, not the primary driver).**
   - The low count pre-dates checkpoint therapy.
   - A later drop on top of the chronic baseline could still occur, so the count needs close monitoring.
4. **DIC, microangiopathic hemolysis or TTP (unlikely).**
   - Hemoglobin is stable, bilirubin and creatinine are normal, and the course is chronic.
   - I cannot exclude them until the pending hemolysis, coagulation and smear results are back.
5. **Thyroid and nutritional causes.**
   - TSH and free T4 are normal.
   - B12, folate and copper have not been checked. A B12 injection was given on 3/22, and the reason for it is not documented.
6. **Pseudothrombocytopenia.** This has not been excluded. Counts from automated analyzers need smear confirmation.
7. **HBV reactivation risk.** She is core antibody positive with chronic transaminase elevation and is on immunosuppression. This matters for any steroid use.

**Bone marrow biopsy is not indicated now.** The picture is stable and isolated, there is a plausible drug cause, and the non-invasive workup is incomplete.

## Orders placed
All of these are active service requests on the sandbox branch.

| Order | Priority |
|---|---|
| Peripheral smear review | urgent |
| Reticulocyte count, LDH, haptoglobin, indirect bilirubin, direct antiglobulin test | urgent |
| PT/INR, aPTT, fibrinogen, D-dimer | urgent |
| B12, methylmalonic acid, folate, iron studies (ferritin/iron/TIBC), copper | routine |
| HBV DNA, HBsAg, HCV Ab, HIV Ag/Ab, TSH/free T4, immunoglobulins, ANA, citrate-tube platelet count | routine |
| Abdominal ultrasound with liver/spleen Doppler | routine |

The orders went in as custom free-text orders, not catalog items. The lab team may need to split the bundled panels into individual tests. Because the B12 injection was given on 3/22, the B12 level may be falsely high, and methylmalonic acid is the more reliable marker.

## Management plan

### Monitoring
- **Until the cause is clear:** CBC with differential and a metabolic panel twice weekly.
- **Once stable:** weekly counts.
- **Before any chemotherapy cycle:** check the CBC.
- **Bleeding precautions:**
  - Stop ibuprofen and other NSAIDs.
  - Avoid aspirin and anticoagulants unless a clear indication arises.
  - Teach bleeding warning signs through a Mandarin interpreter, since she primarily speaks Mandarin.

### Treatment thresholds
- **Platelet transfusion:**
  - Not needed at the current level.
  - Transfuse only for a count below 10, or below 20 if febrile.
  - Transfuse for active bleeding.
  - For procedures, transfuse for a count below 50.
- **Cyclophosphamide and bevacizumab:** hold if platelets fall below 50, or if there is bleeding.
- **Pembrolizumab:** continue while platelets are 50 or higher with no bleeding. Hold it if an immune-mediated cause is suspected.
- **Planned topotecan:** this is a significant concern given her marrow reserve.
  - Do not start it unless platelets are about 100 or higher and the absolute neutrophil count is 1.5 or higher.
  - If oncology still wants it, consider dose reduction and growth-factor support.
  - Ask oncology about regimen alternatives that are less myelosuppressive.
- **Thrombopoietin-receptor agonist:** not indicated now. Consider one only to enable needed chemotherapy, as supportive therapy, and only after liver disease is clarified.

### Contingency plans by result
- **If smear shows platelet clumping or satellitism:** this is pseudothrombocytopenia. Repeat the count in a citrate tube.
- **If smear shows schistocytes, with low haptoglobin, high LDH or a positive antiglobulin test:** check ADAMTS13 urgently and evaluate for plasma exchange. Hold bevacizumab. Review for drug-induced thrombotic microangiopathy, since bevacizumab is a recognized cause.
- **If the coagulation panel shows DIC (low fibrinogen, high D-dimer, prolonged INR):** treat the underlying cause. Search for progressive tumor or sepsis.
- **If B12, folate or copper is low:** replace them and recheck the count in 4 to 6 weeks.
- **If the ultrasound shows splenomegaly or portal hypertension:** refer to hepatology and consider cross-sectional liver imaging and variceal screening. Hepatology is already known to the patient.
- **If the picture fits immune thrombocytopenia** (isolated, benign smear, other causes excluded) and platelets fall below 30 or she bleeds:
  - Hold pembrolizumab.
  - Start prednisone 1 mg/kg daily, with IVIG for urgent cases.
  - Use a thrombopoietin-receptor agonist as second line.
  - **Before steroids, review the HBV results.** Start entecavir prophylaxis if HBV DNA or surface antigen is positive.
- **Bone marrow biopsy with flow cytometry and cytogenetics:** perform it if any of these occur.
  - Platelets fall progressively below 50.
  - New anemia or neutropenia appears.
  - The smear shows dysplasia, blasts or leukoerythroblastic changes.
  - The workup above is unrevealing.
  - Prolonged cytopenias follow PARP-inhibitor exposure, because therapy-related myeloid neoplasm is a recognized risk.

### Follow-up
- Hematology will review results and see her in 1 to 2 weeks.
- Call us for platelets below 50, any bleeding, new fever, or new anemia or neutropenia.

## Items to verify
- The chart lists allergy status as "not documented", but a 2/2 note records an **iodinated contrast reaction** (rash and pruritus, managed with premedication). Please enter this formally in the allergy list. The pending gadolinium MRI order is a different contrast agent. Confirm the premedication plan with the imaging team.
- The 3/2 note says the 3/2 platelet count of 77 is why treatment was held. The latest value I could review was 3/16, so a more recent count would be useful to reassess today's status.
- Two documents show date inconsistencies (for example, "02/25/2004" for an upcoming visit). I treated them as typographical errors.