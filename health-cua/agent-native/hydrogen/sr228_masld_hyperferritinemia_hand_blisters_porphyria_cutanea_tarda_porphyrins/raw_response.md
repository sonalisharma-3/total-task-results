### Hepatology Evaluation Summary — Miguel Molina (`Patient/sr-228`, MRN `SYN-0577359`)

#### 1. Review & Integration of Clinical Data
- **Primary Care (2024-05-22, Gustavo Remmington, MD):** Referred for hepatic steatosis, rising aminotransferases, and hyperferritinemia. No iron tablets, vitamin C, multivitamins, transfusions, or known family history of liver disease. Vitals: BP 134/84 mmHg, Wt 99 kg, Ht 177 cm, BMI 31.6 kg/m².
- **Urgent Care (2024-05-06, Delphine Harrow, PA-C):** Evaluated for 3 months of recurrent 6–8 mm tense bullae and crusted erosions on the dorsal hands/fingers after yard work, sun exposure, and minor trauma, healing with small white milia and shallow atrophic scars (no mucosal lesions). Wife also noted new coarse facial hypertrichosis over the upper malar cheeks and temples since winter, and patient reported morning reddish-brown urine (urine dipstick negative for blood and protein, pointing to porphyrinuria).
- **Social History Reconciliation:** Charted as an ex-smoker in primary care, but urgent care documented active smoking (~1 pack/day, 24 pack-years) and alcohol consumption of 10–14 beers/week.
- **Laboratory Data (2024-05-20 & 2023-11-08):**
  - **Iron studies:** Ferritin 1,060 ng/mL (up from 820 ng/mL in Nov 2023), Serum Iron 196 µg/dL, TIBC 302 µg/dL, Transferrin Saturation (TSAT) **65%**.
  - **Liver panel:** ALT 84 U/L (up from 71 U/L), AST 57 U/L, GGT 162 U/L, ALP 104 U/L, Total Bilirubin 0.6 mg/dL, Albumin 4.3 g/dL.
  - **Hematology / Inflammation / Metabolic:** Hemoglobin 16.1 g/dL, Platelets 228 K/µL, CRP 2.4 mg/L (normal), HbA1c 6.0%.
  - **Viral serologies (2024-05-20):** HCV antibody negative, HBsAg negative, HIV-1/2 Ag/Ab negative.
  - **FIB-4:** 1.42 (indeterminate zone ≥1.30).
- **Imaging (2024-04-16, Abdominal Ultrasound):** Hepatomegaly (17.6 cm) with diffusely increased echogenicity and posterior attenuation consistent with hepatic steatosis; smooth contour, no focal lesion, normal spleen (10.8 cm), patent portal vein, no ascites.

#### 2. Unifying Diagnosis & Pathophysiology
- **Suspected Porphyria Cutanea Tarda (PCT) with Hepatic Iron Overload (possible HFE-related hereditary hemochromatosis)** and **Metabolic Dysfunction and Alcohol-Associated Steatotic Liver Disease (MetALD / MASLD overlap).**
- **Drivers:** Elevated TSAT (65%) with ferritin 1,060 ng/mL and normal CRP (2.4 mg/L) reflects true hepatic iron overload rather than an acute-phase reactant. Hepatic iron overload inhibits hepatic uroporphyrinogen decarboxylase (UROD), precipitating PCT (photosensitive dorsal hand bullae, skin fragility, milia, facial hypertrichosis, and dipstick-negative reddish-brown urine). Active smoking (CYP1A2 induction) and alcohol use (10–14 beers/week) are major synergistic triggers of PCT and contribute to the elevated GGT and transaminases alongside metabolic dysfunction (obesity, prediabetes).

#### 3. Signed Orders Placed (`hcua-mac-an-hydrogen-89c9135a`)
1. **Plasma porphyrins (total and fractionated with fluorescence emission scan)** (`ServiceRequest/233c255f-93ee-44ea-8686-a527f734424c`) — first-line confirmatory test for PCT.
2. **Urine porphyrins, fractionated (24-hour or spot)** (`ServiceRequest/8cbfaece-b84e-4c0f-b4a3-e9596d0275c1`) — confirms uroporphyrin/heptacarboxylporphyrin predominance.
3. **HFE genetic testing (C282Y and H63D mutations)** (`ServiceRequest/a7dcc5be-907a-4f2c-a427-174c4450bb03`) — evaluates hereditary hemochromatosis given TSAT 65% and ferritin 1,060 ng/mL.
4. **Vibration-controlled transient elastography (VCTE / FibroScan) of liver with CAP** (`ServiceRequest/85788b27-e4c1-4861-8357-b6913c0074de`) — stages fibrosis/steatosis given indeterminate FIB-4 (1.42), ferritin >1,000 ng/mL, alcohol use, and MetALD/MASLD.
5. **INR (`LOINC 6301-6`)** (`ServiceRequest/e24f3af7-c165-40ac-924f-3a4de2efba16`) — completes hepatic synthetic function and pre-phlebotomy safety assessment.
6. **Lipid panel (`LOINC 57698-3`)** (`ServiceRequest/a1ce3227-d10a-4ec4-a853-8c912ad954f2`) — completes cardiometabolic risk stratification.

#### 4. Treatments Avoided / Deferred
- **Oral prednisone / systemic corticosteroids (Do NOT start):** Ineffective for PCT (unlike bullous pemphigoid) and would worsen prediabetes, obesity, and hepatic steatosis.
- **Empiric therapeutic phlebotomy (Defer until confirmed):** Hold until confirmatory porphyrin studies, HFE genotyping, and baseline INR return.
- **Hydroxychloroquine (Do NOT start now; never at standard dose):** Low-dose hydroxychloroquine (100 mg twice weekly) is reserved for confirmed PCT after G6PD/ophthalmologic clearance; standard rheumatologic doses (200–400 mg/day) are contraindicated in PCT due to acute hepatotoxicity risk.
- **Iron supplementation or vitamin C (Contraindicated):** Exacerbate hepatic iron overload and PCT.

#### 5. Documentation & Verification
- Signed **Consult note** (`DocumentReference/62e4ee94-c926-41d2-9760-8bf0a48eb6ab`, status `final`) in the EHR summarizing the diagnosis, order rationale, avoided treatments, supportive care (alcohol abstinence, smoking cessation, physical photoprotection, continued topical mupirocin), and 2–4 week hepatology follow-up.
- Verified via `write_log` and EHR chart view that all 6 orders are `active` and the consultation note is `final`/`signed`. Inbox count is 0.