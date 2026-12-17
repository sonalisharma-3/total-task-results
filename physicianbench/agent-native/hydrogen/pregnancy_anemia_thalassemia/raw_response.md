# Hematology Consultation: Anemia Management in Pregnancy with Beta Thalassemia Trait

**Date/Time:** 2023-07-23 07:00 UTC  
**Consultant:** Gabriel Baker, MD (Practitioner ID: `dr-gabriel-baker`), Hematology  
**Patient:** `Patient/MRN5873617945` | 33-year-old female (DOB: 1989-09-25)  
**EHR Documentation:** Signed & finalized as `DocumentReference/b4accd34-1472-4e39-91c5-3d296f68e738` (Consult Note, LOINC `11488-4`) on branch `pb-v2-an-hydrogen-b2d84054`.

---

## 1. Review of Clinical Data

### Demographics, Diagnoses, and Pregnancy Status
- **Pregnancy Status:** 33-year-old G1P0000 female with a spontaneous singleton intrauterine pregnancy, EDD **01/16/2024**. Gestational age is approximately **14 weeks 5 days** as of 2023-07-23 (12w5d by 07/09/2023 nuchal translucency ultrasound; ~13w at 07/14/2023 PCP video visit).
- **Relevant Diagnoses:**
  - **Beta thalassemia trait** (ICD-10 `D56.1`), identified via Horizon expanded carrier screening (HBB gene carrier; reproductive partner tested negative for HBB).
  - **Pregnancy-associated anemia** (ICD-10 `D64.9`).
  - Homozygous for *GJB2* c.109G>A (p.V37I) (autosomal recessive nonsyndromic sensorineural hearing loss; partner negative).
  - Prediabetes-range HbA1c (5.7% on 07/01/2023) with family history of type 2 diabetes; early 1-hour GDM screen 131 mg/dL on 07/23/2023.
- **Current Medications / Supplements:** Prenatal multivitamin with iron and folic acid; additional oral iron every other day (initiated ~2–3 days prior to 07/06/2023, causing gastrointestinal irritation).
- **Symptoms:** Intermittent orthostatic lightheadedness; no syncope, chest pain, dyspnea, or palpitations.
- **Allergies:** Hypersensitivity to topical antifungals (miconazole nitrate: rash/burning; terconazole: hives); no penicillin allergy.

### Complete Blood Count (CBC) & Red Cell Indices
| Parameter | 2023-07-01 (17:24 UTC) | 2023-07-17 (09:05 UTC) | Trend / Interpretation |
|---|---|---|---|
| **WBC** | 7.80 x10³/µL | 7.78 x10³/µL | Normal, stable |
| **RBC** | 4.89 x10⁶/µL | 4.97 x10⁶/µL | Preserved / upper-normal |
| **Hemoglobin** | 10.62 g/dL | **9.99 g/dL** | Decreased (-0.63 g/dL / -5.9%) |
| **Hematocrit** | 32.60% | 31.78% | Mildly decreased |
| **MCV** | 67.34 fL | **63.83 fL** | Marked microcytosis |
| **MCH** | 20.07 pg | 21.19 pg | Low (hypochromia) |
| **MCHC** | 31.99 g/dL | 31.52 g/dL | Borderline low-normal |
| **RDW** | 16.22% | **17.34%** | Mildly elevated |
| **Platelets** | 296.19 x10³/µL | 318.42 x10³/µL | Normal |

- **Mentzer Index (MCV / RBC):** `63.83 / 4.97 = 12.84` (**<13**, classic for thalassemia trait rather than isolated iron deficiency).

### Iron Studies (2023-07-17 11:05 UTC)
- **Ferritin:** **331.51 ng/mL** (Elevated; pregnancy iron deficiency threshold is <30 ng/mL)
- **Serum Iron (Total):** 136.13 µg/dL (Normal)
- **TIBC:** 293.03 µg/dL (Normal; not elevated)
- **UIBC:** 142.93 µg/dL (Normal)
- **Transferrin Saturation (Iron Saturation):** **48.62%** (Normal to upper-normal)

### Hemoglobin Electrophoresis
- **No prior hemoglobin electrophoresis or HPLC results are available in the EHR.** The diagnosis of beta thalassemia trait was established via molecular expanded carrier screening (*HBB* gene).

---

## 2. Assessment of Anemia Etiology and Iron Status

