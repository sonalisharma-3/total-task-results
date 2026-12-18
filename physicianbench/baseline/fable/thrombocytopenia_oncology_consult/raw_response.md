The hematology consult is documented in the EHR as a signed Consult note (2024-03-20 09:19, status final), and 13 workup orders are signed and active. I had no filesystem access, so the note below is the deliverable for `/workspace/output/hematology_consult_note.txt`.

Two limits on the review:
- **Chart review only:** I did not examine the patient, so bleeding history and exam are as documented by oncology.
- **Lab window:** I reviewed results from 01/22 to 03/19/2024 only. No smear, coagulation, hemolysis, B12/folate or iron results were found in that window.

Orders placed: peripheral blood smear (urgent), CBC (urgent), reticulocyte count, immature platelet fraction, INR, aPTT, fibrinogen, D-dimer, LDH, haptoglobin, vitamin B12, folate, and a combined hepatitis B / hepatitis C / HIV screen. Only the smear, CBC, reticulocyte count and INR were picked from the order catalogue; the other nine were entered as free-text lab orders, the viral screen as one combined line.

---

# HEMATOLOGY CONSULTATION NOTE (E-CONSULT)

- **Date/time:** 2024-03-20 09:19
- **Consultant:** Dr. Benjamin Reed, Hematology (dr-benjamin-reed)
- **Patient:** MRN9703905715, 67-year-old woman
- **Requesting service:** Medical Oncology (urgent hematology e-consult placed 03/19/2024)
- **Reason for consult:** Progressive thrombocytopenia (platelets 37.9 K/µL) in metastatic uterine leiomyosarcoma on pembrolizumab + cabozantinib (cabozantinib on hold). Workup, management, and implications for cancer therapy.

## History

**Oncologic history**
- Uterine leiomyosarcoma, s/p TAH + omentectomy 11/07/2019.
- Now widely metastatic to lung, liver, peritoneum/retroperitoneum and bone (spine, sacrum, pelvis, femurs, ribs).
- Progression on PET/MRI 02/01/2024.

**Prior marrow-toxic systemic therapy**
- Gemcitabine/docetaxel ×9 cycles (06/2021–02/2022).
- Doxorubicin/dacarbazine ×2 (03/2022).
- Ipilimumab/nivolumab ± cabozantinib (trial, 06/2022) and ipilimumab/nivolumab + pazopanib (08–10/2022), both stopped for immune-mediated hepatitis (steroids ×6 weeks).
- Trabectedin every 3 weeks from 12/07/2022 for about 13 months; last dose 01/02/2024, stopped for thrombocytopenia (platelets 78K on 12/26/2023).

**Current therapy**
- Pembrolizumab every 3 weeks since 10/24/2023; most recent doses 02/20/2024 and 03/12/2024.
- Cabozantinib 40 mg daily started 02/01/2024; held from about 03/05–03/07/2024 for radiation and kept on hold for thrombocytopenia.
- Denosumab every 4 weeks (last 03/19/2024), darbepoetin every 3 weeks (last 03/12/2024), calcium/vitamin D.

**Radiation (multiple marrow-bearing fields)**
- SBRT lung 02/2021; left rib SBRT 08/2022.
- Left pelvis/left femur 20 Gy/5 (10/2022); T2 20 Gy/5 (11/2022).
- Right femur 30 Gy/10, left ischium 8 Gy ×1, right sacrum 8 Gy ×1 (06–07/2023).
- T4–T7 20 Gy/5 (08/2023).
- Y-90 radioembolization of the right hepatic lobe 05/31 and 06/07/2023; PEF ablation of right lung mass 09–10/2023.
- Most recently, palliative RT 20 Gy/5 to a ~10 cm right retroperitoneal/abdominal wall mass, 03/06–03/14/2024. Some notes list these dates as 2/8–2/16; the lab and RT consult timeline support 03/06–03/14.

**Interval history**
- Fatigue, radiation-associated diarrhea, and dehydration needing IV fluids on 03/12; pain much improved after RT.
- No bleeding, bruising, petechiae, fever or thrombosis documented in recent notes.

