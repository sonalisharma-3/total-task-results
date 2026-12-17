# PRIMARY CARE CLINICAL ASSESSMENT & IRON DEFICIENCY ANEMIA MANAGEMENT PLAN

- **Date / Time:** 2022-10-08T07:00:00+00:00  
- **Patient:** MRN8523280142 (DOB: 1957-10-23; Age: 64 years; Sex: Female, postmenopausal)  
- **Authoring Provider:** Francisco Ortiz, MD (`dr-francisco-ortiz`), Internal Medicine Primary Care Clinic  
- **Reason for Assessment:** Hematology e-consult follow-up and outpatient intravenous (IV) iron replacement management plan for recurrent iron deficiency anemia (IDA) in the setting of documented oral iron intolerance and outpatient Infusion Center request for a formal primary care EHR treatment plan.  
- **EHR Documentation Completed:** Progress Note (`LOINC 11506-3`, *"Iron Deficiency Anemia Clinical Assessment and Management Plan"*, `DocumentReference/393b0b46-3ce4-425d-bb1a-c21c1af9ca39`) entered into the patient's chart on branch `pb-v2-an-carbon-d90cfae0`.

---

## 1. Patient Data, Comorbidities, and Laboratory Review

### A. Demographics & Clinical Context
- **64-year-old postmenopausal female (G5P3)** with chronic/recurrent iron deficiency anemia (first documented 07/12/2009; ICD-10 `D50.9`) and **documented severe oral iron intolerance** (unable to tolerate oral iron supplementation due to gastrointestinal adverse effects, even when reduced to every-other-day dosing; previously attempted dietary augmentation with green leafy vegetables).
- **Prior Response to IV Iron:** Previously received an outpatient IV iron infusion coordinated with Hematology with clear clinical and hematologic improvement (hemoglobin rose from **9.90 g/dL** on 2022-02-07 to **11.41 g/dL** on 2022-05-20), followed by recurrent iron depletion and hemoglobin decline to **9.62 g/dL** by 2022-08-28.
- **Infusion Center Care Coordination (08/26/2022 Telephone Encounters):** Patient and Hospital Outpatient Infusion Center requested primary care entry of an EHR treatment plan for IV iron therapy (alongside pending osteoporosis therapy, as Thoracic Surgery confirmed primary care manages her anemia).
- **Anthropometrics:** Most recent weight **63.5 kg** (140 lb), BMI **24.81 kg/m²** on 2022-09-17 (notable unintentional 3.9 kg weight decrease from 67.4 kg on 2022-08-02).
- **Venous Access:** Documented **difficult peripheral IV access** requiring ultrasound-guided peripheral IV placement by the vascular access team (most recently 20G right cephalic vein catheter on 2022-10-02).
- **Allergies / Intolerances:** Chart notes document intolerances/contraindications to duloxetine (liver disease precaution), amitriptyline (sedation), gabapentin (dizziness/visual hallucinations), phenazopyridine (nausea/vomiting), and surgical adhesive tape (rash). No prior hypersensitivity to IV iron is noted, though structured FHIR `AllergyIntolerance` records are unpopulated and must be confirmed directly with the patient pre-infusion.

### B. Comorbidities Affecting Iron Homeostasis & Management
1. **Chronic Kidney Disease, Stage 3a (`N18.30` / `N18.31`):**
   - Latest serum creatinine **1.23 mg/dL** and race-free CKD-EPI eGFR **50 mL/min/1.73 m²** (2022-08-28; range 42–56 mL/min/1.73 m² over the past year), BUN **17.26 mg/dL**, urine protein-to-creatinine ratio **0.28 mg/mg** (2022-05-20), history of recurrent prerenal AKI episodes.
   - *Impact on Iron Management:* Impaired renal clearance and chronic kidney disease elevate circulating **hepcidin**, downregulating enterocyte ferroportin and blunting duodenal oral iron absorption while requiring higher iron targets (KDIGO guidelines). Peripheral vein preservation and avoidance of nephrotoxins (e.g., NSAIDs) are essential.
