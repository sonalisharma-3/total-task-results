I wrote and signed the hematology consult note in the EHR, placed 11 lab orders, and the full note is below. The orders and note are on sandbox branch `pb-v3-an-opus-774736aa-at1710926340000`. Nothing was written to the main record. I used the MCP tools only, not the website.

**Bottom line:** The patient's platelet count has fallen to 37.9K (grade 3) and her red and white counts are falling too. The most likely cause is a bone marrow that has been worn down by years of chemotherapy, radiation and bone metastases, made worse by cabozantinib and recent radiation. Two causes still need to be ruled out because they would change treatment: immune thrombocytopenia from pembrolizumab, and a treatment-related myelodysplastic syndrome (MDS). She has had no bleeding.

**EHR writes**
- **Consult note:** DocumentReference/ff56df58-d101-4eee-ac90-5077ffca0132, signed final.
- **Orders, urgent:** CBC with differential, peripheral smear, immature platelet fraction, reticulocyte count, LDH, haptoglobin, PT/INR, aPTT, fibrinogen, D-dimer.
- **Orders, routine:** vitamin B12/folate, serum copper.
- PT/INR, aPTT, fibrinogen, B12/folate, immature platelet fraction and copper were not in the hospital's order catalogue. They went in as free-text orders, so the lab may need to map them.

---

# HEMATOLOGY CONSULTATION NOTE
**Date:** 2024-03-20 09:19 | **Consultant:** Benjamin Reed, MD (Hematology) | **Requested by:** Medical Oncology (urgent e-consult, 03/19/2024)
**Patient:** 67-year-old woman, MRN9703905715 | **Reason:** Worsening thrombocytopenia, platelets 37.85 K/uL on 03/19/2024 (critical lab alert)

## History
**Cancer:** Metastatic uterine leiomyosarcoma, diagnosed 11/2019 (hysterectomy and omentectomy). Spread to lung, liver, peritoneum/retroperitoneum and extensively to bone. PET and MRI in 02/2024 show progression.

**Systemic treatment:**
- Gemcitabine/docetaxel, 9 cycles (2021–02/2022).
- Doxorubicin/dacarbazine, 2 cycles (2022).
- Ipilimumab/nivolumab with cabozantinib (trial), then with pazopanib (2022). Stopped because of immune-mediated hepatitis, treated with 6 weeks of steroids.
- Trabectedin from 12/2022 to about C19 (around 01/02/2024), with pegfilgrastim support.
  - Held on 12/26/2023 and 01/23/2024 for platelets 77–80K.
  - Discontinued on 02/01/2024 because of thrombocytopenia.
- Pembrolizumab every 3 weeks since 10/24/2023; last dose 03/12/2024.
- Cabozantinib 40 mg daily started around mid-02/2024 and held since 03/05/2024.

**Liver-directed treatment:**
- Y-90 to the right liver lobe (05–06/2023).
- Ablation of a right lung lesion (09–10/2023).

**Radiation:**
- Lung SBRT (2021).
- Radiation to bone marrow sites: left pelvis and femur (2022), T2 (2022), right femur 30 Gy, left ischium and right sacrum (2023), T4–T7 (08/2023).
- Retroperitoneal mass, about 10 cm, 02–03/2024. The chart gives the dates both as 2/8–2/16 and 3/6–3/14.

**Supportive medications:**
- Darbepoetin every 3 weeks (last 03/12).
- Denosumab (last 03/19).
- Citalopram, levothyroxine, oxycodone.
- Loperamide and diphenoxylate-atropine for diarrhea caused by radiation.

**Other relevant history:**
- **Bleeding:** none on any visit.
- **Anticoagulation:** none now. She had a PE in 2019; anticoagulation was stopped in 05/2021.
- **Heparin:** no exposure documented.
- **Allergies:** penicillin and sulfonamides (rash) appear only in the narrative notes. The structured allergy list is empty and needs to be reconciled.