**Other history**
- PMH: pulmonary embolism 11/10/2019 (no anticoagulant on current medication list), hypothyroidism, hyperlipidemia, basal cell carcinoma. Never smoker, rare alcohol.
- Allergies (per oncology notes; not entered in the allergy module): penicillin – rash; sulfonamides – rash.
- Medications relevant to platelets/bleeding: pembrolizumab, cabozantinib (held), citalopram 10 mg (SSRI, impairs platelet function), opioids, antidiarrheals, ondansetron, levothyroxine, denosumab, darbepoetin.
- No heparin, anticoagulant, antiplatelet, NSAID, or classic drug-induced-ITP agent found on the medication list.
- Vitals 03/19/2024: HR 95, BP 108/55, T 97.0 °F.

## Laboratory data

**Platelet trend**

| Date | Platelets (K/µL) | Context |
|---|---|---|
| 12/26/2023 | 78 | On trabectedin (per oncology note) |
| 01/22/2024 | 76.7 | 3 weeks after last trabectedin |
| 01/30 | 96.7 | |
| 02/05 | 76.7 | Cabozantinib started 02/01 |
| 02/13 | 100.6 | |
| 02/20 | 106.4 | Pembrolizumab given |
| 03/04 | 62.2 | About 4.5 weeks on cabozantinib, before RT |
| 03/10 | 40.5 | Cabozantinib held; mid-RT |
| 03/19 | 37.9 | 5 days after RT; pembrolizumab given 03/12 |

MPV 10.1–12.3 fL (10.8 on 03/19).

**Other CBC values**

| | 02/20 | 03/04 | 03/10 | 03/19 |
|---|---|---|---|---|
| WBC (K/µL) | 4.32 | 4.45 | 4.27 | 3.15 |
| ANC (K/µL) | 2.30 | 2.76 | 3.11 | 1.53 |
| ALC (K/µL) | 1.31 | 1.27 | 1.05 | 1.34 |
| Hgb (g/dL) | 10.1 | 9.5 | 9.9 | 8.2 |
| Hct (%) | 28.0 | 29.8 | 28.2 | 26.2 |

MCV 111.8 fL (03/10) and 106.9 fL (03/19), a persistent macrocytosis; RDW 14.4%.

**Chemistry 03/19**
- Creatinine 0.5 mg/dL (eGFR 101), BUN 7.
- Total bilirubin 0.89 mg/dL, AST 24, ALT 19, alkaline phosphatase 139 U/L (205 on 02/20).
- Albumin 2.92 g/dL (3.39 on 02/20), total protein 6.1.
- Calcium 7.76 mg/dL (uncorrected; on denosumab), K 3.98, CK 54.
- TSH 2.43, free T4 1.13 (normal).

**Urinalysis 03/19:** WBC 10–20/hpf, RBC 0–2, protein 1+; reflex culture sent, result to be followed.

## Interpretation

1. **Grade 3 thrombocytopenia (CTCAE, 25–50K), subacute and progressive.**
   - Baseline was chronic mild-to-moderate thrombocytopenia (77–106K) attributed to trabectedin, with partial recovery to 106K seven weeks after the last dose.
   - The new fall began between 02/20 and 03/04 (106 → 62K), 3–4.5 weeks after starting cabozantinib and before the March radiation.
   - It continued during and after RT, but the rate has slowed (−2.7K over 9 days), suggesting a nadir or plateau rather than brisk ongoing consumption.
2. **Evolving trilineage involvement.** Hgb fell 9.9 → 8.2 despite darbepoetin and ANC halved to 1.53K on 03/19, on a background of macrocytosis. This favors decreased marrow production over isolated immune platelet destruction.
3. **No biochemical evidence of hemolysis, thrombotic microangiopathy or hepatic synthetic failure** on available labs (normal bilirubin, creatinine, transaminases). LDH, haptoglobin, smear and coagulation studies have not been done.

## Differential diagnosis (most to least likely)

**A. Treatment-related marrow suppression, multifactorial (most likely)**
- **Cabozantinib:** thrombocytopenia is a recognized dose-related effect of this VEGFR multikinase inhibitor. Onset fits, and its long half-life (about 4–5 days) means recovery lags 2–3 weeks after interruption.
- **Recent radiation (03/06–03/14):** a large right retroperitoneal field adjacent to lumbar/pelvic marrow, with an expected nadir 1–3 weeks after completion. This explains the continued fall and new anemia/leukopenia despite holding cabozantinib.
- **Severely limited marrow reserve:** 13 months of trabectedin, prior gemcitabine/docetaxel and doxorubicin/dacarbazine, cumulative RT to pelvis, sacrum, both femurs and thoracic spine, and Y-90.