2. **Gastrointestinal & Urologic Anatomical / Motility Disorders:**
   - **GERD (`K21.9`) & Chronic Reactive Gastritis:** Documented on EGD (02/16/2018 and 05/28/2022; negative for *H. pylori*, varices, ulceration, or duodenal pathology) treated with chronic daily **pantoprazole 40 mg PO daily**.
   - **Esophageal Dysmotility & Dysphagia (`R13.10`):** Esophageal manometry (02/12/2022) and EndoFLIP (05/28/2022) demonstrated esophagogastric junction outflow obstruction (EGJOO) with spastic features and transient pill stasis at the GEJ on esophagram (04/14/2022), causing difficulty swallowing tablets.
   - **Opioid-Induced Bowel Dysfunction / Mixed IBS (`K58.2`) & Chronic Nausea/Vomiting (`R11.2`):** On chronic **methadone 70 mg PO daily** for chronic pain/erythromelalgia, complicated by severe constipation alternating with episodic secretory diarrhea/nausea requiring daily polyethylene glycol 3350 and PRN ondansetron.
   - **Chronic Pancreatitis (`K86.1`):** Exocrine pancreatic insufficiency (low fecal elastase **102 µg/g**) and prior cholecystectomy.
   - **Status Post Radical Cystectomy & Continent Ileal Neobladder (`Z90.6`):** Created in 2004/2005 (~15 cm terminal ileal segment harvested) for refractory interstitial cystitis (`N30.10`), managed with frequent clean intermittent catheterization (CIC) and q3–4 month cystoscopic intradetrusor/pelvic floor Botox injections (most recent procedure 2022-10-02, EBL 1 mL, urine culture 2022-10-05 negative). Vitamin B12 stores remain normal (**1046.01 pg/mL** on 2022-01-05).
3. **Active Oncologic, Hepatic, Cardiopulmonary & Bone Comorbidities:**
   - **New Primary Stage IIA (`cT2bN0M0`) Left Lower Lobe Lung Squamous Cell Carcinoma (`C34.32`):** Biopsy-confirmed 2022-08-02 (history of 2020 RLL large cell neuroendocrine carcinoma and LUL SCC wedge resections); awaiting definitive local treatment (SBRT vs surgical resection). Active malignancy promotes inflammatory hepcidin upregulation and makes timely correction of anemia critical prior to radiation or thoracic surgery.
   - **Compensated Resolved HCV Cirrhosis (`K74.60`):** Sustained virologic response in 2017 (undetectable HCV RNA), no varices on 05/2022 EGD, preserved hepatic synthetic function (Albumin **4.14 g/dL**, Total Bilirubin **0.2 mg/dL**, AST **24.7 U/L**, ALT **11.06 U/L**, INR **1.1**, Platelets **220.62 K/µL**).
   - **Osteoporosis (`M81.0`) & Prior Fractures:** History of annual IV **zoledronic acid (Reclast) 5 mg** infusions (2018, 2019), oral calcium/vitamin D supplementation, and pending repeat zoledronic acid infusion—**a major determinant of IV iron formulation safety** due to hypophosphatemia/osteomalacia risk.
   - **COPD/Emphysema (`J44.9`, DLCO 56%, home nocturnal O₂ 2 L/min) & OSA (`G47.33`):** Anemia directly worsens reduced oxygen-carrying capacity and exertional dyspnea.

### C. Summary of Relevant Laboratory Trends

