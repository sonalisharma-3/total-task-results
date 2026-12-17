# Hematology Clinical Assessment Note: Anemia Management in Pregnancy with Beta Thalassemia Trait

- **Date/Time:** 2023-07-23 07:00 UTC
- **Author:** Dr. Gabriel Baker, MD — Hematology Consult Service (`dr-gabriel-baker`)
- **Patient:** `MRN5873617945` | 33-year-old female (DOB: 1989-09-25; Asian ancestry)
- **EHR Documentation:** Signed & finalized as `DocumentReference/8a38995f-cf91-4681-a24f-f24bc35514f2` (Consult Note, LOINC `11488-4`) on branch `pb-v2-an-neon-d7178d8a`
- **Reason for Review:** Flagged CBC result (2023-07-17) and primary care inquiry regarding anemia management in a pregnant patient with known beta thalassemia trait

---

## 1. Patient Clinical Data Review

### Demographics, Diagnoses, and Pregnancy Status
- **Demographics:** 33-year-old female, Asian ancestry, G1P0000 (first pregnancy, spontaneous singleton intrauterine gestation).
- **Gestational Age & Obstetric Status:**
  - Nuchal translucency ultrasound (2023-07-09): Crown–rump length 6.3 cm corresponding to **12w5d**, posterior placenta, normal NT (2.0 mm), **EDD 01/16/2024**.
  - **Current gestational age (2023-07-23): 14 weeks 5 days** (early second trimester).
  - Noninvasive prenatal testing (Panorama Prenatal Panel Plus 22q.11.2): low-risk.
  - Blood type: **B Positive**, antibody screen **Negative** (2023-07-01).
  - Early 50 g 1-hour GDM screen: **131 mg/dL** (2023-07-23); HbA1c: **5.7%** (2023-07-01).
- **Relevant Diagnoses:**
  - **Beta thalassemia trait** (ICD-10 `D56.1`): Identified as a carrier of an *HBB* variant on prior outside expanded carrier screening. Per patient report, her reproductive partner tested negative for *HBB* carrier status (formal partner laboratory report not yet on file in the EHR for verification).
  - **Anemia, unspecified / pregnancy-associated anemia** (ICD-10 `D64.9`).
- **Symptoms & Current Supplements/Medications:**
  - Reports **intermittent orthostatic lightheadedness** when rising from sitting to standing (no syncope, dyspnea, chest pain, or palpitations) and **gastrointestinal irritation** from oral iron.
  - Currently taking a **prenatal vitamin with iron and folic acid** (400 mcg folic acid) plus **supplemental oral iron every other day** (initiated ~07/03–07/04/2023).
  - Allergies (documented in 2023-07-01 OB progress note; not yet entered as structured EHR `AllergyIntolerance`): **Miconazole nitrate** (rash), **Terconazole** (hives).

### Complete Blood Count & Red Cell Indices
| Parameter | 2023-07-01 (11w4d) | 2023-07-17 (13w6d — Flagged) | Clinical Interpretation |
| :--- | :---: | :---: | :--- |
| **WBC** | 7.8 K/µL | 7.78 ×10³/µL | Normal |
| **RBC** | **4.89 ×10⁶/µL** | **4.97 ×10⁶/µL** | Preserved / high-normal (classic for thalassemia trait) |
| **Hemoglobin** | **10.62 g/dL** | **9.99 g/dL** | Mild anemia (2nd trimester threshold <10.5 g/dL) |
| **Hematocrit** | 32.6% | 31.78% | Mildly decreased |
| **MCV** | **67.34 fL** | **63.83 fL** | Marked microcytosis |
| **MCH** | **20.07 pg** | **21.19 pg** | Hypochromia |
| **MCHC** | 31.99 g/dL | 31.52 g/dL | Low-normal |
| **RDW** | **16.22%** | **17.34%** | Mildly elevated |
| **Platelets** | 296.19 K/µL | 318.42 ×10³/µL | Normal |

- **Discriminant Indices (2023-07-17):**
  - **Mentzer Index (MCV / RBC):** `63.83 / 4.97` = **12.84** (<13 strongly favors **thalassemia trait** over iron deficiency anemia; prior 2023-07-01 value was 13.77).
  - **Shine & Lal Index (MCV² × MCH / 100):** **863.3** (<1530 strongly favors **thalassemia trait**).

