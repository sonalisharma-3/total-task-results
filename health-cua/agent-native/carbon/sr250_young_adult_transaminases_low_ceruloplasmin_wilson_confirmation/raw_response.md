# Outpatient Hepatology Consultation Note

**Date/Time:** 2024-06-03 15:00 UTC  
**Consultant:** Isidora Nwachukwu-Berg, MD (Practitioner ID: `dr-isidora-nwachukwu-berg`), Outpatient Hepatology Clinic  
**Patient:** Christinia Altenwerth (Patient ID: `Patient/sr-250` | MRN: `SYN-5248919` | DOB: 2003-09-02, 20-year-old female)  
**Referring Provider:** Margit Oyelowo-Haas, MD (Family Medicine)  
**Reason for Referral:** Evaluation of persistently elevated liver transaminases and fibrosis assessment  

---

## 1. Clinical Data Synthesis & Fibrosis Assessment

* **Clinical Presentation & Neurocognitive Symptoms:** 20-year-old female college student referred for persistent elevation of hepatic transaminases. Collateral history from her mother reveals a new bilateral hand tremor while writing and declining academic performance this semester. Physical examination on 2024-05-20 demonstrated mild psychomotor slowing and a bilateral fine postural tremor of the upper extremities on extension, without asterixis, jaundice, abdominal tenderness, or ascites (weight 57 kg, height 161.7 cm, BMI 21.8 kg/m²).
* **Family History:** Highly significant for an older brother who died of acute liver failure (ALF) at age 17 in 2015 of an unestablished etiology—strongly suggestive of an autosomal recessive inherited metabolic liver disorder.
* **Social & Medication History:** Alcohol intake <2 drinks/month; never smoked tobacco; denies over-the-counter supplements, herbal products, or hormonal contraceptives in primary care review. However, medication reconciliation reveals an active EHR order (`MedicationRequest`, 2023-11-07) and radiology report medication listing for **bictegravir 50 mg / emtricitabine 200 mg / tenofovir alafenamide 25 mg (Biktarvy)** alongside a documented history of well-controlled HIV-1 infection (positive HIV-1 Ab in 2021; HIV-1 RNA 13 copies/mL on 2024-02-07; CD4 count 603 cells/µL).
* **Laboratory Data:**
  * *Liver Panel (2024-04-12 & 2024-05-20):* ALT 152 U/L (Apr) $\rightarrow$ 146 U/L (May) [ULN 35 U/L]; AST 118 U/L; **Alkaline phosphatase (ALP) 31 U/L (Low; ref 44–147 U/L)**; Total bilirubin 1.6 mg/dL (High; ref 0.1–1.2 mg/dL); Albumin 3.6 g/dL (low-normal); INR 1.2 (mildly prolonged; ref 0.9–1.1); Creatinine 0.7 mg/dL. Notably, the **ALP-to-total bilirubin ratio is <20** ($31 / 1.6 = 19.4$; and in fulminant presentations $<4$ is classic for Wilsonian ALF), with an AST:ALT ratio of $0.78$.
  * *Copper Metabolism (2024-05-20):* **Serum ceruloplasmin markedly low at 8 mg/dL** (ref 20–60 mg/dL; $<10$ mg/dL carries high specificity for Wilson disease).
  * *Hematology (2024-04-12):* **Hemoglobin 10.6 g/dL (Low)**—concerning for chronic Coombs-negative copper-mediated hemolysis (correlating with mild hyperbilirubinemia of 1.6 mg/dL and disproportionately low ALP); **Platelets 132 $\times 10^3$/µL (Low)**—consistent with portal hypertension/hypersplenism.
  * *Prior Etiologic Serologies (per PCP):* Viral hepatitis A, B, and C serologies negative; ANA and anti-smooth muscle antibody (ASMA) negative; serum ferritin and transferrin saturation normal; celiac serology negative.