| Parameter | 2021-10-12 | 2022-02-07 / 03-08* | 2022-05-20 | 2022-08-24 / 08-28** | Reference / Clinical Threshold |
|---|---|---|---|---|---|
| **Hemoglobin (g/dL)** | 10.42 | 9.90 | 11.41 | **9.62** | Female normal ≥ 12.0 g/dL |
| **Hematocrit (%)** | 34.6 | 32.8 | 35.5 | **31.5** | Female normal 36.0–46.0% |
| **RBC (×10⁶/µL)** | — | — | — | **3.65** | 4.20–5.40 ×10⁶/µL |
| **MCV (fL)** | — | 92.29 | 93.71 | **87.39** | 80.0–100.0 fL (trending down -6.3 fL) |
| **MCH (pg)** | 27.44 | 29.52 | 27.35 | **27.56** | 27.0–33.0 pg (borderline hypochromic) |
| **MCHC (g/dL)** | 30.02 | 30.66 | 31.74 | **31.99** | 32.0–36.0 g/dL (mildly hypochromic) |
| **RDW (%)** | 12.35 | 13.80 | 14.37 | **12.80** | 11.5–14.5% |
| **Platelets (K/µL)** | — | — | — | **220.62** | 150–450 K/µL |
| **Ferritin (ng/mL)** | — | 15.65* | — | **16.35** | Absolute ID < 30; CKD/Cancer ID ≤ 100 |
| **Serum Iron (µg/dL)** | — | 49.41* | — | **28.54** | Normal 50–170 µg/dL (Low) |
| **TIBC (µg/dL)** | — | 417.99* | — | **425.01** | Normal 250–400 µg/dL (Elevated) |
| **Transferrin Sat (TSAT, %)** | — | 11.88%* | — | **7.32%** | ID < 20% (Severe < 10%) |
| **Creatinine (mg/dL) / eGFR** | — / 52 | — / 45 | — / 46 | **1.23 / 50** | CKD Stage 3a (45–59 mL/min/1.73 m²) |
| **Calcium / Phosphorus (mg/dL)**| — | 9.47 / 5.27 | 9.37 / 4.91 | **9.09 / 3.62** | Ca 8.6–10.3 / Phos 2.5–4.5 mg/dL |

*\*Iron studies drawn 2022-03-08; \*\*Iron studies drawn 2022-08-24, CBC/BMP drawn 2022-08-28.*

---

## 2. Assessment of IDA Severity and Etiology

### A. Severity & Evaluation Against Diagnostic Thresholds
- **Anemia Severity:** **Moderate Iron Deficiency Anemia** (Hgb **9.62 g/dL**, within the WHO moderate anemia range of 8.0–10.9 g/dL), functionally significant given concurrent COPD (DLCO 56%), frailty, and impending Stage IIA lung cancer therapy. While MCV is still within the low-normal range (**87.39 fL**), it has declined sharply from 93.71 fL in May 2022 with low-normal MCH (27.56 pg) and MCHC (31.99 g/dL), reflecting evolving microcytic/hypochromic erythropoiesis.
- **Comparison Against Diagnostic Thresholds:**
  - **Absolute Iron Deficiency Thresholds (AGA / ASH):** Serum ferritin **< 30 ng/mL** (or **< 45 ng/mL** in patients with GI disease/inflammation) and TSAT **< 20%** confirm absolute depletion of body iron stores. This patient's **ferritin of 16.35 ng/mL**, **TSAT of 7.32%**, depressed **serum iron of 28.54 µg/dL**, and compensatorily **elevated TIBC of 425.01 µg/dL** definitively establish severe **absolute iron deficiency** with iron-restricted erythropoiesis.
  - **CKD Stage 3 & Oncology Thresholds (KDIGO / NCCN):** In non-dialysis CKD Stage 3 and active malignancy, iron repletion is indicated when **ferritin ≤ 100 ng/mL** and **TSAT ≤ 20%** (and KDIGO supports a trial of IV iron in non-dialysis CKD anemia even up to ferritin ≤ 500 ng/mL and TSAT ≤ 30% when aiming to raise Hgb without ESAs). Her ferritin (16.35 ng/mL) and TSAT (7.32%) fall drastically below both general and CKD/oncology thresholds.

### B. Multifactorial Etiology of Iron Deficiency
1. **Impaired Intestinal Iron Absorption / Malabsorption (Dominant Mechanism):**
   - **Pharmacologic Hypochlorhydria:** Chronic daily **pantoprazole 40 mg** suppresses gastric acid needed to solubilize and reduce dietary non-heme ferric iron ($\text{Fe}^{3+}$) to absorbable ferrous iron ($\text{Fe}^{2+}$) in the duodenum.
   - **Hepcidin-Mediated Mucosal Block:** **CKD Stage 3a** and **active Stage IIA lung SCC** elevate systemic hepcidin, internalizing/degrading duodenal ferroportin and blocking enterocyte iron export into plasma.
   - **GI Mucosal & Motility Pathology:** Chronic reactive gastritis, severe opioid/autonomic-related GI dysmotility (spastic EGJOO, chronic vomiting/diarrhea), exocrine pancreatic insufficiency, and prior bowel surgery (ileal resection for neobladder). *Note:* Celiac disease is unlikely given normal duodenal biopsies on EGD (02/2018 and 05/2022) and normal total IgA (277 mg/dL).
