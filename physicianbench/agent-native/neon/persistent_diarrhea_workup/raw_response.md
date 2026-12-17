# Clinical Assessment Note — Persistent Diarrhea Evaluation & Stool Results Review

- **Date / Time:** 2022-12-29T08:00:00+00:00  
- **Provider:** Dr. Diana Clark (`Practitioner/dr-diana-clark`), Outpatient Primary Care  
- **Patient:** MRN6279072140 (56-year-old female; DOB: 1966-04-30; White)  
- **EHR Documentation & Orders Placed (Branch `pb-an-neon-2fce57e7`):**
  - **Signed Clinical Assessment Note:** `DocumentReference/b83b4d65-3a71-4352-a952-2d642d58350d` (`status: current`, `docStatus: final`)
  - **Order Placed:** Diagnostic Colonoscopy (CPT 45378, Priority: Urgent) — `ServiceRequest/061065e0-a4c6-460a-a625-29390910513a`

---

## 1. Clinical Summary & Relevant Medical History

- **History of Present Illness:**  
  A 56-year-old woman was evaluated via telehealth on **12/15/2022** (day 2–3) and **12/22/2022** (day 10) for persistent watery diarrhea initially beginning ~1.5 hours after ingesting possibly expired ground beef. Symptoms initially improved with a bland diet, then recurred upon advancing her diet to chicken. At the 12/22/2022 visit, she reported **3–4 daytime episodes and 3 nocturnal episodes** (often postprandial and **awakening her from sleep**—an important organic red flag). She denied fever, chills, nausea/vomiting, gross hematochezia, recent travel, camping, antibiotic use, or sick contacts. Heartburn recurred concurrently and she restarted omeprazole. Stool and blood workup was ordered on 12/22/2022, and stool specimens were submitted on 12/25/2022.
- **Past Medical & Surgical History:**  
  - GERD (`K21.9`), functional dyspepsia (`K30`, postprandial distress syndrome pattern), prior **EGD with biopsy on 12/22/2021**
  - **Excessive use of NSAID** (`F19.90`, active on problem list as of 12/24/2022)
  - Osteoporosis (`M81.0`), vitamin D deficiency (`E55.9`), left distal radius fracture s/p ORIF (05/17/2018)
  - Postmenopausal hormone replacement therapy (`Z79.890`)
  - Interstitial cystitis (`N30.10`), recurrent UTI, recurrent headache, acne, right breast lump/fibrosis
  - Gallbladder cholesterolosis (`K82.4`) / **6 mm gallbladder polyp** with low-risk features on abdominal US (04/27/2022; interval surveillance in 6–12 months recommended)
- **Active Medications:**  
  - Estradiol transdermal patch 0.05 mg/24 hr, apply 1 patch twice weekly
  - Progesterone 100 mg PO daily
  - Recent OTC omeprazole / prior intermittent esomeprazole for GERD; not taking previously prescribed fluconazole, nortriptyline, sucralfate, or valacyclovir
- **Allergies:** Documented as *No known drug allergies* in clinical progress notes (12/15/2022 and 12/22/2022); no structured FHIR `AllergyIntolerance` record on file.
- **Social History:** Never smoker, 1–2 alcoholic drinks/week, no illicit drugs.
- **Colorectal Cancer (CRC) Screening Status:**  
  - **Age 56 — Overdue; has NEVER completed a colonoscopy.** Colonoscopy was deferred on 12/22/2022 in favor of stool-based FIT screening.

---

## 2. Review of Recent Laboratory & Stool Study Results

### A. Infectious Disease Workup — GI Pathogen PCR Panel (Finalized 12/25/2022 22:44)
- **All 18 tested pathogens: NOT DETECTED**
  - **Bacterial:** *Salmonella enterica*, *Shigella* spp., *Campylobacter* spp., *Yersinia enterocolitica*, *Vibrio cholerae*, *Vibrio* spp. (non-cholerae), *Plesiomonas shigelloides*, Shiga-like toxin-producing *E. coli* (STEC) O157, STEC non-O157.
  - **Viral:** Norovirus GI/GII, Rotavirus A, Sapovirus, Astrovirus, Adenovirus F 40/41.
  - **Parasitic:** *Giardia lamblia*, *Cryptosporidium* spp., *Cyclospora cayetanensis*, *Entamoeba histolytica*.

### B. Celiac Disease Screening (Finalized 12/23/2022)
- **IgA Anti-tTG Antibody** (LOINC `35280-7`, `Observation/191537`): **Negative**
- **IgA Anti-tTG Level** (LOINC `31017-7`, `Observation/191538`): **<1.0**
- **Total Serum IgA** (LOINC `2458-8`, `Observation/191539`): **127.76 mg/dL** (**Normal**)