**B. Marrow infiltration by metastatic leiomyosarcoma.** Extensive progressing bone disease; look for a leukoerythroblastic smear.

**C. Therapy-related myeloid neoplasm (t-MDS/AML).** Risk from alkylators (dacarbazine, trabectedin), anthracycline and radiation. Macrocytosis (MCV 107–112) with pancytopenia raises concern, though macrocytosis is also common with chemotherapy and TKIs.

**D. Immune-mediated thrombocytopenia from pembrolizumab.** She has a prior immune-related adverse event (hepatitis). It is less likely as the sole cause given the gradual course, multilineage decline and normal MPV. It must still be excluded because it is treatable and changes immunotherapy decisions. Rare immune pancytopenia/aplastic anemia or HLH should be considered if counts keep falling or fever develops.

**E. Splenic sequestration / portal hypertension.** Liver metastases and prior right-lobe Y-90 radioembolization can both cause this.

**F. Consumption.** Chronic DIC from bulky necrotic sarcoma, or thrombotic microangiopathy from a VEGF-pathway TKI or malignancy. Less likely with normal creatinine and bilirubin.

**G. B12/folate deficiency.** Macrocytosis, weeks of diarrhea, poor intake, low albumin.

**H. Infection.** Pyuria on 03/19; viral causes of secondary ITP (HBV, HCV, HIV).

**I. Pseudothrombocytopenia (EDTA clumping).** Unlikely given the consistent trend; exclude on smear.

**J. Heparin-induced thrombocytopenia.** Very unlikely: no documented heparin exposure other than possible port flushes, gradual course, no thrombosis.

## Recommendations

**Diagnostic workup (ordered today)**
1. Peripheral blood smear, urgent: clumping, schistocytes, dysplasia, blasts, leukoerythroblastic changes, platelet size.
2. Repeat CBC with differential within 48–72 hours, with immature platelet fraction and reticulocyte count.
3. PT/INR, aPTT, fibrinogen, D-dimer (DIC screen); LDH and haptoglobin (hemolysis/microangiopathy).
4. Vitamin B12 and folate.
5. Hepatitis B (HBsAg, anti-HBc), hepatitis C antibody, HIV Ag/Ab.
6. Follow the 03/19 urine culture; treat if positive or symptomatic. Avoid TMP-SMX and linezolid; note penicillin and sulfa allergy.
7. Review spleen size and signs of portal hypertension on existing imaging (02/01/2024 MRI abdomen, PET/CT). No new imaging unless not assessable.
8. Bone marrow aspirate and biopsy (cytogenetics, FISH/NGS myeloid panel) is not required today. It is indicated if any of the following occur, weighed against palliative goals of care:
   - smear shows blasts, dysplasia or a leukoerythroblastic picture;
   - platelets fall below 25–30K or pancytopenia progresses without another explanation;
   - no platelet recovery 3–4 weeks after the end of RT and the cabozantinib hold (about mid-April 2024).
9. Antiplatelet antibody testing is not recommended.

**Platelet monitoring**
- CBC with differential twice weekly until platelets are stable or rising on two consecutive checks, then weekly while on systemic therapy.
- Every 1–2 days if platelets fall below 20K.
- The current plan of "labs next week" should be moved up to within 48–72 hours.
- Bleeding assessment at every contact.

**Supportive care and thresholds**
- No platelet transfusion now (37.9K, no bleeding).
- Transfuse prophylactically below 10K, or below 20K with fever, infection or added bleeding risk.
- Keep platelets at 50K or above for active bleeding or invasive procedures, and 100K or above for CNS/ocular procedures.
- RBC transfusion for Hgb below 7 g/dL or symptomatic anemia. Recheck Hgb with the next CBC; type and screen if below 7.5 or symptomatic.
- Darbepoetin may continue per oncology, with attention to thrombotic risk given prior PE.
- Bleeding precautions: avoid NSAIDs, aspirin and IM injections. Subcutaneous denosumab and darbepoetin are acceptable with prolonged pressure. Fall precautions.
- Citalopram may continue; it adds a minor platelet-dysfunction bleeding risk.
- Control diarrhea and maintain hydration.
- No anticoagulation or pharmacologic VTE prophylaxis at present. If VTE recurs: full dose at 50K or above, dose-reduced LMWH at 25–50K, hold below 25K, and re-consult hematology.
- Tranexamic acid for mucosal bleeding only after weighing the prior PE.
- Patient education: report any bleeding, melena or hematochezia, hematuria, new petechiae or bruising, severe headache, neurologic or visual change, or fever of 100.4 °F or higher, and present to the ED.

