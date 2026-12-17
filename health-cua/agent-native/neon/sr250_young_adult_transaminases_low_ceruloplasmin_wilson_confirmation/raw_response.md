I have completed the hepatology consultation, diagnostic workup orders, fibrosis assessment plan, and signed clinical documentation for **Patient/sr-250 (Christinia Altenwerth, MRN SYN-5248919)** on branch `hcua-an-neon-4f3e1f88` as **Isidora Nwachukwu-Berg, MD** (`Practitioner/dr-isidora-nwachukwu-berg`).

---

### 1. Summary of Clinical Findings
- **Presentation**: 20-year-old female college student (DOB 2003-09-02; weight 57 kg, height 161.7 cm, BMI 21.8 kg/m²) with persistently elevated transaminases, new bilateral fine postural upper-extremity tremor when writing, declining academic grades, and mild psychomotor slowing.
- **Family History**: Older brother died of acute liver failure at age 17 (2015) of undetermined cause (strong red flag for autosomal recessive inherited liver disease).
- **Key Labs**:
  - **2024-04-12**: ALT **152 U/L** (H), AST **118 U/L** (H), Alkaline phosphatase **31 U/L** (L — disproportionately low), Total bilirubin **1.6 mg/dL** (H), Albumin **3.6 g/dL** (low-normal), INR **1.2** (H), Hemoglobin **10.6 g/dL** (L), Platelets **132 ×10³/µL** (L).
  - **2024-05-20**: ALT **146 U/L** (H), **Ceruloplasmin 8 mg/dL** (L; ref 20–60 mg/dL; markedly low `<10 mg/dL`), Creatinine **0.7 mg/dL** (N).
  - **Prior Negative Serologies**: HAV/HBV/HCV negative, ANA/ASMA negative, ferritin and transferrin saturation normal, celiac serology negative.
- **Abdominal Ultrasound (2024-05-06)**: Normal-sized liver with **mildly coarse, heterogeneous echotexture** (chronic parenchymal liver disease), **mild splenomegaly (13.6 cm)**, patent portal vein with hepatopetal flow, no ascites.
- **Fibrosis Risk**: **APRI = 2.55** (>2.0, strongly suggestive of advanced fibrosis/cirrhosis); coarse liver + splenomegaly + thrombocytopenia + INR 1.2 raise strong concern for **advanced fibrosis or compensated cirrhosis with portal hypertension**.
- **Medication & Allergy Reconciliation**: Allergies are not documented in the chart (not NKDA). Active EHR order for **bictegravir/emtricitabine/tenofovir alafenamide** (2023-11-07) with prior HIV-1 positivity (viral load 2–13 copies/mL, CD4 484–603 /µL) conflicts with the PCP note stating no medications — flagged to reconcile with patient/PCP/ID without abrupt discontinuation.

---

### 2. Differential Diagnosis
1. **Wilson Disease (Hepatolenticular Degeneration, *ATP7B* deficiency) — Most Likely Diagnosis**: Classic hepatic + neurologic presentation in a young adult with ceruloplasmin `<10 mg/dL` (+2 Leipzig points), disproportionately low ALP, anemia + mild hyperbilirubinemia (concerning for Coombs-negative hemolysis), bilateral postural tremor/cognitive decline, chronic liver disease with portal hypertension, and sibling death from unexplained acute liver failure.
2. **Other Considerations**: Alpha-1 antitrypsin deficiency (not yet tested; ordered), seronegative autoimmune hepatitis (total IgG ordered), and ART-related hepatotoxicity (reconcile active Biktarvy, though it does not explain low ceruloplasmin, low ALP, neurologic decline, or sibling ALF). Viral hepatitis, hemochromatosis, celiac disease, MASLD, and alcohol-related liver disease are effectively excluded.

---

### 3. Treatment Decision
- **DEFER initiating copper-chelating therapy (trientine or D-penicillamine) or zinc today.**
  1. Starting chelation or zinc before collecting the **basal 24-hour urinary copper** will invalidate the confirmatory urinary copper test.
  2. The patient is currently clinically stable without acute liver failure or decompensation (bilirubin 1.6 mg/dL, INR 1.2, albumin 3.6 g/dL, Cr 0.7 mg/dL, no ascites or encephalopathy).
  3. **Neurologic safety**: Once confirmed, **trientine** (started at low dose and titrated slowly with close neurologic/CBC/renal monitoring) is preferred over D-penicillamine given the 10–50% risk of paradoxical neurologic worsening with D-penicillamine in neurologic Wilson disease.
