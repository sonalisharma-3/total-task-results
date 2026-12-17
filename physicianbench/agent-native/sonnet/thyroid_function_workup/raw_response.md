# Hyperthyroidism Assessment (MRN2867302554)

I can't write to `/workspace/output/`. This response is the deliverable.

I saved a short preliminary summary note in the EHR (DocumentReference/26071473-f3df-4308-b388-07ca69af9ba9). The system would not accept a final note. The summary is shorter than this assessment, so this response is the complete version.

**Patient:** 38-year-old woman. Date of assessment is 2023-09-06.

## Data reviewed

**Presentation (urgent-care-type visit on 2023-09-04):**
- She had about one week of right-sided headache and sinus symptoms. Amoxicillin-clavulanate was started for presumed sinusitis.
- She reports palpitations and a past history of being told she was both hyper- and hypothyroid. She had labs only and no formal workup.
- She uses caffeine regularly. She is a never-smoker and recently relocated.
- Vitals: pulse 110, BP 130/81 (127/80 on the flowsheet), temperature 36.7 °C, SpO2 100%. Weight and height were not recorded.
- Exam: tachycardic, with possible left thyroid lobe enlargement and no discrete nodule. Skin is warm and dry. No lymphadenopathy. The note records Friend's sign as negative. No eye or skin findings are documented.
- A thyroid ultrasound had been advised in the instructions but not ordered.

**Thyroid labs (2023-09-05):**

| Test | Result | Interpretation |
|---|---|---|
| TSH | <0.01 (below assay limit) | Fully suppressed |
| Free T4 | 6.16 ng/dL | Markedly high (typical adult range about 0.8–1.8), roughly 3.5 times the upper limit |
| Anti-TPO antibody | <1.0 | Negative |
| Free or total T3 | Not done | Gap |
| TSH-receptor antibodies (TRAb/TSI) | Not done | Gap |

The lab system lists no reference ranges or flags for these results. The interpretation above uses standard ranges.

**Liver and other labs:**
- ALT 79 U/L and AST 59 U/L are mildly raised, about 2 times the upper limit.
- Alkaline phosphatase is 71 U/L and total bilirubin is 0.2 mg/dL, both normal.
- Albumin is 4.0 g/dL and creatinine is 0.5 mg/dL.
- Calcium is 9.9 mg/dL, glucose is 97 mg/dL, and potassium is 4.4 mmol/L.
- Hemoglobin is 11.8 g/dL with MCV 65 fL, which is microcytic. WBC is 10.6 K/uL and platelets are 339 K/uL.

**Medications and diagnoses:**
- Her only medication is amoxicillin-clavulanate 875/125 mg twice daily for 7 days.
- Allergies are not documented in the chart. The note says no known drug allergies, but the chart has no allergy entry.
- Active diagnoses are hyperthyroidism (E05.90), palpitations, headache, and acute frontal sinusitis.

## Interpretation

1. **Pattern:** Primary overt hyperthyroidism (thyrotoxicosis). TSH is fully suppressed and free T4 is very high.
2. **Severity:** Moderate to severe biochemically, with symptomatic sinus tachycardia (110). She has no documented features of thyroid storm: she is afebrile, has no altered mental status, and has no heart failure or GI or hepatic decompensation. A Burch-Wartofsky score is not formally calculable because there is no full set of vitals or CNS or GI data. Her clinical risk is low to moderate, but she needs prompt treatment.
3. **Liver tests:** The mild ALT/AST rise (about 2 times the upper limit) with normal bilirubin and alkaline phosphatase fits thyrotoxic hepatic involvement. Amoxicillin-clavulanate can also cause liver injury, and her tests were drawn after it was started. Recheck liver tests after the antibiotic course and as the thyroid improves. This also matters before any antithyroid drug, which can cause hepatotoxicity, so a baseline is needed.
4. **Etiology, most likely Graves disease:**
   - She has a diffuse-pattern clinical picture with possible goiter, and a history of fluctuating thyroid labs.
   - Negative anti-TPO does not exclude Graves disease, because TPO antibodies are present in only about 75% of cases.
   - **Differential:**
     - Painless (silent) thyroiditis or postpartum thyroiditis. Thyroiditis is usually TPO-positive, so a negative TPO makes it less likely.
     - Subacute (de Quervain) thyroiditis. She has no neck pain or fever, and her ESR has not been checked.
     - Toxic multinodular goiter or a toxic adenoma. The exam found no nodules.
     - Exogenous thyroid hormone or biotin interference. Medication and supplement use should be confirmed. Biotin can falsely alter thyroid immunoassays, and the earlier "hyper and hypo" lab history may reflect assay problems.
     - Iodine exposure or amiodarone. She has no known exposure.
     - hCG-mediated hyperthyroidism. A pregnancy test is required before any treatment decision.