2. **Chronic / Intermittent Occult or Procedural Blood Loss:**
   - **Gastrointestinal Tract:** History of positive FIT (2019/2020) evaluated via colonoscopy on 12/27/2020 (8 polyps—tubular adenomas and sessile serrated polyps—resected; external hemorrhoids noted; next 3-year surveillance colonoscopy due 12/2023) and EGD on 05/28/2022 (mild reactive gastritis, no ulcers, no varices, normal duodenum). Prior low-dose **aspirin (ASA)** use contributed to occult mucosal blood loss and was appropriately discontinued (noted 08/23/2022).
   - **Genitourinary / Procedural Phlebotomy Losses:** Frequent surgical/interventional procedures (CT-guided lung biopsy 08/02/2022, quarterly rigid cystoscopy/neobladder Botox injections including 06/26/2022 and 10/02/2022, repeated diagnostic phlebotomy) and potential intermittent microscopic mucosal bleeding from self-catheterization of the ileal neobladder (though prior UA showed 0 RBC/hpf).
   - **Recent Weight Loss Flag:** Unintentional 3.9 kg weight loss between 08/02/2022 and 09/17/2022 requires clinical vigilance to exclude recurrent occult GI blood loss versus malignancy/dysphagia-related caloric deficit.
3. **Suboptimal Dietary Intake & Oral Iron Intolerance:**
   - Chronic nausea, early satiety, pill dysphagia, and reliance on poorly bioavailable non-heme plant iron sources (green leafy vegetables) combined with inability to tolerate oral iron salts.

### C. Medication Review for Drugs Affecting Iron Absorption or Blood Loss
| Medication | Current Regimen | Effect on Iron Homeostasis & Clinical Action |
|---|---|---|
| **Pantoprazole (Protonix)** | 40 mg PO daily (AM) | **Impairs Absorption:** Suppresses gastric $\text{HCl}$, markedly reducing non-heme oral iron absorption. *Action:* Bypass via IV iron; coordinate with GI on potential future step-down to 20 mg daily if GERD/gastritis remains controlled. |
| **Calcium + Vitamin D** | Daily oral supplement (per osteoporosis plan) | **Impairs Absorption:** Calcium competitively inhibits both heme and non-heme iron transport across duodenal enterocytes. *Action:* Separate from any oral iron or iron-rich meals by ≥ 2–4 hours. |
| **Methadone (Dolophine)** | 70 mg PO daily | **Worsens Oral Intolerance:** Causes spastic esophageal dysmotility (pill dysphagia) and opioid-induced constipation, rendering oral iron intolerable. *Action:* Favor IV iron replacement. |
| **Aspirin (ASA)** | *Recently discontinued* | **Mucosal Blood Loss:** Antiplatelet/mucosal injury risk. *Action:* Confirm permanent discontinuation unless new cardiovascular indication emerges. |
| **Diclofenac 1% Gel / OTC Ibuprofen** | Topical TID–QID; OTC ibuprofen listed on 10/02 post-op sheet | **Mucosal Blood Loss & CKD Risk:** Oral NSAIDs cause GI mucosal erosion/bleeding and AKI in CKD Stage 3/cirrhosis. *Action:* Strictly counsel patient **NOT** to take OTC ibuprofen/naproxen despite generic post-op discharge sheet; minimize topical diclofenac. |

---

## 3. Iron Replacement Treatment Plan