## Platelet timeline (K/uL)
| Date | Platelets | What was happening |
|---|---|---|
| 03/2023 | 269 | |
| 06/2023 | 157–229 | |
| 07/2023 | 135 | |
| 08–09/2023 | 93–106 | |
| 10/24/2023 | 150 | Pembrolizumab started |
| 11/2023–02/2024 | 77–102 | Fluctuating; partial recovery whenever trabectedin was held |
| 02/20/2024 | 106 | Trabectedin stopped; cabozantinib started |
| 03/04/2024 | 62 | |
| 03/10/2024 | 41 | |
| 03/19/2024 | 38 | Cabozantinib held since 03/05 |

The count settled at about 80–100K during 2023. It then fell steeply in late February and March (106 → 38, a 64% drop) and has not recovered 2 weeks after stopping cabozantinib. Cabozantinib has a half-life of about 99 hours, so recovery would usually have started by now.

## Other labs (03/19/2024)
- **Red cells:**
  - Hemoglobin 8.15 g/dL, down from 9.9 on 03/10.
  - MCV 106.9 fL; macrocytosis between 107 and 126 fL has persisted for more than a year.
  - RDW 14.4%.
- **Platelets:** MPV 10.8 fL (normal platelet size).
- **White cells:**
  - WBC 3.15 K/uL.
  - Absolute neutrophil count 1.53 K/uL, down from 3.1 on 03/10.
  - The chart also shows a "WBC 10" for 03/19; that value is from the urinalysis, not the blood count.
- **Chemistry:**
  - Creatinine 0.50 mg/dL.
  - Liver tests are improving: AST 24, ALT 19, alkaline phosphatase 139 (down from 244), total bilirubin 0.89.
  - Albumin 2.92 g/dL.
  - Calcium 7.76 mg/dL (about 8.6 corrected for albumin).
  - TSH 2.43.
- **Older results:** B12 1695 (08/2023), folate 12.4 (05/2023), ferritin 695 (08/2023), INR 1.0 (01/2024).
- **Never done:** LDH, haptoglobin, reticulocyte count, smear review, fibrinogen, D-dimer.

## Assessment
Grade 3 thrombocytopenia with falling red and white counts as well, in a heavily pretreated patient whose cancer is progressing. She has no bleeding. The picture points mainly to a marrow that is not producing enough platelets, from several causes at once:

1. **Worn-down bone marrow (main, long-standing cause).** Cumulative chemotherapy that suppresses the marrow (gemcitabine, docetaxel, doxorubicin, dacarbazine, about 19 cycles of trabectedin). Extensive radiation to marrow-bearing bone. Growing bone metastases that may be crowding out the marrow.
2. **Cabozantinib.** It is a known cause of low platelets, and the timing fits the recent fall. Because the count has not recovered off the drug, it is probably not the only cause.
3. **Recent palliative radiation.** This adds further marrow suppression.
4. **Immune thrombocytopenia from pembrolizumab — must be ruled out.** It is more likely in her because she already had immune hepatitis on ipilimumab/nivolumab. Against it: the other blood counts are also falling, platelet size is normal, and the decline has been gradual.
5. **Treatment-related MDS.** This is a real concern. She has persistent marked macrocytosis with normal B12 and folate, cytopenias in more than one cell line, and past exposure to dacarbazine, doxorubicin, trabectedin and radiation.
6. **Platelet consumption — not yet tested.**
   - Disseminated intravascular coagulation.
   - Microangiopathic process linked to VEGF inhibitors (blood vessel injury that destroys platelets).
   - Platelets trapped in an enlarged spleen from portal hypertension after Y-90 and liver metastases.
7. **Less likely.**
   - Nutritional deficiency (B12, folate or copper), given chronic diarrhea and falling albumin.
   - Heparin-induced thrombocytopenia (no documented heparin).
   - A false low count from clumping in the tube (the trend is consistent across draws).
   - Infection.
   - Citalopram does not lower the platelet count, but it weakens platelet function and so adds to bleeding risk.

**Anemia:** large red cells, probably from treatment or the marrow itself (MDS is also possible). The recent drop needs a check for hidden blood loss in the stool.

## Recommendations

**A. Tests**
1. **Ordered today:**
   - Repeat CBC with differential. If the smear shows clumping, repeat in a citrate tube.
   - Hematology smear review, looking for clumping, fragmented red cells, dysplasia, and signs of marrow infiltration (teardrop cells, immature cells in the blood).
   - Immature platelet fraction: high favors platelet destruction (such as immune), low favors poor production.
   - Reticulocyte count, LDH and haptoglobin (red-cell destruction or microangiopathic process).
   - PT/INR, aPTT, fibrinogen and D-dimer (DIC and liver function).
   - B12/folate and copper.
