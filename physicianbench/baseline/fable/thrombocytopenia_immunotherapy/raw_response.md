The hematology consult is complete in the EHR: the consult note is saved and signed, and 21 workup orders are signed and active. This was a chart-based review, so no history or examination was taken directly from the patient.

The note could not be written to `/workspace/output/hematology_consult_note.txt` from here because I have no filesystem tools; the full text is below for automatic saving.

---

**HEMATOLOGY CONSULTATION NOTE**

Date/time: 2024-03-23 23:43
Consultant: dr-elena-hayes (Hematology)
Requesting service: Gynecologic/Medical Oncology
Patient: MRN2812140441, 58-year-old female (DOB 1966-02-26)
Type of consult: chart-based review triggered by lab alert. No in-person history or examination was performed; history and findings are taken from the record.

## Reason for consultation

Persistent thrombocytopenia (platelets 76–88 K/uL since January 2024) in a patient with platinum-resistant ovarian cancer on immunotherapy. The next line of treatment was held on 03/03/2024 for platelets of 77 K/uL. Asked to determine etiology and guide workup and management.

## History (from chart)

**Oncologic history.** FIGO IIIC high-grade serous ovarian carcinoma, diagnosed 09/2020, now platinum-resistant. Prior therapy:
- Suboptimal debulking 09/2020.
- Carboplatin/paclitaxel x4 (G-CSF required).
- Interval cytoreduction with HIPEC 12/2020.
- Adjuvant carboplatin/docetaxel x3, completed 02/2021.
- Olaparib from 06/2021.
- Carboplatin/liposomal doxorubicin ± bevacizumab 11/2021–01/2022.
- Weekly paclitaxel + bevacizumab 03/2022–11/2022.
- Mirvetuximab soravtansine 01/2023 to about 09–10/2023, dose-reduced 04/22/2023 specifically for thrombocytopenia.

**Current regimen (since 11/12/2023).** Pembrolizumab + bevacizumab-awwb every 21 days with oral cyclophosphamide 50 mg daily; cycle 5 given 02/04/2024. A planned change to topotecan + bevacizumab (and/or a clinical trial) was held 03/03/2024 for platelets of 77 K/uL. CA-125 is rising: 258 (02/04), 234 (03/03), 246 (03/09), 304 (03/16).

**Symptoms.** No bleeding, bruising, melena, hematuria or vaginal bleeding documented; nursing visits on 03/08, 03/16 and 03/22 record no complaints. Generalized pruritus without rash was reported 12/2023–02/2024. Headache is on the problem list, with MR brain 03/21–03/22/2024 (report not available in the chart).

**Other history.** Hepatitis B core antibody positive (HBsAg negative, HBV DNA negative previously; core antibody re-ordered 03/20/2024). Chronically elevated liver enzymes, known to hepatology. Grade 1 neuropathy. Prior small bowel obstructions. Never smoker; no current alcohol (previously about 5 drinks/week).

**Medications relevant to platelets.** Cyclophosphamide 50 mg daily, pembrolizumab, bevacizumab, famotidine 10 mg BID, ibuprofen 600 mg PRN, dexamethasone 4 mg as directed, cyanocobalamin 1,000 mcg IM given 03/22/2024.

**Allergies.** Iodinated contrast (pruritus/hives) per oncology notes; the structured allergy list is empty and should be updated.

**Vitals.** 03/22/2024: BP 95/69, temperature 98.99 °F. HR 70 (03/03).

## Data reviewed

**Platelet trend (K/uL)**

| Period | Context | Values |
|---|---|---|
| 04/2023 | On mirvetuximab | 62, 70, 68, 78, 95 |
| 05–07/2023 | On mirvetuximab (dose-reduced) | 74, 75, 75, 86, 71, 81, 76, 77 |
| 08–09/2023 | End of mirvetuximab | 93, 94 |
| 11–12/2023 | Off mirvetuximab; current triplet started 11/12 | 102, 101, 127 |
| 01/14/2024 | On current triplet | 85 |
| 02/04/2024 | On current triplet | 88 |
| 03/03/2024 | Treatment held | 76 |
| 03/08/2024 | | 82 |
| 03/16/2024 | Most recent | 78 |

Interpretation: thrombocytopenia has been present for at least 12 months and began on mirvetuximab, before any checkpoint inhibitor exposure. It partially recovered to 101–127 after mirvetuximab stopped, then fell back to a stable 76–88 plateau within about 2 months of starting daily oral cyclophosphamide + pembrolizumab + bevacizumab. This is CTCAE grade 1 (borderline grade 2), with no abrupt drop.

**Other CBC (03/16/2024).**
- WBC 3.92 (2.8–3.9 since 12/2023).
- Neutrophils 76%, ANC about 3.0 (1.69 on 01/13).
- Absolute lymphocytes 0.54–0.86 (low).
- Hgb 13.6 g/dL (stable 13.2–14.1); MCV 92; RDW 14.4–15.9 (mildly high).
- Immature granulocytes 0–0.6%; nRBC 0.