### A. Oral Iron Continuation / Modification Strategy
1. **Immediate Strategy — Withhold Oral Iron During Acute Repletion:**
   - **Do NOT continue or re-initiate oral iron prior to or concurrently with IV iron therapy.** The patient has failed oral iron even on alternate-day dosing due to severe GI intolerance, has esophageal pill stasis/dysphagia, chronic nausea/emesis, and opioid-induced constipation, and takes daily pantoprazole 40 mg. Moreover, IV iron induces an acute hepcidin rise that blocks intestinal iron absorption for at least 5–7 days, leaving oral iron unabsorbed in the gut lumen where it causes oxidative mucosal irritation without therapeutic benefit.
2. **Conditional Long-Term Oral Maintenance Protocol (Only if Re-Trialed ≥ 4–6 Weeks Post-IV Repletion):**
   - If the patient later prefers to attempt a gentle oral maintenance regimen once stores are replenished by IV iron and GI symptoms are stable (and if IV maintenance access is delayed), prescribe:
     - **Agent & Dose:** **Ferrous gluconate 324 mg PO (38 mg elemental iron)** or **Ferrous sulfate elixir/liquid (44 mg elemental iron per 5 mL)**—liquid formulation preferred to avoid GEJ pill stasis—**taken ONCE EVERY OTHER DAY (Monday / Wednesday / Friday morning)**.
     - **Rationale for Alternate-Day Dosing:** Single morning doses every 48 hours allow transient iron-induced hepcidin spikes to subside, significantly increasing fractional duodenal absorption while cutting GI side effects (nausea, constipation, epigastric cramping) by >50% compared with daily or multiple-times-daily dosing.
     - **Absorption Optimization:** Administer on an empty stomach co-ingested with **250–500 mg ascorbic acid (Vitamin C)** or orange juice to acidify the duodenal lumen and reduce $\text{Fe}^{3+} \rightarrow \text{Fe}^{2+}$ despite pantoprazole; take **1–2 hours before morning pantoprazole** and separate by **≥ 2–4 hours** from calcium supplements, coffee, tea, and dairy.
     - **Discontinuation Rule:** Immediately discontinue oral iron and rely solely on periodic scheduled IV iron maintenance if any nausea, abdominal cramping, dysphagia, or constipation recurs.

### B. Intravenous (IV) Iron Therapy Plan (Primary Recommended Therapy)
1. **Total Iron Deficit Calculation (Ganzoni Equation):**
   $$\text{Total Iron Deficit (mg)} = \text{Weight (kg)} \times (\text{Target Hgb} - \text{Actual Hgb}) \times 2.4 + \text{Iron Stores (mg)}$$
   - Using Weight = **63.5 kg**, Actual Hgb = **9.62 g/dL**, Target Hgb = **13.0 g/dL** (or 12.0 g/dL minimum), Depot Stores = **500 mg**:
   - $\text{Deficit} = 63.5 \times (13.0 - 9.62) \times 2.4 + 500 = 515.1 + 500 = \mathbf{1,015\text{ mg elemental iron}}$ (863 mg for target Hgb 12.0 g/dL).
   - **Planned Total Repletion Dose:** **1,000 mg elemental iron IV.**