2. **Also recommended:**
   - Stool test for occult blood.
   - Type and screen.
   - Radiology comment on spleen size and signs of portal hypertension on the 02/2024 MRI.
   - HIV and HCV tests if not done before.
3. **Bone marrow biopsy** (with cytogenetics, MDS FISH and a myeloid gene panel) if any of these apply:
   - the smear shows dysplasia or marrow infiltration;
   - counts have not recovered 2–3 weeks after stopping cabozantinib;
   - the result would change treatment.

   Decide this together with her goals of care, since treatment is palliative.
4. **Platelet antibody testing is not recommended.**

**B. Monitoring and bleeding precautions**
- CBC with differential:
  - weekly while platelets are under 50K;
  - twice weekly if under 20K or if she bleeds;
  - otherwise at least with each pembrolizumab cycle.
- Comprehensive metabolic panel and liver tests with each draw.
- Bleeding precautions:
  - no NSAIDs or aspirin, and no intramuscular injections;
  - prevent falls;
  - teach her to report petechiae, gum or nose bleeding, black or bloody stools, blood in the urine, or headache.
- Citalopram: may continue, but monitor.
- Subcutaneous denosumab is acceptable with platelets of 20–30K or higher, with pressure on the site.

**C. Transfusion and treatment thresholds**
- **Platelet transfusion:**
  - prevent bleeding: transfuse if under 10K, or under 20K with fever or infection;
  - procedures: 50K or higher; neuraxial procedures: 80K or higher;
  - transfuse for significant bleeding at any count.
- **Mucosal bleeding:** tranexamic acid can be used, with caution because of her past PE.
- **Red cells:** transfuse for hemoglobin under 7–8 g/dL or symptoms.
- **Darbepoetin:** may continue, keeping her clot risk in mind.
- **If immune thrombocytopenia from pembrolizumab is confirmed:**
  - hold pembrolizumab;
  - prednisone 1 mg/kg/day or dexamethasone 40 mg daily for 4 days;
  - IVIG 1 g/kg if platelets are under 20K with bleeding;
  - if steroids fail: romiplostim or eltrombopag (a thrombopoietin receptor agonist), or rituximab.
- **If a microangiopathic process is found:** permanently stop cabozantinib, check ADAMTS13, and re-consult hematology urgently.
- **If DIC is found:** give cryoprecipitate when fibrinogen is under 150 mg/dL and she is bleeding.
- **Romiplostim for chemotherapy-related thrombocytopenia:** off-label but NCCN-supported. Consider it once immune thrombocytopenia and MDS have been clarified.

**D. Effect on cancer treatment**
- **Cabozantinib:** keep holding it. I agree with oncology's plan to restart only when platelets are 75K or higher and stable. Restart at a lower dose (for example 20 mg daily). Stop it permanently if the count drops again.
- **Pembrolizumab:** may continue if the workup does not point to immune thrombocytopenia. Hold it if that is suspected or if platelets fall below 25K. CBC, smear and immature platelet fraction results are needed before the next dose, due around 04/02/2024.
- **Other treatment:** avoid more marrow-suppressing drugs, including trabectedin again. Coordinate any further spine radiation with radiation oncology, using the smallest fields possible.
- **Goals of care:** a goals-of-care discussion with the patient, her spouse and palliative care is recommended.

**E. Follow-up**
- Hematology will review the smear and pending results.
- Repeat CBC by about 03/26/2024.
- Call hematology sooner for platelets under 20K, any bleeding, fever, or fragmented red cells on the smear.
- Please reconcile the allergy list (penicillin and sulfonamides).

— Benjamin Reed, MD, Hematology

---

**Chart inconsistencies noticed while reviewing:**
- The retroperitoneal radiation dates conflict between notes.
- One note gives the "last trabectedin dose" as 03/05/2023; the treatment history suggests early 01/2024.
- The latest oncology note cites "labs from 2/19" (platelets 37.1K). This most likely means the 03/19 draw.