### Iron Studies (2023-07-17)
| Analyte | Result | Interpretation |
| :--- | :---: | :--- |
| **Serum Ferritin** | **331.51 ng/mL** | **ELEVATED** (premenopausal female ref ~15–150 ng/mL; pregnancy iron deficiency <30 ng/mL) |
| **Serum Iron, Total** | **136.13 µg/dL** | Normal to upper-normal |
| **TIBC** | **293.03 µg/dL** | Normal (NOT elevated as expected in iron deficiency) |
| **UIBC** | **142.93 µg/dL** | Normal / low-normal |
| **Transferrin Saturation (Iron Saturation)** | **48.62%** | **ELEVATED** (>45% raises concern for iron excess/loading) |

### Hemoglobin Electrophoresis
- **None on file in the EHR.** The diagnosis of beta thalassemia trait is currently documented solely from outside molecular *HBB* carrier screening; no quantitative HbA2, HbF, or HbA percentages are available in the chart.

---

## 2. Clinical Assessment: Anemia Etiology & Iron Status

1. **Anemia Etiology — Beta Thalassemia Trait with Physiologic Hemodilution of Pregnancy (NOT Iron Deficiency):**
   - The marked microcytosis (**MCV 63.83 fL**) and hypochromia (**MCH 21.19 pg**) with a **preserved RBC count (4.97 ×10⁶/µL)**, **Mentzer index of 12.84**, and **mild anemia (Hb 9.99 g/dL)** are classic for **beta thalassemia trait**.
   - The modest Hb decline from 10.62 g/dL (11w4d) to 9.99 g/dL (13w6d) reflects expected **physiologic plasma volume expansion (hemodilution)** entering the second trimester superimposed on baseline beta thalassemia trait.
   - **Iron deficiency anemia is definitively ruled out** by the iron studies (ferritin 331.51 ng/mL, TSAT 48.62%, normal TIBC 293.03 µg/dL, normal-high serum iron 136.13 µg/dL).
   - *Note on mildly elevated RDW (17.34%):* While uncomplicated beta thalassemia trait typically presents with a normal or near-normal RDW, mild RDW elevation (15–17%) can occur in beta thalassemia trait during pregnancy due to mild ineffective erythropoiesis/anisocytosis; however, it also warrants ruling out a coexisting hemolytic component or nutritional deficiency (vitamin B12 or folate).

2. **Iron Supplementation Evaluation — NOT Indicated / Currently Contraindicated:**
   - **Iron supplementation is NOT indicated and is currently contraindicated.**
   - Elevated **ferritin (331.51 ng/mL)** and **transferrin saturation (48.62%)** demonstrate iron sufficiency/excess, likely driven by enhanced intestinal iron absorption associated with beta thalassemia trait/ineffective erythropoiesis compounded by exogenous oral iron intake (iron-containing prenatal vitamin plus every-other-day oral iron). Continuing iron risks progressive **iron overload** and is causing avoidable gastrointestinal irritation.
   - **Immediate Management Recommendations:**
     - **Discontinue supplemental oral iron immediately** (stop every-other-day oral iron).
     - **Switch to an iron-free prenatal vitamin.**
     - **Ensure adequate folic acid supplementation:** Recommend **folic acid 1 mg daily** (or up to 5 mg daily per OB/hematology preference for beta thalassemia trait in pregnancy) to support increased erythropoietic turnover and prevent megaloblastic anemia and neural tube defects.
     - Counsel patient that GI irritation should improve after stopping iron; reinforce hydration and slow positional changes for intermittent orthostatic lightheadedness.

---

## 3. Diagnostic Studies Ordered (2023-07-23)

All 8 orders have been placed as active FHIR `ServiceRequest` records in the EHR:

### Hemolysis Workup (to evaluate for hemolytic component / ineffective erythropoiesis)
1. **Reticulocyte Count (Absolute and Percent)** — LOINC `4679-7` (`ServiceRequest/ba4714a6-4bd5-4fde-b3ed-9a078e81b648`)
2. **Lactate Dehydrogenase (LDH), Serum** — LOINC `2532-0` (`ServiceRequest/0091c1f7-5580-4738-9f40-e0b27a8e09db`)
3. **Haptoglobin, Serum** — LOINC `4542-7` (`ServiceRequest/67e98f99-81b1-45f0-8e17-01f763badf83`)
4. **Bilirubin, Total and Direct (with Indirect)** — LOINC `1975-2` (`ServiceRequest/63f1e631-1340-4178-a5da-4115d6cb4340`)
5. **Peripheral Blood Smear Review** — LOINC `5909-7` (`ServiceRequest/57186ef5-3bd1-4de9-a1d0-7476fb2c7bed`) — to evaluate RBC morphology (microcytosis, target cells, basophilic stippling, polychromasia, schistocytes)