2. **IV Iron Formulation Selection & Regimen (Tailored to Difficult IV Access, CKD3a, and Zoledronic Acid):**
   - **Preferred Regimen (Single-Visit or Two-Visit Total Dose Infusion to Preserve Veins):**
     - **Option 1 (Single-Visit):** **Low-Molecular-Weight (LMW) Iron Dextran (INFeD) 1,000 mg IV × 1** diluted in 250 mL 0.9% NaCl. Administer a **25 mg IV test dose** slowly over 5–10 minutes and observe for 15–60 minutes; if no reaction, infuse the remaining 975 mg over 1–2 hours. *(Alternatively, if on hospital formulary, **Ferric Derisomaltose [Monoferric] 1,000 mg IV × 1** over ≥ 20 minutes, appropriate for weight ≥ 50 kg without a test dose).*
     - **Option 2 (Two-Visit):** **Ferumoxytol (Feraheme) 510 mg IV over ≥ 15 minutes × 2 doses** administered 3–8 days apart (total **1,020 mg** elemental iron; FDA-approved and well-studied in CKD). *Note:* Document ferumoxytol administration date for Radiology, as superparamagnetic iron oxide particles can affect MRI interpretation for up to 3 months (her staging brain MRI was already completed on 09/03/2022).
   - **Alternative Multi-Visit CKD Regimen (if single/two-dose agents require payer prior authorization):**
     - **Iron Sucrose (Venofer) 200 mg IV over 15–30 minutes × 5 doses** over 2–4 weeks (total **1,000 mg**), or **300 mg IV over 90 minutes × 3 doses** (total 900 mg). *Clinical Caveat:* Less preferred than Option 1 or 2 because 5 separate venipunctures are burdensome in a CKD Stage 3 patient with difficult venous access requiring ultrasound guidance.
   - **CRITICAL FORMULATION TO AVOID — Do NOT Use Ferric Carboxymaltose (Injectafer):**
     - **Rationale:** Ferric carboxymaltose causes high rates (50–75%) of FGF23-mediated renal phosphate wasting and severe, prolonged hypophosphatemic osteomalacia. Given this patient's **osteoporosis, prior fragility/non-union fractures, and pending IV zoledronic acid (Reclast) infusion**, ferric carboxymaltose carries an unacceptably high risk of severe electrolyte derangement (hypophosphatemia + bisphosphonate-associated hypocalcemia) and impaired bone mineralization.

3. **Infusion Safety, Venous Access & Bisphosphonate Scheduling Protocol:**
   - **Site & Access:** Hospital Outpatient Medical Infusion Center; specify **ultrasound-guided peripheral IV placement** by vascular access RN (patient prefers left arm or US-guided forearm vein).
   - **Premedication:** Confirm allergy profile pre-infusion. **Avoid routine IV diphenhydramine premedication**, which causes sedation/hypotension (especially alongside methadone 70 mg daily) and produces symptoms frequently misattributed to IV iron reactions. Manage minor complement-activation-related pseudoallergy (**Fishbane reaction**: transient facial flushing, chest/back tightness without hypotension, wheezing, or periorbital edema) by pausing the infusion for 15 minutes until symptoms resolve, then restarting at 50% infusion rate. Keep standard anaphylaxis rescue medications at bedside.
   - **Sequencing with Zoledronic Acid (Reclast):** Prioritize **IV iron infusion first** (given symptomatic anemia and upcoming Stage IIA lung cancer treatment), and schedule IV zoledronic acid **at least 1–2 weeks after IV iron** completion after verifying stable renal function (eGFR ≥ 35 mL/min/1.73 m²), normal serum calcium, phosphorus, and 25-OH Vitamin D.

4. **Target Goals for Hematologic & Iron Indices:**
   - **Hemoglobin:** Expected rise of **≥ 1.0–2.0 g/dL within 4 weeks**, targeting **Hgb ≥ 12.0 g/dL** (female physiologic normalization). *Do not initiate erythropoiesis-stimulating agents (ESAs)* given active curable-intent Stage IIA lung carcinoma and Hgb ~9.6 g/dL.
   - **Serum Ferritin:** Target **≥ 100 ng/mL** (ideal maintenance window **100–300 ng/mL** in non-dialysis CKD Stage 3; avoid overshooting > 500 ng/mL).
   - **Transferrin Saturation (TSAT):** Target **≥ 20%** (ideal maintenance window **20–40%**).

### C. Addressing Underlying Causes & Necessary Diagnostic Workup
1. **Pre-Infusion Baseline Labs:**
   - Obtain **repeat CBC with differential, reticulocyte count, and serum folate** prior to the first IV iron dose (latest CBC was 2022-08-28, prior to her 2022-10-02 cystoscopic procedure; Vitamin B12 was already confirmed normal at 1046 pg/mL in 01/2022, while folate has not yet been documented).