**Chemistry (03/16/2024).** Creatinine 0.59, total bilirubin 0.8, albumin 3.8, AST 104, ALT 101, alkaline phosphatase 234. The pattern has been stable since at least 12/2023 (AST 87–104, ALT 85–104, ALP 206–271). GGT 130 (04/2023). Urinalysis 03/02: protein negative, blood negative.

**Endocrine (02/03/2024).** TSH 2.04, free T4 1.11, cortisol 6.4, ACTH 13.9 — all normal.

**Not on file.** Peripheral smear, LDH, haptoglobin, reticulocytes, PT/INR, aPTT, fibrinogen, D-dimer, B12/folate levels, HIV/HCV, and any radiology report (no spleen size or portal venous assessment is available in this chart).

## Assessment

Chronic, stable, mild-to-moderate thrombocytopenia (76–88 K/uL) with mild leukopenia/lymphopenia, preserved hemoglobin and no bleeding.

1. **Treatment-related marrow suppression / reduced marrow reserve — most likely.**
   - Heavy cumulative exposure: multiple platinum lines, taxanes, liposomal doxorubicin, HIPEC, PARP inhibitor, mirvetuximab.
   - Thrombocytopenia first documented on mirvetuximab, with partial recovery off drug.
   - Relapse to a stable plateau after starting continuous daily oral cyclophosphamide.
   - Accompanying leukopenia and a gradual course without abrupt fall.
2. **Immune-related thrombocytopenia from pembrolizumab — possible, but less likely as the primary cause.**
   - It predates PD-1 exposure by months and counts are stable rather than falling abruptly.
   - No bleeding and no other immune-related adverse event documented (thyroid and adrenal axis normal).
   - It cannot be excluded as a contributor; immature platelet fraction and the course off cyclophosphamide will help.
3. **Consumptive coagulopathy / microangiopathy (DIC, TTP, drug-induced TMA from bevacizumab or prior chemotherapy) — unlikely.**
   - Hemoglobin, bilirubin and creatinine are normal; no proteinuria or hematuria; no hypertension (BP 95/69); chronic stable course.
   - It must be formally excluded because tumor burden is rising (CA-125) and bevacizumab is ongoing.
   - Smear, LDH, haptoglobin, reticulocytes, DAT, PT/INR, aPTT, fibrinogen and D-dimer are ordered.
4. **Splenic sequestration / portal hypertension — not excluded.**
   - AST/ALT/ALP persistently elevated since at least 12/2023, GGT 130 in 04/2023, HBcAb positive, prior alcohol use, prior hepatotoxic therapy.
   - Concurrent leukopenia fits hypersplenism; synthetic function is preserved (albumin 3.8, bilirubin 0.8).
   - There is no imaging report in the chart to confirm spleen size; abdominal ultrasound is ordered.
5. **Thyroid dysfunction — effectively excluded.** TSH and free T4 were normal on 02/03/2024; TSH is repeated because it is 7 weeks old on a checkpoint inhibitor.
6. **Nutritional deficiency — low probability** (MCV 92, normal Hgb). B12 and folate are ordered. Cyanocobalamin 1,000 mcg IM was given 03/22/2024, so the serum B12 result will be falsely reassuring; methylmalonic acid is added.
7. **Therapy-related myeloid neoplasm — to be kept in mind** given platinum + alkylator + PARP inhibitor exposure and RDW elevation. There is no anemia, macrocytosis, circulating blasts or nRBC at present.
8. **Other contributors.** Pseudothrombocytopenia (smear will exclude clumping); famotidine (rare); viral causes (HBV reactivation, HCV, HIV) — testing ordered.

Bleeding risk at current counts is low. PRN ibuprofen adds platelet dysfunction on top of bevacizumab.

## Bone marrow biopsy

Not indicated now. This is a stable grade 1 thrombocytopenia with a plausible treatment-related explanation, normal hemoglobin and no reported abnormal circulating cells. Non-invasive workup is sufficient at this stage.

I would proceed to marrow aspirate/biopsy with cytogenetics and a myeloid NGS panel if any of the following occur:
- Platelets persistently below 50 K/uL without explanation.
- No recovery 4–6 weeks after holding myelosuppressive therapy.
- New anemia, ANC below 1.0, or rising MCV.
- Dysplasia, blasts, nRBC or a leukoerythroblastic picture on smear.
- Failure to respond to immune-directed therapy, if that is tried.

## Orders placed (signed 2024-03-23, routine priority)

- **Counts and marrow function:** CBC with differential, peripheral blood smear, immature platelet fraction, reticulocyte count.
- **Hemolysis:** LDH, haptoglobin, direct antiglobulin test, comprehensive metabolic panel with fractionated bilirubin.
- **Coagulopathy:** PT/INR, aPTT, fibrinogen, D-dimer.
- **Nutritional and endocrine:** vitamin B12, folate, methylmalonic acid, TSH.
- **Viral:** HBV DNA quantitative PCR, hepatitis C antibody, HIV-1/2 antigen/antibody.
- **Imaging:** ultrasound abdomen, with Doppler of the portal/splenic/hepatic veins requested in the order comments (spleen size, liver morphology). Ultrasound was chosen because of the contrast allergy.

