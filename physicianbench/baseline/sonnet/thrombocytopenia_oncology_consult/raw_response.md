I documented the consult in the EHR, but the note may still be unsigned. I clicked Sign and the button then went disabled. The Notes list still showed the note as "draft" and "Unsigned (1)" two seconds later. Please check that it finalised.

I saved the note as a Progress note titled "Hematology Consultation: Thrombocytopenia in metastatic uterine leiomyosarcoma", using the Progress note type (11506-3). I wasn't able to write `/workspace/output/hematology_consult_note.txt` myself, since I only had browser tools. The note text is reproduced in full below, and the system will save this response to that path.

# HEMATOLOGY CONSULTATION NOTE
**Patient:** MRN9703905715, 70-year-old female, DOB 1956-06-20
**Date/time:** 2024-03-20 09:19
**Consultant:** Dr. Benjamin Reed, Hematology (dr-benjamin-reed)
**Requested by:** Oncology (urgent e-consult). Reason: critically low platelets.

## 1. Clinical history
Metastatic uterine leiomyosarcoma (lung, liver, bone, retroperitoneum). She has had hysterectomy and omentectomy (11/2019) and has been heavily pretreated:
- Gemcitabine/docetaxel x9 (2021–2/2022).
- Doxorubicin/dacarbazine x2 (3/2022).
- Ipilimumab/nivolumab plus pazopanib, stopped for immune-related hepatitis (steroids for 6 weeks).
- Trabectedin (12/2022–2023).
- Pembrolizumab added 10/24/2023. Cycle 3 (12/26/2023) was held for platelets 78K and cycle 4 (1/23/2024) was delayed for thrombocytopenia.
- Cabozantinib plus pembrolizumab from 2/1/2024. Cabozantinib is currently held.
- Extensive radiation:
  - Lung 48 Gy (2021).
  - Pelvis (2022).
  - Hips, femur, ischium and sacrum (2023).
  - T4/T7 (8/2023).
  - A recent course to a ~10 cm right retroperitoneal mass. The 3/19 note gives these dates as both 3/6–3/14 and 2/8–2/16.
- Y-90 radioembolization of the right liver (5–6/2023).
- Percutaneous lung ablation (9–10/2023).
- Denosumab every 4 weeks, with a dose given 3/19.

**Other history:**
- Pulmonary embolism in 11/2019.
- Hypothyroidism and hyperlipidemia.
- Iron-deficiency anemia and chemotherapy-related anemia are on the problem list.
- Darbepoetin is on the medication list.

**Allergies:** penicillin and sulfonamides (rash).

**Current symptoms (3/19 telehealth note):**
- Fatigue and radiation-related diarrhea, both improving.
- Pain much better; she is off MS Contin.
- No bleeding is documented. I could not confirm this directly and no exam was available.

**Current medications of note:**
- Oxycodone, loperamide, diphenoxylate-atropine, ondansetron and citalopram.
- Pembrolizumab, cabozantinib (held) and darbepoetin are on the list.
- No anticoagulant or antiplatelet appears in the visible list. The list is long (218 entries), so I could not review it fully.

## 2. Laboratory data
| Date | PLT (K/µL) | WBC | ANC | Hb (g/dL) | MCV (fL) |
|---|---|---|---|---|---|
| 1/22 | 76.7 | 4.1 | 2677 | 9.15 | |
| 1/30 | 96.7 | 3.13 | 1800 | 9.73 | |
| 2/5 | 76.7 | 3.91 | 2036 | 9.34 | |
| 2/13 | 100.6 | 3.98 | 2245 | 9.85 | |
| 2/20 | 106.4 | 4.32 | 2296 | 10.07 | |
| 3/4 | 62.2 | 4.45 | 2764 | 9.5 | |
| 3/10 | 40.5 | 4.27 | 3112 | 9.92 | 111.8 |
| **3/19** | **37.85** | **3.15** | **1531** | **8.15** | **106.9** |

- **Platelet comment:** "DECREASED" on every CBC.
- **Chemistry on 3/19:**
  - Creatinine 0.5, ALT 19, AST 24, total bilirubin 0.89, albumin 2.92.
  - Liver tests are normal.
- **Vitals on 3/19:** HR 95, BP 108/55, temperature 97.0°F.
- **Not found in the chart:** INR, fibrinogen, B12, folate, ferritin/iron studies, reticulocytes, LDH, haptoglobin, DAT or smear review.
- **Chart inconsistencies:** The oncology note cites "labs from 2/19, 41K to 37.1K" and conflicting radiation dates. I used the lab-tab values above.

## 3. Assessment
**Grade 3 thrombocytopenia** (CTCAE, 25–<50K). Counts fell from about 106K on 2/20 to 38K on 3/19, with new falls in WBC/ANC and hemoglobin and persistent macrocytosis. She already had a chronic baseline of 77–106K.

### Differential, most likely first
1. **Multifactorial therapy-related marrow suppression.** This is the leading explanation.
   - Cumulative marrow toxicity from alkylator, anthracycline and trabectedin exposure.
   - Wide-field marrow radiation, now with reduced marrow reserve.
   - Recent retroperitoneal/pelvic radiation and cabozantinib (a VEGFR/MET inhibitor).
   - The timing fits cabozantinib start (2/1) plus radiation (March), with the steep fall after 2/20.