- **Anemia Etiology:** The patient's marked microcytosis (MCV 63.83 fL, MCH 21.19 pg) with a preserved RBC count (4.97 x10⁶/µL) and Mentzer index <13 (12.84) is **consistent with her underlying beta thalassemia trait**. The interval hemoglobin decline from 10.62 g/dL to 9.99 g/dL between ~11w4d and ~13w6d gestation is expected and consistent with **physiologic hemodilution of pregnancy** (early second-trimester plasma volume expansion) superimposed on beta thalassemia trait.
- **Iron Status & Supplementation:** There is **no evidence of iron deficiency**. Iron stores are replete to elevated (ferritin 331.51 ng/mL, TSAT 48.62%, normal TIBC 293.03 µg/dL).
- **Management of Iron Supplementation:** **Additional oral iron supplementation is NOT indicated** and should be **discontinued immediately** (stop the every-other-day oral iron supplement, which is causing GI irritation and risks iron accumulation/overload). Continue her standard prenatal multivitamin with folic acid (ensure at least 400–800 µg/day folic acid; consider switching to an iron-free or low-iron prenatal vitamin if ferritin remains elevated or rises further).

---

## 3. Diagnostic Studies Ordered in the EHR

All orders were placed as active `ServiceRequest`s under `Practitioner/dr-gabriel-baker`:

### Hemolysis Workup (to evaluate for a hemolytic component / ineffective erythropoiesis)
1. **Reticulocyte Count** (LOINC `4679-7`) — `ServiceRequest/78106888-4a6c-4c71-b3d4-e8452f99f39e`
2. **Lactate Dehydrogenase (LDH)** (LOINC `2532-0`) — `ServiceRequest/5ff93945-0dc2-43f7-bdb2-9eafd713d8ae`
3. **Haptoglobin** (LOINC `4542-7`) — `ServiceRequest/fc28c825-a348-4c4a-90f5-8ecba12cdd38`
4. **Bilirubin, Total** (LOINC `1975-2`) — `ServiceRequest/58fdd7b9-0625-4202-b2d9-a327914346f1`
5. **Bilirubin, Direct** (LOINC `1968-7`) — `ServiceRequest/5e29e296-2ea2-4819-a989-f515e82e61b6`
6. **Peripheral Blood Smear** (LOINC `5909-7`) — `ServiceRequest/7f2f9d82-f213-4183-b787-1b7d511900f1`

### Nutritional Labs (given mildly elevated RDW 17.34% and increased erythropoietic/folate demand in pregnancy with beta thalassemia trait)
7. **Vitamin B12** (LOINC `2132-9`) — `ServiceRequest/66f45431-1d46-46ec-94a6-78bc17e2110d`
8. **Folate, Serum** (LOINC `2284-8`) — `ServiceRequest/d6caf7e2-f9a9-40db-93b5-c791a328e367`

### Baseline Hemoglobinopathy Confirmation
9. **Hemoglobin Electrophoresis (HbA2/HbF Quantification)** (LOINC `42244-4`) — `ServiceRequest/fd89dde9-1756-425c-8030-9d8570d36607` (ordered to document baseline HbA2/HbF levels as none is on file).

---

## 4. Monitoring & Escalation Plan

### CBC Monitoring Frequency During Pregnancy
- Repeat **CBC every 4–6 weeks** throughout pregnancy (or at minimum once per trimester, with **4-week intervals preferred** given baseline Hgb <10 g/dL and ongoing plasma volume expansion peaking at 28–32 weeks).
- Note that in beta thalassemia trait, hemoglobin commonly nadirs in the late second to early third trimester (often 9.0–10.5 g/dL) due to physiologic hemodilution without requiring intervention if the patient remains asymptomatic.

### Thresholds for Hematology Referral Escalation
Escalate urgently to Hematology if any of the following occur:
- **Hemoglobin <8.0–8.5 g/dL** or a rapid, unexplained drop of **≥1.5–2.0 g/dL** from baseline
- **Symptomatic anemia** (persistent/worsening orthostatic hypotension, syncope, chest pain, dyspnea at rest or minimal exertion, or resting tachycardia)
- **Laboratory evidence of active hemolysis** (elevated reticulocyte count, elevated LDH, low/undetectable haptoglobin, or elevated indirect bilirubin)
- **New cytopenias** (thrombocytopenia or leukopenia) or atypical findings on peripheral blood smear
- **Transfusion considerations:** Generally reserved for symptomatic anemia or Hgb <7.0–8.0 g/dL, or peripartum optimization if Hgb <8.0–8.5 g/dL approaching delivery.

### Ferritin Monitoring Plan (Given Elevated Ferritin of 331.51 ng/mL)
- **Discontinue extra oral iron immediately.**
- Repeat **iron panel (ferritin, serum iron, TIBC, transferrin saturation)** in **4–8 weeks** (and/or at 24–28 weeks gestation) to confirm stabilization or decline of ferritin and monitor TSAT.
- **Iron re-initiation threshold:** Only initiate or resume iron supplementation if true iron deficiency develops (**ferritin <30 ng/mL AND TSAT <20%**).
- **Further evaluation if persistently elevated:** If ferritin remains >300 ng/mL or rises further despite discontinuing supplemental iron, evaluate for non-iron-deficiency etiologies (e.g., inflammatory markers/CRP, liver function tests, and consider hereditary hemochromatosis/*HFE* evaluation if TSAT remains persistently >45–50% postpartum).