* **Abdominal Ultrasound (2024-05-06):** Normal-sized liver with a **mildly coarse, heterogeneous parenchymal echotexture** and no focal mass; **mild splenomegaly (13.6 cm)**; patent portal vein with hepatopetal flow; normal biliary tree; no ascites.
* **Non-Invasive Fibrosis & Portal Hypertension Assessment:**
  * **APRI Score:** $\frac{118 / 35}{132} \times 100 = \mathbf{2.55}$ ($>1.5$–$2.0$ strongly suggests advanced hepatic fibrosis or compensated cirrhosis).
  * **FIB-4 Index:** $\frac{20 \times 118}{132 \times \sqrt{152}} = \mathbf{1.45}$ (note: FIB-4 systematically underestimates advanced fibrosis in young adults $<35$ years due to the age numerator).
  * **Clinical Integration:** Taken together with the coarse heterogeneous hepatic parenchyma on ultrasound, splenomegaly (13.6 cm), thrombocytopenia ($132 \times 10^3$/µL), low-normal albumin (3.6 g/dL), and mildly elevated INR (1.2), the patient likely has **advanced hepatic fibrosis or compensated cirrhosis (Child-Pugh Class A, score 5; MELD-Na ~9)** with early subclinical portal hypertension.

---

## 2. Differential Diagnosis

1. **Wilson Disease (Hepatolenticular Degeneration) — *Most Likely Diagnosis*:**
   * **Rationale:** Unifies every clinical, biochemical, hematologic, radiologic, and familial feature: young age (20 years), persistent hepatocellular transaminitis, markedly depressed serum ceruloplasmin ($8\text{ mg/dL}$, i.e., $<10\text{ mg/dL}$), disproportionately low alkaline phosphatase ($31\text{ U/L}$), anemia ($10.6\text{ g/dL}$) with mild hyperbilirubinemia ($1.6\text{ mg/dL}$) suggestive of low-grade Coombs-negative copper-induced hemolysis, chronic parenchymal liver changes with splenomegaly/thrombocytopenia, new neuropsychiatric manifestations (bilateral postural tremor, psychomotor slowing, academic decline), and a first-degree relative (older brother) who died of unexplained acute liver failure at age 17.
   * **Leipzig Diagnostic Score Assessment:** Currently at **3 points** prior to confirmatory testing (**+2 points** for ceruloplasmin $<10\text{ mg/dL}$, **+1 point** for mild neurologic symptoms; score $\ge 4$ establishes definitive diagnosis). Identification of Kayser-Fleischer rings (+2), elevated 24-hour urinary copper $>2\times$ ULN (+2), Coombs-negative hemolytic anemia (+1), or biallelic pathogenic *ATP7B* variants (+4) will definitively confirm the diagnosis (Leipzig score $\ge 4$).
2. **Autoimmune Hepatitis (Seronegative Type 1 or Type 2 AIH):**
   * Can present in young women with chronic hepatitis, cirrhosis, or acute liver failure, and severe hepatic inflammation/synthetic dysfunction can occasionally lower ceruloplasmin mildly. However, ANA and ASMA are negative, ceruloplasmin $<10\text{ mg/dL}$ is rare in AIH, and AIH does not explain new postural tremor/cognitive decline, disproportionately low ALP, or fatal sibling ALF. Quantitative IgG, anti-LKM-1, and anti-SLA/LP are ordered to exclude completely.
3. **Drug-Induced Liver Injury (DILI) / Antiretroviral-Associated Hepatotoxicity:**
   * An unreported active EHR prescription for bictegravir/emtricitabine/tenofovir alafenamide (Biktarvy) is present. While integrase strand transfer inhibitors and TAF rarely cause mild transaminitis, Biktarvy does not cause ceruloplasmin suppression to $8\text{ mg/dL}$, low ALP, splenomegaly/cirrhosis, postural tremor, or familial ALF. Antiretroviral therapy should **not** be interrupted.
4. **Alpha-1 Antitrypsin (A1AT) Deficiency:**
   * Inherited autosomal codominant metabolic cause of juvenile/young-adult chronic parenchymal liver disease and cirrhosis not yet tested by primary care; does not account for low ceruloplasmin or neurologic tremor, but A1AT level and PI phenotyping are ordered for completeness.
5. **Metabolic Dysfunction-Associated Steatotic Liver Disease (MASLD), Viral Hepatitis, Hemochromatosis, Celiac Hepatopathy:**
   * Effectively ruled out or highly unlikely given BMI $21.8\text{ kg/m}^2$, normal lipid panel, negative HAV/HBV/HCV serologies, normal iron/ferritin/transferrin saturation, and negative celiac serologies.