2. **GI, Urologic & Weight-Loss Evaluation:**
   - **NSAID Avoidance:** Counsel patient explicitly to avoid all oral NSAIDs (ibuprofen, naproxen, aspirin), clarifying that the generic ibuprofen mention on her 10/02/2022 post-cystoscopy instruction sheet should not be used given her IDA, CKD Stage 3a, and cirrhosis. Use acetaminophen (≤ 2,000 mg/day max given compensated cirrhosis) for mild non-opioid analgesia.
   - **Occult GI Bleeding / Malabsorption Workup:** Because she had a negative EGD with normal duodenal biopsies on **05/28/2022** and a complete colonoscopy with polypectomy on **12/27/2020** (3-year surveillance colonoscopy due **12/15/2023**), immediate repeat endoscopy is **not** required unless overt GI bleeding (melena/hematochezia) or non-response/rapid relapse post-IV iron occurs. However, given her **3.9 kg weight loss** (08/02 to 09/17/2022):
     - Perform targeted symptom review (melena, hematochezia, hematuria, dysphagia progression) and **stool FIT/occult blood check** if hemoglobin drops below 9.6 g/dL on baseline repeat CBC or relapses rapidly after IV iron.
     - Optionally obtain **tissue transglutaminase IgA (tTG-IgA)** for completeness alongside her prior normal total IgA, though normal 05/2022 duodenal histology effectively rules out active villous atrophy.
     - Coordinate with **Gastroenterology (Dr. Buetow)** regarding ongoing nutritional intake, pancreatic enzyme replacement consideration (given prior low fecal elastase 102 µg/g), and long-term PPI dose minimization if GERD/gastritis permits.
   - **Oncology & Urology Coordination:** Communicate IV iron repletion timeline to **Thoracic Surgery / Radiation Oncology** ahead of Stage IIA LLL lung SCC therapy, and monitor for post-procedural/CIC-related hematuria via **Urology** (upcoming RN CIC teaching visit on 10/29/2022).

---

## 4. Monitoring Parameters and Follow-Up Plan

| Timeframe | Clinical Action / Monitoring Parameters | Clinical Rationale & Thresholds for Action |
|---|---|---|
| **Immediate (Week 0 — Oct 2022)** | • **Pre-infusion labs:** CBC w/ diff, reticulocyte count, serum folate.<br>• **Infusion Center Order/Plan:** 1,000 mg IV iron (LMW iron dextran 1,000 mg × 1 or ferumoxytol 510 mg × 2 [alt: iron sucrose 200 mg × 5]; **no ferric carboxymaltose**); ultrasound-guided PIV.<br>• **Direct Telephone Outreach:** Call patient directly (respecting documented preference against portal-only messaging). | Establish true post-10/02/2022 baseline Hgb, verify structured drug allergies, review NSAID avoidance, and expedite scheduling prior to lung cancer local therapy and at least 1–2 weeks before Reclast. |
| **Day of Infusion(s)** | • Vital signs pre-infusion, during infusion, and **30 minutes post-infusion**.<br>• Monitor IV site for extravasation (skin staining risk). | Early detection and appropriate management of Fishbane reactions vs true anaphylaxis; protect difficult venous access. |
| **4 to 8 Weeks Post-Infusion (~Late Nov / Early Dec 2022)** | • **Labs:** CBC w/ diff, reticulocyte count, **Serum Iron, TIBC, TSAT, Ferritin**, BMP (Cr/eGFR, Ca), and **Serum Phosphorus**.<br>• **PCP Follow-Up Visit (4–6 weeks):** Assess fatigue, exertional dyspnea, weight stability, and BP. | *Do not check ferritin/TSAT < 4 weeks post-IV iron* due to artifactual elevation. Confirm Hgb rise ≥ 1–2 g/dL (goal ≥ 12.0 g/dL), ferritin ≥ 100 ng/mL, TSAT ≥ 20%, and normal phosphorus/eGFR. |
| **Every 3 Months (Longitudinal Maintenance)** | • **Labs:** CBC, Ferritin, TSAT, BMP.<br>• **Surveillance Colonoscopy:** Due **12/15/2023** (with extended 2-day split prep per GI). | High risk of recurrent iron depletion due to permanent ileal neobladder, CKD3a, daily PPI, and lung malignancy. Re-administer maintenance IV iron (500–1,000 mg) proactively if **ferritin drops < 50–100 ng/mL** or **TSAT < 20%**, and re-consult Hematology or GI if Hgb fails to rise ≥ 1.0 g/dL at 4–6 weeks. |