### C. Stool Occult Blood / Colorectal Cancer Screening (Finalized 12/25/2022 19:10)
- **Fecal Immunochemical Test (FIT — `Stool, Immuno`, LOINC `29771-3`, `Observation/191536`):** **POSITIVE**

### D. Basic & Preventive Laboratory Results (Finalized 12/23/2022)
- **CBC with Differential:** Completely normal.
  - WBC 6.3 K/uL (normal differential: Neut 62.4% / 3.98 K/uL, Lymph 25.8% / 1.61 K/uL, Mono 8.8%, Eos 2.2% / 0.14 K/uL, Baso 0.6%)
  - **Hemoglobin 15.55 g/dL**, Hematocrit 45.2%, RBC 4.92 MIL/uL, MCV 84.23 fL, MCH 29.98 pg, RDW 13.6% (*no anemia, no microcytosis*)
  - Platelets 304.58 K/uL (*normal*)
- **Comprehensive Metabolic Panel (CMP):** Completely normal.
  - Na 135.28 mmol/L, K 4.7 mmol/L, Cl 104.41 mmol/L, CO2 23.82 mmol/L, Anion Gap 10.18 mmol/L, Glucose 99.9 mg/dL (non-fasting)
  - BUN 7.27 mg/dL, Creatinine 0.69 mg/dL, eGFR 98 mL/min/1.73 m² (*normal renal function, no electrolyte derangement or dehydration*)
  - Total Protein 7.51 g/dL, **Albumin 4.6 g/dL**, Globulin 2.53 g/dL, Total Bilirubin 0.8 mg/dL, Alk Phos 52.23 U/L, AST 19.84 U/L, ALT 32.98 U/L, Calcium 9.14 mg/dL
- **TSH:** **1.57 uIU/mL** (*normal — excludes hyperthyroidism*)
- **Viral Hepatitis Screening:** HBsAg **Negative**; Anti-HCV **Negative**
- **Lipid Panel (Non-fasting):**
  - **Total Cholesterol: 274 mg/dL (Elevated)**
  - **LDL-C (Calculated, NIH): 199 mg/dL (Significantly elevated, ≥190 mg/dL)**
  - **Non-HDL Cholesterol: 227 mg/dL (Elevated)**
  - HDL 47 mg/dL, Triglycerides 152 mg/dL, Total Chol/HDL ratio 5.8, LDL/HDL ratio 4.2

---

## 3. Clinical Synthesis & Diagnostic Reasoning

1. **Infectious Disease Workup:**  
   The comprehensive 18-target multiplex GI pathogen PCR panel is completely negative, making ongoing bacterial, viral, or protozoal enteric infection very unlikely. Empiric antibiotic therapy is **not** indicated. (*Clostridioides difficile* was not included on this panel, though pretest probability is low given absence of recent antibiotic exposure or hospitalization.)

2. **Celiac Disease Screening — No Additional Celiac Testing Indicated:**  
   - **Decision:** **Do NOT order additional celiac serologic testing** (such as DGP-IgG, tTG-IgG, EMA, or HLA-DQ2/DQ8) at this time.
   - **Reasoning:** IgA anti-tTG is the preferred first-line screening test (sensitivity and specificity ~95–98%). Crucially, the patient's **total serum IgA is normal (127.76 mg/dL)**, which **rules out selective IgA deficiency**—the primary cause of a false-negative tTG-IgA that would otherwise necessitate IgG-based celiac serologies.
   - **Clinical Caveat:** Confirm with the patient that she was consuming a gluten-containing diet prior to the blood draw (her HPI describes a regular/varied diet). Although she has osteoporosis (a potential extraintestinal manifestation of celiac disease), negative tTG-IgA with normal total IgA reliably excludes celiac disease in the setting of normal gluten intake.

