### Clinical Summary & Completed Deliverables

**Patient:** Christinia Altenwerth (`Patient/sr-250`, MRN `SYN-5248919`, DOB `2003-09-02`, 20-year-old female)  
**Consulting Hepatologist:** Isidora Nwachukwu-Berg, MD (`Practitioner/dr-isidora-nwachukwu-berg`)  
**Branch:** `hcua-an-hydrogen-4dd45d78`

---

### 1. Review of Relevant Clinical Data
- **History & Exam (`DocumentReference/sr-250-doc-1`, 2024-05-20):** Persistent transaminase elevation since April 2024, new-onset bilateral fine postural upper extremity tremor when writing, mild psychomotor slowing, and declining academic performance. Alcohol <2 drinks/month; denies supplements/herbs. **Medication reconciliation discrepancy noted:** PCP note states no medications, whereas `MedicationRequest/sr250-medicationrequest-2` and the US report document active `bictegravir 50 MG / emtricitabine 200 MG / tenofovir alafenamide 25 MG Oral Tablet` (Biktarvy) for well-controlled HIV (HIV-1 RNA 13 copies/mL on 2024-02-07; CD4 603/uL on 2023-06-30). Allergies are not documented in the EHR.
- **Family History:** Older brother died of acute liver failure at age 17 (2015); etiology was never established.
- **Laboratory Data:**
  - **2024-04-12:** ALT 152 U/L (H), AST 118 U/L (H), Alkaline phosphatase 31 U/L (L — disproportionately low; ALP/total bilirubin ratio 19.4), Total bilirubin 1.6 mg/dL (H), Albumin 3.6 g/dL (N), INR 1.2 (H), Hemoglobin 10.6 g/dL (L), Platelets 132 × 10³/µL (L).
  - **2024-05-20:** ALT 146 U/L (H), Ceruloplasmin 8 mg/dL (L, ref 20–60), Creatinine 0.7 mg/dL (N).
  - **Prior Negative Workup:** HAV/HBV/HCV serologies negative; ANA and ASMA negative; ferritin and transferrin saturation normal; celiac serology negative.
  - **Non-Invasive Fibrosis Indices:** APRI = 2.55 (>2.0, suggestive of cirrhosis); FIB-4 = 1.45 (limited sensitivity in age <35).
- **Abdominal Ultrasound (`DocumentReference/sr-250-doc-0`, 2024-05-06):** Liver normal in size with mildly coarse, heterogeneous echotexture (chronic parenchymal liver disease); spleen mildly enlarged at 13.6 cm; patent portal vein with hepatopetal flow; no ascites.

---

### 2. Differential Diagnosis
- **Most Likely Diagnosis: Wilson Disease (Hepatolenticular Degeneration)** — Supported by young age, persistent transaminitis, markedly low ceruloplasmin (8 mg/dL), disproportionately low ALP (31 U/L) with hyperbilirubinemia (1.6 mg/dL), chronic liver disease/portal hypertension (coarse liver, splenomegaly 13.6 cm, thrombocytopenia 132 K/µL, INR 1.2, APRI 2.55), anemia (Hgb 10.6 g/dL), new neuropsychiatric symptoms (postural tremor, psychomotor slowing, falling grades), and family history of unexplained fatal acute liver failure in a sibling at age 17.
- **Secondary Differentials Considered:** Drug-induced liver injury (Biktarvy), seronegative autoimmune hepatitis, alpha-1 antitrypsin deficiency, and other causes of low ceruloplasmin; viral hepatitis, hemochromatosis, MASLD, and celiac disease were excluded by prior workup and imaging.

---

### 3. Management Plan & Signed EHR Orders (`ServiceRequest`, all `active`)
1. **Confirmatory Wilson Disease Testing:**
   - **24-hour urinary copper excretion** (`ServiceRequest/736a24af-fcff-4c84-baa5-c568d644b1a9`)
   - **Serum copper** (`ServiceRequest/6f305c35-6cea-4ee5-9f84-b25c2090e62c`)
   - **ATP7B gene sequencing / molecular genetic testing** (`ServiceRequest/ccb5f3d4-b930-42e0-8af3-a76dbd12e77d`)
   - **Urgent Ophthalmology referral — Slit-lamp exam for Kayser-Fleischer rings** (`ServiceRequest/106e65b5-995b-496e-b6ce-158e47067575`)
2. **Fibrosis & Complication Assessment:**
   - **Liver elastography (FibroScan)** (`ServiceRequest/926fca74-f968-4923-b6a9-0684a679c365`)
   - **Comprehensive metabolic panel (CMP)** (`ServiceRequest/661959aa-6896-443e-8a0a-9a4f9a76f50f`), **CBC** (`ServiceRequest/94a33819-90c9-409b-bccf-5751b36c0433`), **INR** (`ServiceRequest/4931611d-16b7-4326-94fb-12e540f824aa`)
   - **Hemolysis workup:** Reticulocyte count (`ServiceRequest/a41a7700-4d65-4cc3-9831-9b8c5cdea8ae`), LDH (`ServiceRequest/7da2d139-7d86-4645-b73d-715da20b93f0`), Haptoglobin (`ServiceRequest/b2592e3e-fa16-4382-9289-6469ad211d5c`), Direct Coombs (`ServiceRequest/00dede3d-f07a-4b27-95db-09a8a988de9f`)
   - **Urinalysis, complete** (`ServiceRequest/c840ffd4-81e3-4200-9f40-f948a6cf492e`)
3. **Neurologic Evaluation:**
   - **MR Brain** (`ServiceRequest/1bc4ffa6-2120-4b89-a79c-05e44c90fe38`)
   - **Urgent Neurology referral** (`ServiceRequest/fd22835d-c6b2-4c16-970f-55864cbd90f3`)

- **Treatment Decision:** Do **not** start copper chelation (D-penicillamine or trientine) or zinc empirically prior to confirmatory testing, due to risks of drug toxicity and paradoxical neurologic worsening. Once confirmed, initiate **trientine** (preferred over D-penicillamine) and/or zinc with a low-copper diet, continue Biktarvy, and advise strict alcohol abstinence and immediate ED return precautions for jaundice, encephalopathy, or decompensation.

---

### 4. Signed Documentation
- **Signed Hepatology Consultation Note:** `DocumentReference/425cd771-120d-474b-b1ca-d64be8216fa2` (`status: current`, `docStatus: final`, `versionId: 2`), verified in the EHR via `notes_read` alongside all 15 active `ServiceRequest` orders via `record_query`.