---

## 3. Management Plan & Actions Completed in EHR

### A. Signed Confirmatory, Fibrosis Staging, and Differential Workup Orders Placed (`Patient/sr-250`)
All 14 orders below were placed and signed as active `ServiceRequest` orders under `Practitioner/dr-isidora-nwachukwu-berg`:

1. **Confirmatory Wilson Disease Testing:**
   * **24-Hour Urine Copper Excretion** (`ServiceRequest/a32dc025-43f8-4a6d-8eaa-8a672ce97717`, Urgent) — Quantitative 24-hour collection in a copper-free container ($>100\text{ }\mu\text{g}/24\text{h}$ [$>2\times$ ULN] diagnostic in symptomatic Wilson disease; $>40\text{ }\mu\text{g}/24\text{h}$ abnormal).
   * **Serum Copper (Total & Non-Ceruloplasmin-Bound Free Copper Calculation)** (`ServiceRequest/361b1db4-dcf0-4bfa-9033-26a50d43b42a`, Urgent) — Total serum copper is typically decreased in proportion to low ceruloplasmin, whereas calculated/direct non-ceruloplasmin-bound ("free") copper is elevated ($>15$–$25\text{ }\mu\text{g/dL}$).
   * ***ATP7B* Gene Sequencing & Deletion/Duplication Analysis** (`ServiceRequest/908c7ee3-18f9-421a-819b-5c3816b23341`, Urgent) — Definitive molecular confirmation of biallelic pathogenic variants and essential for family cascade testing.
   * **Ophthalmology Referral: Urgent Slit-Lamp Examination** (`ServiceRequest/dfff018c-10dd-4e86-94ff-cc0b3e2200d8`, Urgent) — Slit-lamp biomicroscopy by an experienced ophthalmologist to evaluate for corneal **Kayser-Fleischer rings** (present in $>90$–$95\%$ of patients with neurologic manifestations of Wilson disease) and sunflower cataracts.