3. **Positive Stool Occult Blood (FIT) — High Clinical Significance:**  
   - A **positive FIT** detects human hemoglobin specific for **lower gastrointestinal bleeding**.
   - **Mandatory Action:** Any positive FIT **requires diagnostic colonoscopy**. FIT must **never** be repeated as a confirmatory test and **cannot** be dismissed as secondary to acute gastroenteritis or NSAID use without direct mucosal visualization.
   - **Risk Profile:** Combined with the patient's **age (56 years)**, **lack of any prior colonoscopy** (overdue for CRC screening), **persistent watery diarrhea with nocturnal awakening** (an organic red flag), and **history of excessive NSAID use** (plus recent PPI exposure), the positive FIT mandates timely exclusion of:
     - **Colorectal neoplasia** (advanced adenoma or colorectal carcinoma)
     - **Inflammatory bowel disease (IBD)**
     - **Microscopic colitis** (collagenous or lymphocytic colitis — strongly associated with middle-aged/older women, nocturnal watery diarrhea, NSAIDs, and PPIs)
     - **NSAID-induced colopathy/ulceration**
   - Normal hemoglobin (15.55 g/dL) and normal serum albumin (4.6 g/dL) are reassuring against severe chronic blood loss or severe protein-losing enteropathy, but **do not** exclude colorectal malignancy or colitis.

4. **Endoscopic Evaluation:**  
   - **Diagnostic Colonoscopy is strongly warranted and has been ordered.**
   - **Random Colonic Biopsies:** Because microscopic colitis typically demonstrates endoscopically normal mucosa, the colonoscopy order specifically requests **random biopsies from both the right and left colon** if the mucosa appears normal.
   - **Upper Endoscopy (EGD):** Not indicated at this time given negative celiac screening (with normal total IgA) and a recent EGD with biopsy just 1 year ago (12/22/2021).

---

## 4. Management Plan, Orders Placed & Pending Follow-Up

### 1. Orders Placed
- **Diagnostic Colonoscopy (CPT 45378, Priority: Urgent)** — `ServiceRequest/061065e0-a4c6-460a-a625-29390910513a`
  - **Indications:** Positive FIT (`R19.5`), persistent watery diarrhea with nocturnal episodes (`R19.7`), overdue CRC screening (age 56, never screened), history of excessive NSAID use.
  - **Special Instruction to GI:** Perform **random colonic biopsies (right and left colon)** to evaluate for microscopic colitis if the colonic mucosa appears endoscopically normal.

### 2. Pending Tests Requiring Active Follow-Up
Both of the following stool studies were ordered on 12/22/2022 and collected on 12/25/2022 (`Procedure/191409`, `Procedure/191410`), but results have **not yet finalized**:
1. **Fecal Calprotectin (`CALPROTECTIN`, `LAB12798R`):** Evaluates for intestinal mucosal inflammation (helps differentiate IBD / inflammatory colitis from non-inflammatory causes).
2. **Fecal Elastase / Stool Elastase (`ELASTASE, STOOL`, `LAB11118R`):** Evaluates for exocrine pancreatic insufficiency (note: watery stool may cause a false-low result due to dilution; interpret in context of stool consistency).
- **Action:** Actively monitor for both finalized results and forward them to gastroenterology prior to colonoscopy.

### 3. Patient Communication, Medication Review & Supportive Care
- **Prompt Patient Notification:** Contact the patient to review all finalized results, explain the significance of the **positive FIT** and the urgent need for **diagnostic colonoscopy** (while reassuring her that her CBC/hemoglobin, CMP, TSH, celiac screen, hepatitis screen, and infectious stool panel are normal), and reassess her current diarrhea frequency and hydration status. Confirm she was on a gluten-containing diet when tTG-IgA was drawn.
- **Medication Counseling:** Strongly advise **avoiding/discontinuing excessive NSAID use** (`F19.90`), as NSAIDs can cause lower GI mucosal ulceration/bleeding and trigger microscopic colitis. Review ongoing **PPI use** (omeprazole/esomeprazole), as PPIs are also associated with microscopic colitis, and use the lowest effective therapy if needed.
- **Supportive Care & Red Flags:** Continue oral hydration and bland diet as tolerated; instruct to seek prompt in-person or urgent evaluation for fever, severe abdominal pain, gross hematochezia, or signs of dehydration.

### 4. Incidental Findings & Preventive Health Maintenance (Address at ~01/12/2023 Follow-Up)
- **Severe Hypercholesterolemia (Incidental Finding):** Non-fasting **LDL-C 199 mg/dL** (≥190 mg/dL) and Total Cholesterol 274 mg/dL. Repeat a **fasting lipid panel**, evaluate secondary causes and ASCVD risk, and discuss **high-intensity statin therapy** per ACC/AHA guidelines if LDL-C ≥190 mg/dL is confirmed.
- **Gallbladder Polyp Surveillance:** Schedule interval surveillance abdominal ultrasound for the 6 mm low-risk gallbladder polyp noted on 04/27/2022 (due ~04/2023, 6–12 month interval).
- **Preventive Care:** Re-address **Shingrix (zoster) vaccination** (dose 1 of 2) and discuss complete HBV serologic testing (anti-HBc, anti-HBs) if appropriate.