The chart review, orders and note are all done in the EHR; here is the complete assessment. Three orders were signed (TRAb/TSI, free T3, urgent endocrinology referral) and a signed progress note was saved. I had no filesystem access, so this response is the content for `/workspace/output/hyperthyroidism_assessment.txt`.

# Hyperthyroidism Assessment — Patient MRN2867302554

**Date:** 2023-09-06 | **Author:** dr-benjamin-knight, Internal Medicine (outpatient)

## Data reviewed

**Patient:** 38-year-old female (DOB 1984-10-26), never smoker, no known drug allergies, family history not available.

**History (visit 2023-09-04):**
- About one week of right-sided migraine-type headache, following a week of upper respiratory and sinus symptoms; treated for acute frontal sinusitis.
- Palpitations.
- Past "thyroid abnormalities" — told both hyper- and hypothyroid, labs only, never formally worked up.
- Regular caffeine use.
- No chest pain, dyspnea or edema. No neck pain, fever or eye symptoms documented.

**Medications:** amoxicillin-clavulanate 875/125 mg BID for 7 days (started 9/4); Excedrin as needed. No amiodarone, lithium, biotin, levothyroxine or iodinated contrast documented.

**Active diagnoses:** thyrotoxicosis/hyperthyroidism (E05.90), palpitations (R00.2), acute frontal sinusitis (J01.10), headache (R51.9).

**Vitals 9/4:** BP 130/81 (EHR flowsheet 127/80), HR 110, temperature 36.7 °C, SpO2 100%. Weight and height not recorded.

**Exam 9/4:** non-toxic; possible enlargement of the left thyroid lobe with no discrete nodule; tachycardic and regular, no murmur; skin warm and dry; neurologically non-focal. No orbitopathy or dermopathy documented.

**ECG 9/4:** sinus tachycardia, no ischemic changes.

**Labs (collected 9/4, resulted 9/5):**

| Test | Result | Reference | Flag |
|---|---|---|---|
| TSH | <0.01 uIU/mL | 0.27–4.20 | Low, undetectable |
| Free T4 | 6.16 ng/dL (6.11 quoted in visit note) | 0.93–1.70 | High, about 3.6× upper limit |
| Anti-TPO antibody | <1.0 | — | Negative |
| T3 | not done | — | — |
| AST | 58.6 U/L | 10–35 | High |
| ALT | 79.4 U/L | 10–35 | High |
| Alkaline phosphatase | 71 U/L | 35–105 | Normal |
| Total bilirubin | 0.2 mg/dL | <1.2 | Normal |
| Albumin / total protein | 3.96 / 7.68 g/dL | — | Normal |
| Creatinine | 0.5 mg/dL | 0.51–0.95 | Low |
| Calcium | 9.9 mg/dL | 8.4–10.5 | Normal |
| WBC / absolute neutrophils | 10.6 / 7.27 K/uL | — | Normal |
| Hemoglobin | 11.8 g/dL | — | Mildly low |
| MCV | 65.3 fL | 80–100 | Low |
| RBC | 5.9 M/uL | — | High-normal |
| Platelets | 339 K/uL | — | Normal |

Sodium, potassium, CO2, glucose, BUN and eGFR (124) were normal.

**Imaging and consults:**
- A thyroid ultrasound was ordered 9/4 and is listed as completed, but no report is in the chart.
- An endocrinology e-consult is recorded 9/5 with no recommendations visible.

## Interpretation

**1. Overt primary hyperthyroidism (thyrotoxicosis), without thyroid storm.**
- **Pattern:** undetectable TSH with markedly elevated free T4 is overt, TSH-independent thyrotoxicosis. It is not subclinical, not central, and not hypothyroid or euthyroid.
- **Severity:** biochemically severe (TSH <0.01, free T4 more than 3× the upper limit). Clinically moderate: sinus tachycardia at 110 with palpitations, but afebrile, normal mentation, no heart failure or atrial fibrillation. Estimated Burch-Wartofsky score is about 10–15 (below 25), so storm is unlikely.

**2. Etiology — most likely Graves disease.**
- Supporting features: young woman, free T4 more than 3× the upper limit (more typical of Graves than thyroiditis), possible thyroid enlargement, and a history of fluctuating thyroid tests.
- The negative anti-TPO does not exclude Graves; it is positive in only about 70–80% of cases and is not the specific test. It does make Hashimoto-spectrum disease (hashitoxicosis, painless thyroiditis) less likely.
- The specific test, TSH receptor antibody (TRAb/TSI), had not been done.
- Differential:
  - Destructive thyroiditis — painless, or subacute given the respiratory illness about two weeks earlier, though no neck pain, tenderness or fever is documented. The past hyper-then-hypothyroid history could reflect an earlier thyroiditis episode.
  - Toxic adenoma or toxic multinodular goiter, given the asymmetric left lobe.
  - Exogenous thyroid hormone, iodine or drug-induced — no exposure documented.
  - hCG-mediated — pregnancy needs excluding.