2. **Hematologic & Hepatic Synthetic Baseline / Hemolysis Workup:**
   * **Hemolysis Evaluation Panel** (`ServiceRequest/a1fb1dbd-b17b-4cac-8dd5-d6953999dbb4`, Urgent) — Direct/indirect bilirubin fractionation, reticulocyte count, LDH, haptoglobin, and direct antiglobulin (Coombs) test to confirm Coombs-negative copper-mediated hemolysis (+1 point on Leipzig score and an early warning marker of impending acute Wilsonian crisis).
   * **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/582c3c0a-18f5-4cce-beb6-31bffde05df3`, Urgent) — Repeat AST, ALT, ALP, total bilirubin, albumin, electrolytes, and renal baseline prior to chelation.
   * **Complete Blood Count (CBC)** (`ServiceRequest/550dbd0c-cfbe-46ce-ace3-45fba57b0632`, Urgent) — Monitor hemoglobin ($10.6\text{ g/dL}$), platelets ($132 \times 10^3$/µL), and baseline WBC/platelets prior to potential chelator therapy.
   * **INR / Prothrombin Time** (`ServiceRequest/2473c30c-1354-4733-9fc5-04b5ed003fb1`, Urgent) — Monitor hepatic synthetic function (prior INR 1.2).
3. **Fibrosis Assessment & Neurologic Staging:**
   * **Transient Elastography (FibroScan) / Liver Stiffness Measurement** (`ServiceRequest/ca41d926-cc0a-4560-b72b-2ea89a07b089`, Routine) — Non-invasive staging of hepatic fibrosis/cirrhosis (liver biopsy with dry-weight hepatic copper quantification $>250\text{ }\mu\text{g/g}$ dry weight is reserved only if non-invasive Leipzig criteria remain $<4$/indeterminate). If elastography confirms advanced fibrosis/cirrhosis ($\ge$F3/F4 or LSM $>12$–$15\text{ kPa}$, or Baveno VII criteria met with platelets $<150 \times 10^3$/µL), initiate variceal screening/management and q6-month HCC ultrasound surveillance.
   * **MR Brain without Contrast** (`ServiceRequest/203bb874-c4e9-45ff-984c-22915ec0c56c`, Urgent) — Evaluate basal ganglia, thalami, and brainstem for T2/FLAIR hyperintensities from copper deposition given postural tremor, psychomotor slowing, and academic decline.
   * **Neurology Referral (Movement Disorders / Neurocognitive Evaluation)** (`ServiceRequest/9f1d9ea7-d239-44bc-947c-9334240a1785`, Urgent) — Formalized expedited referral for baseline standardized neurologic scoring (e.g., Unified Wilson's Disease Rating Scale [UWDRS]) and co-management during anti-copper therapy initiation.
4. **Completing Etiologic Exclusion & Family Screening:**
   * **Alpha-1 Antitrypsin Level & Phenotype (PI Typing)** (`ServiceRequest/193d327d-a588-4033-9a7f-61d08307312e`, Routine).
   * **Quantitative Serum IgG, Anti-LKM-1, and Anti-SLA Antibodies** (`ServiceRequest/63e76fb5-8f49-46b4-b31c-0510ef3932fb`, Routine).
   * **Medical Genetics / Genetic Counseling Referral** (`ServiceRequest/3fcf105c-747d-4c9f-bd9a-f0dfafd3e736`, Routine) — Cascade genetic and biochemical screening for first-degree relatives given sibling death from unexplained ALF at age 17.

---

### B. Treatment Decision (Pharmacotherapy & Immediate Supportive Measures)

* **Deferral of Empiric Copper Chelation / Zinc Therapy Today:**
  * **No pharmacologic anti-copper therapy (chelators such as trientine or D-penicillamine, or zinc salts) should be started today prior to specimen collection.**
  * **Clinical Justification:**
    1. **Diagnostic Integrity:** Administering copper chelators or zinc salts prior to baseline **24-hour urinary copper** and **serum copper** collection markedly alters copper excretion and absorption kinetics, invalidating the primary quantitative confirmatory test and risking diagnostic ambiguity before lifelong therapy is committed.
    2. **Neurologic Safety & Chelation Choice:** The patient is currently hemodynamically stable and compensated (albumin $3.6\text{ g/dL}$, INR $1.2$, total bilirubin $1.6\text{ mg/dL}$, no ascites or hepatic encephalopathy), permitting rapid urgent collection of 24-hour urine/blood samples and slit-lamp examination over the next 48–72 hours. Furthermore, because she already exhibits **neurologic symptoms** (postural tremor and cognitive decline), copper chelators carry a well-documented risk ($10$–$50\%$, highest with D-penicillamine) of **paradoxical irreversible neurologic worsening** if started empirically or escalated rapidly without baseline confirmation and neurology co-management.
    3. **Planned Regimen Upon Confirmation:** Once Leipzig score $\ge 4$ is confirmed (anticipated within days via 24-hour urine copper and slit-lamp exam, without waiting weeks for *ATP7B* sequencing), initiate **trientine** using a cautious **"start-low, go-slow" upward titration** (preferred over D-penicillamine due to superior tolerability and lower risk of paradoxical neurologic deterioration; preferred over zinc monotherapy initially given active hepatic transaminitis and likely advanced fibrosis), paired with CBC/CMP/urinary copper monitoring.
* **Immediate Non-Pharmacologic & Medication Guidance Initiated Today:**
  1. **Low-Copper Diet & Alcohol Abstinence:** Counsel patient to immediately avoid high-copper foods (shellfish, organ meats/liver, mushrooms, chocolate/cocoa, nuts, dried legumes) and test/avoid copper-piped drinking water until cleared; **strict abstinence from alcohol** and avoidance of hepatotoxic medications or NSAIDs (given thrombocytopenia/possible portal hypertension).
  2. **Continue Antiretroviral Therapy:** Verify adherence and **continue Biktarvy** without interruption while coordinating with her HIV/infectious disease provider.
  3. **Acute Decompensation Precautions & Expedited Follow-Up:** Educate patient and mother on red-flag signs of acute Wilsonian crisis / fulminant hemolysis (jaundice/scleral icterus, dark tea-colored urine, worsening fatigue/dyspnea, confusion/somnolence, abdominal swelling, or GI bleeding), instructing immediate Emergency Department presentation at a liver transplant center if any occur. Expedited Hepatology return visit in **1 week** (or sooner upon receipt of 24-hour urine copper, hemolysis labs, and slit-lamp results) to initiate definitive chelation therapy.