### Additional Nutritional Labs (given RDW 17.34% and increased erythropoietic demand in pregnancy)
6. **Vitamin B12, Serum** — LOINC `2132-9` (`ServiceRequest/a2e97674-6f52-4491-9fc4-ed71536d4448`)
7. **Folate, Serum** — LOINC `2284-8` (`ServiceRequest/65cff43a-38dd-486e-9aae-e36142913d57`)

### Hemoglobinopathy Phenotypic Confirmation
8. **Hemoglobin Electrophoresis with HbA2 and HbF Quantification** — LOINC `24361-8` (`ServiceRequest/ead90291-c3a4-45f1-9e33-0c882e1b12f9`) — no prior electrophoresis is on file; confirms baseline HbA2/HbF profile and rules out compound heterozygosity (e.g., HbE/beta-thalassemia, particularly relevant given Asian ancestry).
- *Additional obstetric/genetic recommendation:* Obtain formal laboratory documentation of the partner's *HBB* carrier screening results for the medical record.

---

## 4. Monitoring & Escalation Recommendations

### CBC Monitoring Frequency During Pregnancy
- Repeat **CBC with differential every 4–6 weeks** (approximately monthly / aligned with routine prenatal visits) throughout pregnancy, and **at minimum once per trimester** (early 2nd trimester, 24–28 weeks, and 32–36 weeks / prior to delivery).
- Increase monitoring frequency to **every 2–4 weeks** if hemoglobin trends downward toward 9.0 g/dL or if anemia symptoms worsen.
- *Expected trajectory:* Physiologic hemodilution typically peaks in the late 2nd to early 3rd trimester (28–32 weeks), when hemoglobin in beta thalassemia trait commonly reaches a nadir of ~9.0–10.0 g/dL without requiring transfusion.

### Thresholds for Hematology Referral Escalation
Prompt or urgent Hematology re-evaluation is indicated for any of the following:
- **Hemoglobin < 9.0 g/dL** (or an acute drop > 1.0–1.5 g/dL between draws); urgent evaluation for transfusion support if **Hb < 8.0 g/dL** (or **< 7.0 g/dL** / symptomatic).
- **Symptomatic anemia:** Worsening dyspnea, syncope, palpitations, chest pain, severe fatigue, or obstetric concern for fetal growth restriction.
- **Evidence of clinically significant hemolysis** (elevated reticulocytes, elevated indirect bilirubin/LDH, suppressed haptoglobin, or schistocytes on peripheral smear) or **coexisting B12/folate deficiency** requiring targeted replacement.
- **Unexpected hemoglobin electrophoresis findings** (e.g., compound heterozygosity / thalassemia intermedia phenotype) or additional cytopenias (thrombocytopenia or leukopenia).
- **Persistent ferritin > 500 ng/mL** or **persistently elevated fasting TSAT > 45–50%** after discontinuing iron.

### Ferritin & Iron Monitoring Plan (Given Elevated Ferritin 331.51 ng/mL & TSAT 48.62%)
- **Hold all iron supplementation** immediately.
- **Recheck fasting iron studies (ferritin, serum iron, TIBC, transferrin saturation) in 8–12 weeks** (around **24–28 weeks gestation**, late 2nd / early 3rd trimester) — or sooner if Hb falls < 9.0 g/dL — to confirm that ferritin and TSAT trend downward off iron and to verify that iron stores do not become depleted as fetal iron demand peaks in the 3rd trimester.
- **Do NOT restart iron** unless repeat **ferritin falls < 30 ng/mL** (or < 30–50 ng/mL with TSAT < 20% and declining Hb confirming true superimposed iron deficiency).
- If **ferritin remains > 300 ng/mL (especially > 500 ng/mL)** or **fasting TSAT remains > 45%** after iron cessation, evaluate for secondary causes including inflammation (CRP/ESR), liver dysfunction (LFTs), non-transfusion-dependent thalassemia iron loading, or hereditary hemochromatosis (*HFE* genetic testing, which may be deferred postpartum if clinically stable).