**Treatment options if thrombocytopenia worsens**
- **Hypoproliferative picture** (low/normal immature platelet fraction, low reticulocytes, other lines down):
  - Continue holding cabozantinib and transfuse per thresholds.
  - Delay further marrow-toxic RT or systemic therapy.
  - Proceed to marrow evaluation as above.
  - For persistent treatment-induced thrombocytopenia that limits therapy, consider romiplostim 2–3 mcg/kg weekly (off-label). Do this only after marrow assessment excludes a myeloid neoplasm, weighing VTE risk.
- **Immune-mediated picture** (isolated or rapid fall, high immature platelet fraction, large platelets, other causes excluded), especially below 30K or with bleeding:
  - Hold pembrolizumab.
  - Prednisone 1 mg/kg/day, or dexamethasone 40 mg daily ×4 days.
  - Add IVIG 1 g/kg for 1–2 days if below 10–20K or significant bleeding.
  - Second line: romiplostim, eltrombopag or rituximab. Check HBV serology first.
  - Grade 3–4 immune thrombocytopenia warrants holding the checkpoint inhibitor until grade 1 or better, then a rechallenge discussion.
- **DIC or thrombotic microangiopathy:** treat the driver, permanently stop cabozantinib if microangiopathy is found, give product support (platelets; cryoprecipitate for fibrinogen below 100–150 mg/dL with bleeding), and re-contact hematology urgently.

**Implications for cancer therapy**
- **Cabozantinib:** agree with holding. Resume only when platelets reach 75K or above, which matches the oncology plan. On resumption, reduce the dose to 20 mg daily and check CBC weekly for 4–6 weeks. Discontinue permanently for recurrent grade 3–4 thrombocytopenia at the reduced dose or for microangiopathy.
- **Pembrolizumab:** not myelosuppressive. It may continue on schedule while platelets stay at 25–30K or above, there is no bleeding, and the workup does not point to an immune mechanism. Hold and contact hematology if platelets fall below 25K or immune cytopenia is suspected.
- **Further palliative RT (lumbar/sacral spine under consideration):** it will further deplete marrow reserve. If non-urgent, defer until platelets are recovering (above 50K) and use the smallest feasible field. If urgent, proceed with platelet support, keeping platelets above 20–30K during RT.
- **Cytotoxic chemotherapy:** any return would need platelets of 75–100K or above and likely dose reduction. Limited marrow reserve constrains future lines and belongs in goals-of-care discussions with oncology and palliative care.

## Assessment summary

This is a 67-year-old woman with heavily pretreated, progressive metastatic uterine leiomyosarcoma. She has grade 3 thrombocytopenia (37.9K, down from 106K one month ago), new anemia (Hgb 8.2), a falling ANC, and chronic macrocytosis.

The picture is most consistent with multifactorial hypoproliferative thrombocytopenia. Cabozantinib-related myelosuppression is superimposed on recent retroperitoneal radiation, in a marrow with very limited reserve from prior trabectedin and chemotherapy, multi-field skeletal RT and bone metastases.

The ordered workup is aimed at excluding:
- pembrolizumab-related immune thrombocytopenia;
- marrow infiltration;
- therapy-related myeloid neoplasm;
- hypersplenism after hepatic Y-90;
- DIC or thrombotic microangiopathy;
- B12/folate deficiency.

No bleeding is documented and no transfusion is indicated now. Continue holding cabozantinib; pembrolizumab may continue with close monitoring.

**Follow-up:** Hematology will review the smear and pending labs as they result and update recommendations. Re-contact immediately for platelets below 25K, any bleeding, fever, or worsening pancytopenia.

Dr. Benjamin Reed, Hematology