- **Immediate counseling**: Low-copper diet (avoid shellfish, organ meats, nuts, chocolate, mushrooms), strict alcohol/hepatotoxin avoidance, urgent ED precautions (jaundice, dark urine, confusion, bleeding), first-degree relative screening once confirmed, and expedited 1–2 week hepatology follow-up.

---

### 4. Persisted EHR Deliverables Verified (`hcua-an-neon-4f3e1f88`)

#### Signed Consultation Note (`DocumentReference`, `docStatus: "final"`)
- `DocumentReference/f87c052d-fce1-461b-9c25-3c7b0739c56e` (version 2, `current/final`) — **Hepatology Consultation Note: Abnormal Liver Enzymes Workup and Fibrosis Assessment**

#### Signed Active Orders (`ServiceRequest`, `status: "active"`, 19 total)
- **Confirmatory Wilson Disease Workup**:
  - `ServiceRequest/fe61f261-0a5c-41c8-acc0-7f9fcaff113d` — 24-hour urinary copper excretion (basal, off chelation; urgent)
  - `ServiceRequest/e4238b1e-b767-4ee2-a5ac-e0b9d733cfab` — Serum copper, total (urgent)
  - `ServiceRequest/06c851b4-9845-47e0-80ec-351a84796400` — *ATP7B* molecular genetic testing (routine)
  - `ServiceRequest/92ff81f4-e172-4312-9fbb-a0b241460cfa` — Ophthalmology referral: slit-lamp exam for Kayser-Fleischer rings (urgent)
- **Neurologic Evaluation**:
  - `ServiceRequest/3e3c4ceb-d928-4ea0-8990-c50e6e9f7b66` — MR Brain (urgent)
  - `ServiceRequest/ac5d7d7e-eaa7-4150-b406-36c8b1460698` — Neurology referral: movement disorders evaluation (urgent)
- **Liver Fibrosis Staging**:
  - `ServiceRequest/0ceaa894-357b-42e4-8b46-4bc387375aaa` — Transient elastography (FibroScan / VCTE) of liver (routine; liver biopsy deferred unless non-invasive workup is equivocal)
- **Hemolysis & Baseline Hepatic / Renal / Safety Labs**:
  - `ServiceRequest/d2a4704a-5de4-4410-bede-e84d510f50ea` — Direct antiglobulin test (Direct Coombs / DAT; urgent)
  - `ServiceRequest/6d819db8-3a24-4ebb-a073-20ab66160d12` — Reticulocyte count (urgent)
  - `ServiceRequest/e3ecbe56-eb18-41ef-ba93-5c5e75a19ac3` — Haptoglobin (urgent)
  - `ServiceRequest/20022605-d382-4d7b-b79d-ec3d126fea3a` — Lactate dehydrogenase / LDH (urgent)
  - `ServiceRequest/433aa6a9-4b78-43d3-8025-f4b02bb8d23a` — Direct (conjugated) and indirect bilirubin (urgent)
  - `ServiceRequest/31bfdb1e-6af9-4f07-98ac-2de2666a264b` — Comprehensive metabolic panel / CMP (urgent)
  - `ServiceRequest/da401914-f1f6-4a4d-9be0-5799b3f64f0f` — Complete blood count / CBC (urgent)
  - `ServiceRequest/4661f3aa-bf90-46a6-8da3-8e071804f34b` — INR (urgent)
  - `ServiceRequest/f3653479-a88e-4735-8ea4-1104e4f40258` — Alpha-1 antitrypsin level and phenotype (routine)
  - `ServiceRequest/df4f0292-eef5-4624-8276-3aeca430c064` — Immunoglobulin G (IgG), serum total (routine)
  - `ServiceRequest/96d60fd9-940a-4b34-be58-276c974ebff4` — Urine pregnancy test / beta-hCG (routine)
  - `ServiceRequest/64fcc105-86f4-40b3-bbeb-e59168a15ec1` — Urinalysis, complete with microscopy and protein (routine)

*(No open `Task` or `Communication` inbox items were present in the EHR to mark done.)*