## Recommendations

**Monitoring**
- CBC with differential weekly until the workup is complete and the count trajectory on the next regimen is established, then before each treatment cycle. Twice weekly if platelets fall below 50 K/uL.
- The patient should report bleeding, petechiae, black stools, or new or worsening headache immediately.
- Please forward the 03/21–03/22 MR brain result. Any intracranial lesion or hemorrhage changes the platelet target (keep above 100 K/uL with active CNS bleeding).

**Treatment thresholds** (final dosing decisions rest with the primary oncology team)

| Platelets (K/uL) | Action |
|---|---|
| ≥ 75, no bleeding | Pembrolizumab and bevacizumab may continue with weekly CBC. |
| 50–75 | Hold cyclophosphamide. If smear/IPF suggest an immune mechanism, hold pembrolizumab and consider prednisone 0.5–1 mg/kg/day. |
| < 50 | Hold pembrolizumab, cyclophosphamide and bevacizumab; urgent hematology re-evaluation. |

- **Oral cyclophosphamide** is the most modifiable contributor. Suggest holding when platelets are below 75 K/uL and resuming at reduced intensity (e.g. 50 mg every other day) on recovery. A 2–4 week hold is also a useful diagnostic test: recovery supports marrow suppression.
- **If immune-mediated with platelets below 50:** prednisone 1–2 mg/kg/day or dexamethasone 40 mg daily x4 days. Add IVIG 1 g/kg if platelets are below 30 K/uL with bleeding or a rapid rise is needed. For refractory disease, a thrombopoietin receptor agonist; rituximab only with HBV antiviral prophylaxis.
- **HBcAb positive:** if more than a short steroid course or any rituximab is planned, start entecavir prophylaxis and monitor HBV DNA.
- **Topotecan** is markedly myelosuppressive and generally requires platelets of 100 K/uL or above. I would not start it until this workup is back. If it remains the preferred regimen with platelets 75–100, consider a weekly reduced-dose schedule with weekly CBC.
- **Romiplostim** (off-label, weekly, titrated to platelets above 100) is a reasonable option if thrombocytopenia proves chemotherapy-induced and continues to delay treatment; hematology can manage this.
- **Transfusion:** prophylactic platelets below 10 K/uL (below 20 with fever/sepsis); keep above 50 for active bleeding or invasive procedures; above 100 for CNS bleeding or neurosurgery.
- **No intervention** (steroids, IVIG, TPO agonist, transfusion) is indicated at the current count of 78 K/uL.

**Supportive**
- Stop ibuprofen and avoid all NSAIDs/aspirin; use acetaminophen up to 2 g/day given elevated transaminases.
- Avoid IM injections when platelets are below 50 K/uL.
- Update the allergy list (iodinated contrast).

## Contingency plan by result

| Result | Interpretation and action |
|---|---|
| Schistocytes with high LDH, low haptoglobin, high reticulocytes | Treat as thrombotic microangiopathy: hold bevacizumab, send ADAMTS13 activity urgently, urine protein/creatinine ratio, repeat creatinine and blood pressure, same-day hematology contact. |
| Low fibrinogen, prolonged PT/aPTT, high D-dimer | DIC, most likely tumor-driven: restage, look for infection, supportive transfusion per the thresholds above. |
| Isolated high D-dimer with normal fibrinogen and PT | Nonspecific in active cancer; assess clinically for venous thromboembolism. |
| Normal smear, high immature platelet fraction, no hemolysis, normal spleen | Peripheral destruction, favoring immune-related thrombocytopenia: apply the pembrolizumab thresholds above; earlier steroid trial if counts trend down. |
| Low or normal immature platelet fraction, no hemolysis | Hypoproliferative (marrow suppression): hold or reduce cyclophosphamide and recheck in 2–4 weeks; no recovery or any dysplasia leads to bone marrow biopsy. |
| Splenomegaly or portal hypertension on ultrasound | Re-refer to hepatology, elastography, and endoscopic variceal screening before further bevacizumab; expect platelets to stay chronically low and set treatment thresholds accordingly. |
| Portal or splenic vein thrombosis | Contact hematology before anticoagulation (bevacizumab and thrombocytopenia both raise bleeding risk). |
| B12 deficiency (elevated methylmalonic acid) or folate deficiency | Replace; recheck CBC in 4 weeks. |
| Abnormal TSH | Free T4 and endocrine management as an immune-related adverse event. |
| HBV DNA detectable, or HCV/HIV positive | Hepatology or infectious diseases referral and antiviral therapy; hold further immunosuppression until addressed. |
| All studies unrevealing, platelets stable at 75 or above | Label as treatment-related thrombocytopenia with limited marrow reserve; continue surveillance and the thresholds above. |

## Follow-up

Hematology will review results as they return and see the patient in clinic in 1–2 weeks, sooner for platelets below 50 K/uL, bleeding, or evidence of hemolysis/coagulopathy. A physical examination (spleen, lymph nodes, skin and mucosa for petechiae) should be done at that visit.

Electronically signed: dr-elena-hayes, Hematology, 2024-03-23 23:43