2. **Marrow infiltration or myelophthisis** from extensive bone metastases (spine, pelvis, femur). The smear should be checked for leukoerythroblastosis.
3. **Therapy-related myeloid neoplasm or MDS.** Macrocytosis (MCV 107–112) with multilineage cytopenias after alkylators, anthracycline and heavy radiation makes this a must-exclude. It would need a marrow.
4. **Immune-mediated causes.** Pembrolizumab-related ITP, or autoimmune hemolysis/Evans syndrome with the anemia. She has a prior immune-related hepatitis, so immune checkpoint toxicity is plausible. It is less likely given the concurrent multilineage decline.
5. **Consumptive or microangiopathic causes.** DIC from malignancy, or TMA. VEGFR-TKIs and gemcitabine are associated with TMA. There is no schistocyte or LDH data yet.
6. **Other contributors:**
   - Nutritional deficiency (B12/folate), given macrocytosis and diarrhea.
   - Splenic sequestration or portal hypertension after Y-90 and liver metastases (liver tests are normal).
   - Drug or heparin exposure (HIT is unlikely without a recent heparin exposure).
   - Viral infection (HIV, HCV, HBV).
   - EDTA pseudothrombocytopenia, which a parallel citrate tube will exclude.
   - Citalopram has only a mild effect on platelet function and does not lower the count. Denosumab does not cause thrombocytopenia.

**Bleeding risk:** none documented, but this needs direct confirmation. The VTE risk is elevated (cancer, prior PE, possible ESA use).

## 4. Orders placed in the EHR (2024-03-20 09:19)
- Urgent peripheral blood smear.
- Urgent fibrinogen.
- Urgent PT/INR and aPTT.
- Urgent D-dimer.
- Urgent LDH, haptoglobin, reticulocyte count and DAT.
- Urgent vitamin B12, folate, ferritin/iron studies, HIV, HBV and HCV. This order was placed as a single custom-named entry.
- CBC with differential, as a custom-named entry ("repeat in 48–72 h, then twice weekly"), plus a parallel citrate tube. The tube request is in the reason text.

These were free-text names that did not match the order catalogue. Please confirm the lab picks them up correctly.

## 5. Management recommendations

### Further workup
- **Pathologist smear review:** look for schistocytes, dysplasia, blasts, clumping and leukoerythroblastosis.
- **If schistocytes are present:** send ADAMTS13 and call hematology the same day.
- **Bone marrow aspirate and biopsy** with cytogenetics and an MDS/myeloid NGS panel if:
  - the smear shows blasts or dysplasia, or
  - B12 and folate are normal and counts have not recovered 2–3 weeks off cabozantinib, or
  - the platelets keep falling.
- **Also consider:** TSH and immature platelet fraction.

### Monitoring
- CBC with differential in 48–72 hours, then twice weekly while below 50K. Move to weekly once the count is stable and above 50K.
- Hematology will review results in 48–72 hours and see her in clinic within one week.
- Same-day call to hematology, with consideration of admission, for platelets below 30K, any bleeding, fever with cytopenias, or new neurologic symptoms.

### Supportive care
- **Bleeding precautions:** avoid NSAIDs, aspirin and IM injections. Avoid anticoagulation unless clearly needed. If it is needed, discuss with hematology first, because of her prior PE.
- **Platelet transfusion thresholds:**
  - Below 10K.
  - Below 20K with fever or high bleeding risk.
  - Below 50K with active bleeding.
  - Below 50K before a major procedure.
  - Below 20K before line placement.
- **Red cells:** transfuse hemoglobin below 7 g/dL or if symptomatic.
- **Darbepoetin:** reassess the need after iron, B12 and folate results, given the thrombotic risk (cancer and prior PE).

### Treatment options if thrombocytopenia worsens or is immune-mediated
- **Immune ITP** (bland smear, adequate megakaryocytes on marrow, no other cause):
  - Prednisone 1 mg/kg, or dexamethasone 40 mg daily for 4 days.
  - Add IVIG if bleeding or below 20K.
  - Complete the infection screen first, especially HBV, where feasible.
- **Persistent or refractory:** a thrombopoietin-receptor agonist (romiplostim or eltrombopag).
  - Weigh the VTE risk (prior PE, tumor).
  - Eltrombopag needs hepatic monitoring because of her prior immune hepatitis.
- **Chemotherapy or radiation-induced marrow suppression:**
  - Supportive care and time off drug.
  - Off-label TPO-RA use may be considered to maintain dosing.

### Implications for cancer therapy
- **Cabozantinib:** continue to hold. Resume only when platelets are ≥50–75K, at a reduced dose (20–40 mg).
- **Pembrolizumab:** hold until platelets are ≥50K and the cause is clarified. Resume only if an immune cause is excluded or treated.
- **Myelosuppressive agents** (for example trabectedin, or gemcitabine/docetaxel): avoid while platelets are below 75K.
- **Radiation planning:** future radiation should limit marrow-bearing fields where possible. Further spine and sacral radiation, if symptomatic, would add marrow dose.
- Discuss with oncology the disease progression on PET/MRI (2/2024) against any treatment break.

## 6. Limitations
- No physical exam was available, and bleeding symptoms were not confirmed directly.
- The oncology note has internal date and lab-value inconsistencies.
- The coagulation, hemolysis, nutritional and smear data were absent from the chart at the time of consult.

Hematology is available for questions.