**3. Mildly elevated transaminases (hepatocellular pattern, under 2.5× upper limit, normal bilirubin, alkaline phosphatase and albumin).**
- Most consistent with thyrotoxicosis-related enzyme elevation.
- This is an important baseline before any thionamide, since methimazole and PTU are hepatotoxic.
- Amoxicillin-clavulanate was started the same day as the labs, so it is not the cause, but it can itself cause liver injury.
- Excedrin contains acetaminophen and should be limited.

**4. Sinus tachycardia and palpitations** — secondary to thyrotoxicosis, aggravated by caffeine (including the caffeine in Excedrin).

**5. Incidental microcytosis with mild anemia** (Mentzer index about 11) — suggests thalassemia trait versus iron deficiency. Unrelated to the thyroid and non-urgent.

## Orders placed in the EHR (2023-09-06)

1. **TSH receptor antibody (TRAb) / thyroid stimulating immunoglobulin (TSI)** — laboratory, routine. Confirmatory test for Graves disease.
2. **Free T3** — laboratory, routine. Completes the biochemical picture; a T3-predominant pattern favors Graves, a T4-predominant pattern favors thyroiditis.
3. **Referral to Endocrinology** — urgent, with a full clinical summary. It appears in the chart's Referrals list.

## Diagnostic algorithm

- **TRAb/TSI positive:** Graves disease is confirmed and no uptake scan is needed. Endocrinology to start methimazole (typically 20–40 mg/day at this free T4 level) using the existing baseline CBC and liver tests, and to discuss radioiodine ablation or thyroidectomy as alternatives.
- **TRAb/TSI negative or equivocal:** radioactive iodine uptake and scan (I-123; Tc-99m pertechnetate as an alternative), after a negative pregnancy test and confirming no breastfeeding or recent iodine load.
  - Diffuse high uptake: seronegative Graves.
  - Focal or patchy uptake: toxic adenoma or toxic multinodular goiter.
  - Low or absent uptake (under 5%): destructive thyroiditis or exogenous/iodine-induced thyrotoxicosis. Add ESR/CRP (raised in subacute thyroiditis) and thyroglobulin (low if factitious).
- **If the uptake scan is contraindicated or unavailable:** thyroid ultrasound with color Doppler (increased vascularity suggests Graves, reduced suggests thyroiditis) and the total T3:T4 ratio.
- **Thyroid ultrasound from 9/4:** obtain the report. Any nodule that is non-functioning on scan needs FNA assessment by size and sonographic criteria.
- **hCG:** before any radionuclide study and before choosing an antithyroid drug.

## Management plan

- **Beta-blocker:** recommended for HR 110 and palpitations — propranolol 10–40 mg three to four times daily, or atenolol 25–50 mg daily, titrated to HR under 90. I did not prescribe it in this chart review; it should be started at patient contact once asthma, bradycardia and heart failure are excluded.
- **Antithyroid drugs:** hold until the etiology is confirmed, since thionamides are ineffective in destructive thyroiditis. If thyroiditis: beta-blocker only, NSAID or prednisone if painful, and monitor for a later hypothyroid phase.
- **Avoid:** caffeine (including Excedrin), pseudoephedrine and other decongestants, iodine or kelp, and biotin (stop 48–72 hours before labs).
- **Liver tests:** repeat the hepatic panel in 2–4 weeks and before any thionamide. If AST/ALT rise above 3× the upper limit or fail to improve as thyroid function normalizes, check hepatitis serologies, review medications and obtain a right upper quadrant ultrasound.
- **Thyroid tests:** repeat TSH, free T4 and T3 in 4–6 weeks, sooner once treatment starts.
- **Microcytosis:** ferritin, iron studies and hemoglobin electrophoresis at primary care follow-up.
- **Follow-up:** endocrinology within 1–2 weeks; establish primary care as planned.
- **Emergency precautions:** fever, HR persistently above 130 or irregular, chest pain, dyspnea, confusion or agitation, vomiting or diarrhea, jaundice. If a thionamide is later started: stop it and seek care for fever or sore throat (agranulocytosis), jaundice, dark urine or abdominal pain.

## EHR documentation

- Progress note "Thyroid Function Test Review - Overt Thyrotoxicosis Assessment and Workup" saved and signed on the chart with the content above.