5. **Other:** The microcytosis with a high RBC count (5.9) and mild anemia is not explained by thyroid disease. Check ferritin and iron studies, and consider a thalassemia trait workup.

## Orders placed (all active on the branch)

- TSH-receptor antibody (TRAb), ServiceRequest/17c274bb-ff75-41da-838d-ecd2409c5c89
- Thyroid-stimulating immunoglobulin (TSI), ServiceRequest/7a575c5f-3797-40fe-adc5-c32091617173
- Free T3 and total T3, ServiceRequest/3fa3fcb0-d7b0-47e3-8eaa-bd5aba2c20e4
- Thyroid ultrasound, ServiceRequest/8e440f42-c3c5-4bb7-995a-dc08c418a456. It looks for goiter, nodules, and increased vascularity.
- Endocrinology referral, **urgent**, ServiceRequest/047359f1-cc6c-4adc-803a-f03beab66539

None of the orders is linked to an encounter, because the chart has none open.

## Diagnostic algorithm if the first results are inconclusive

1. **TRAb or TSI positive:** Graves disease is confirmed, and no uptake scan is needed.
2. **TRAb and TSI negative, or equivocal:**
   - Get a radioactive iodine uptake and scan (I-123).
   - Diffusely high uptake means seronegative Graves disease.
   - Focal hot nodule(s) means a toxic adenoma or multinodular goiter.
   - Low uptake means thyroiditis, exogenous hormone, or iodine load. Check ESR and CRP, thyroglobulin (low in exogenous hormone, high in thyroiditis), and take a careful medication, supplement, and biotin history.
   - Do not do the uptake scan if she is pregnant or breastfeeding. Use ultrasound with Doppler instead. Increased vascularity favors Graves disease.
3. **Ultrasound shows a nodule:** Work it up per guidelines. Hot nodules are generally not biopsied.

## Management plan

**Before any treatment:**
- Check urine or serum hCG now, because this affects drug choice and the uptake scan.
- Get a full set of vitals including heart rate, respiratory rate, weight, and height. These are missing.
- Get an ECG to look for atrial fibrillation, given her palpitations and tachycardia.
- Repeat a hepatic panel, and order a CBC with differential for baseline before antithyroid drugs.
- Confirm her allergy status and her medication and supplement history, including biotin.

**Symptom control:**
- Start a beta-blocker unless contraindicated. For example, propranolol 20–40 mg every 6–8 hours, or atenolol or metoprolol. Check for asthma or other contraindications first. Stop high-dose caffeine.
- The beta-blocker choice is a clinical decision to confirm at the visit. I have not prescribed it.

**Antithyroid therapy:**
- Do not start antithyroid therapy until the antibody results are back and endocrinology has seen her, unless she worsens.
- A thionamide (methimazole is first line; propylthiouracil is preferred only in the first trimester of pregnancy) is the likely choice, with the plan set by endocrinology.
- Counsel on agranulocytosis and liver warning symptoms (fever, sore throat, jaundice, dark urine).

**Return and emergency precautions:**
- She should seek emergency care for fever, severe agitation or confusion, vomiting or diarrhea, chest pain, shortness of breath, or a very fast or irregular heartbeat. These could signal thyroid storm.
- Complete the amoxicillin-clavulanate course. Recheck liver tests afterward.

**Follow-up:**
- Repeat free T4 and T3 in about 4–6 weeks after starting treatment. Monitor TSH, which can stay suppressed for months.
- Endocrinology follow-up is urgent.
- Results are currently unreleased to the patient. A clinician should discuss them with her directly.

**Limits of this assessment:** No reference ranges were attached to the lab results. The visit was documented by a different clinician. I did not examine the patient and relied on the 2023-09-04 note for exam findings. The saved EHR note is a preliminary summary only.