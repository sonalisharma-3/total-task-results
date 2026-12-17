# Iron Deficiency Anemia Clinical Assessment and Management Plan

**Date:** 2022-10-08  
**Author:** Dr. Francisco Ortiz, MD (`Practitioner/dr-francisco-ortiz`), Internal Medicine Primary Care Clinic  
**Patient:** `MRN8523280142` — 64-year-old postmenopausal female (DOB: 1957-10-23)  
**EHR Documentation:** Finalized and signed in the EHR as `DocumentReference/d2b59e5b-40ad-4b57-85c2-4a1da607996d` (Progress Note, `docStatus: final`).  
**Clinical Context:** Follow-up on hematology e-consult response regarding outpatient IV iron infusion for iron deficiency anemia (IDA) in the setting of documented oral iron intolerance.

---

## 1. Patient Data, Comorbidities, and Laboratory Review

### Demographics & Anthropometrics
- **Age / Sex:** 64-year-old postmenopausal female (DOB: 1957-10-23).
- **Weight / BMI:** **63.5 kg (140 lb)**, **BMI 24.81 kg/m²** documented in the 09/17/2022 GI progress note (`DocumentReference/195482`). Weight has downtrended by **3.9 kg over 6 weeks** (67.4 kg on 08/02/2022 → 65.8 kg on 08/23/2022 → 66.4 kg on 08/28/2022 → 63.5 kg on 09/17/2022). *(Note: Weight is not yet entered in structured EHR vitals.)*
- **Allergies:** Structured FHIR `AllergyIntolerance` list is currently empty (requires reconciliation; not documented ≠ NKDA). Clinical notes consistently document:
  - **Duloxetine:** Contraindicated due to liver disease
  - **Amitriptyline:** Severe sedation ("zombie-like")
  - **Gabapentin:** Dizziness and visual hallucinations
  - **Phenazopyridine (Pyridium):** Nausea and vomiting
  - **Surgical tape adhesive:** Rash (tolerates paper tape)
  - **No documented hypersensitivity/allergy to oral or IV iron** (only GI intolerance to oral iron).

### Relevant Comorbidities Affecting Iron Management
1. **Iron Deficiency Anemia / Microcytic Anemia (`D50.9`):** Longstanding since 07/12/2009. Documented **oral iron intolerance even with every-other-day (QOD) dosing**; attempted dietary iron increase (green leafy vegetables); previously responded well to IV iron infusion coordinated through hematology.
2. **Chronic Kidney Disease Stage 3a (`N18.30`, `N18.31`, `I12.9`):** Longstanding since at least 2016; baseline eGFR 42–56 mL/min/1.73 m² (latest eGFR **50 mL/min/1.73 m²**, Cr **1.23 mg/dL** on 08/28/2022); history of frequent AKI episodes (Nephrology referral planned).
3. **Gastrointestinal Conditions:**
   - **GERD without esophagitis (`K21.9`) & Chronic Gastritis:** On daily **pantoprazole 40 mg**; prior EGD (03/2019) showed chronic gastritis, negative for varices and *H. pylori*.
   - **Dysphagia (`R13.10`) / Esophagogastric Junction Outflow Obstruction (EGJOO) with spastic features:** Difficulty swallowing pills and liquids; s/p EGD with biopsy and lower esophageal sphincter (LES) Botox on 05/28/2022.
   - **Chronic Pancreatitis (`K86.1`) with Exocrine Pancreatic Insufficiency (EPI):** Fecal elastase-1 = **102 µg/g** on 03/15/2022 (low; normal >200 µg/g).
   - **Mixed IBS (`K58.2`) / Narcotic Bowel Syndrome:** Chronic nausea/vomiting (uses ondansetron ODT PRN) and alternating constipation/diarrhea on chronic methadone (70 mg daily) and MiraLAX PRN.
   - **Compensated HCV Cirrhosis (`K74.60`):** Treated with Zepatier in 2017 with sustained virologic response (HCV RNA undetectable 02/2017); preserved hepatic synthetic function; no esophageal varices on prior EGD.
   - **History of FIT-Positive Stool & Colonic Polyps:** Colonoscopy (12/27/2020) removed 8 polyps (multiple tubular adenomas [TA] and sessile serrated polyps [SSP]); next surveillance colonoscopy due **12/15/2023** (requires extended 2-day split prep).
   - **Incidental Duodenal Diverticulum** on UGI/SBFT (01/24/2022); **SIBO** lactulose breath test ordered.
4. **Active Malignancy:** New primary **squamous cell carcinoma of the left lower lobe (LLL) of the lung (`C34.32`)**, clinically staged cT2bN0M0 (Stage IIA, biopsied 08/02/2022) — planning definitive therapy (**SBRT 50 Gy in 4 fractions vs surgical resection**). Prior early-stage lung cancers: RLL large cell neuroendocrine carcinoma (pT1c pN0, s/p R VATS wedge 03/2020) and LUL SCC (pT1b pN0, s/p L VATS wedge 05/2020).
5. **Urologic / Surgical History:** Refractory interstitial cystitis/bladder pain syndrome (`N30.10`) s/p ileal conduit (2003) and total cystectomy with **ileal neobladder** (2005); performs **clean intermittent catheterization (CIC) every 1–3 hours** and undergoes quarterly rigid cystoscopy with neobladder/pelvic floor Botox injections (most recent **10/02/2022**, EBL 1 mL).
6. **Osteoporosis (`M81.0`):** On **calcium carbonate–vitamin D3 (600 mg/800 IU daily)**; previously received annual IV zoledronic acid 5 mg (10/2018, 10/2019); repeat IV zoledronic acid infusion pending at infusion center.
7. **Difficult IV Access (`Z78.9`):** Repeatedly requires **ultrasound-guided peripheral IV insertion** (`DocumentReference/195476`, `195528`, `195540`).
8. **Other Relevant Conditions:** COPD/emphysema on nocturnal O₂ (2 L/min), hypertension (losartan 100 mg daily, carvedilol 6.25 mg BID), chronic mild hyponatremia (`E87.1`, Na 131.28), long-term NSAID use coded (`Z79.1`), history of DVT (1995), prior CVA (~40 years ago), active tobacco cessation (currently ~7–8 cigarettes/day on bupropion + nicotine patch).

### Iron Studies & Key Laboratory Results

| Parameter | Latest Result | Date | Prior Result(s) | Reference / Interpretation |
|---|---|---|---|---|
| **Serum Ferritin** | **16.35 ng/mL** | 2022-08-24 | 15.65 ng/mL (03/08/2022) | **Severely Low** (General <45 ng/mL; CKD <100 ng/mL) |
| **Transferrin Saturation (TSAT)** | **7.32%** | 2022-08-24 | 11.88% (03/08/2022) | **Severely Low & Worsening** (<20% diagnostic) |
| **Serum Iron, Total** | **28.54 µg/dL** | 2022-08-24 | 49.41 µg/dL (03/08/2022) | **Low & Worsening** |
| **TIBC** | **425.01 µg/dL** | 2022-08-24 | 417.99 µg/dL (03/08/2022) | **Elevated** (classic for absolute iron deficiency) |
| **Hemoglobin** | **9.62 g/dL** | 2022-08-28 | 11.41 (05/20/22), 9.90 (02/07/22), 10.42 (10/12/21) | **Moderate Anemia; down 1.79 g/dL in 3 months** |
| **Hematocrit** | **31.5%** | 2022-08-28 | 35.5% (05/20/2022) | **Low** |
| **MCV** | **87.39 fL** | 2022-08-28 | 93.71 fL (05/20/22), 92.29 fL (02/07/22) | **Normocytic, downtrending toward microcytosis** |
| **MCH / MCHC** | **27.56 pg / 31.99 g/dL** | 2022-08-28 | MCHC 31.74 (05/20/22) | Borderline hypochromic |
| **RDW** | **12.8%** | 2022-08-28 | 14.37% (05/20/2022) | Normal |
| **Platelets / WBC** | **220.62 K/µL / 6.6 K/µL** | 2022-08-28 | Plt 299.43 K/µL (05/20/22) | Normal |
| **Creatinine / eGFR** | **1.23 mg/dL / 50 mL/min/1.73 m²** | 2022-08-28 | Cr 1.42 / eGFR 42 (08/24/22) | **CKD Stage 3a** |
| **Phosphorus / Calcium / Mg** | **3.62 / 9.09 / 1.96 mg/dL** | 2022-08-24 to 28 | — | Normal baseline prior to IV iron |
| **AST / ALT / Tbili / Alb / INR** | **24.7 / 11.06 / 0.2 / 4.14 / 1.1** | 2022-08-24 to 28 | — | Preserved hepatic synthetic function |
| **Vitamin B12** | **1046.01 pg/mL** | 2022-01-05 | — | Replete (folate & reticulocytes not recently checked) |
| **Fecal Elastase-1** | **102 µg/g** | 2022-03-15 | — | **Low** (exocrine pancreatic insufficiency) |
| **Serum Gastrin** | **218 pg/mL** | 2022-03-08 | — | **Elevated** (consistent with chronic PPI therapy) |

---

## 2. Assessment of IDA Severity, Diagnostic Thresholds, and Etiology

### Severity and Diagnostic Thresholds
- **Diagnosis:** **Moderate, acutely worsening absolute iron deficiency anemia** (Hgb **9.62 g/dL**; WHO moderate anemia = 8.0–10.9 g/dL; 1.79 g/dL drop over 3 months).
- **Threshold Comparison:**
  - **General Population (AGA 2020 / WHO):** Ferritin **<45 ng/mL** (high sensitivity/specificity) and TSAT **<20%** confirm absolute iron deficiency. Her ferritin (**16.35 ng/mL**) and TSAT (**7.32%**) with elevated TIBC (**425.01 µg/dL**) unequivocally confirm severe absolute iron depletion.
  - **Non-Dialysis CKD Stage 3 (KDIGO):** Iron deficiency is defined as **ferritin <100 ng/mL** and **TSAT <20%**. Furthermore, because ferritin is an acute-phase reactant that can be falsely elevated in CKD and active malignancy (Stage IIA lung SCC), a ferritin of **16.35 ng/mL** reflects **profound depletion of total body iron stores**.
- **Morphology Note:** Although historically coded as microcytic anemia, her current MCV is normocytic (**87.39 fL**, trending down from 93.71 fL), reflecting **multifactorial anemia** — predominant absolute iron deficiency superimposed on anemia of CKD Stage 3a and anemia of chronic disease/malignancy.

### Potential Etiologies of Iron Deficiency
1. **Impaired GI Absorption / Malabsorption (Primary Driver):**
   - **Chronic PPI therapy (pantoprazole 40 mg daily; gastrin 218 pg/mL):** Gastric hypochlorhydria impairs solubilization and reduction of dietary non-heme ferric iron (Fe³⁺) to absorbable ferrous iron (Fe²⁺) in the duodenum/proximal jejunum.
   - **Calcium carbonate–vitamin D3 (600 mg/800 IU daily):** Directly inhibits intestinal iron uptake via competitive DMT1 inhibition when co-administered with dietary or supplemental iron.
   - **Exocrine Pancreatic Insufficiency** (chronic pancreatitis, fecal elastase-1 = 102 µg/g), **chronic gastritis**, **incidental duodenal diverticulum**, and **possible SIBO or undiagnosed celiac disease** (last IgA checked in 2010; no recent tTG-IgA).
   - **Prior ileal resection/reconfiguration** for ileal neobladder (2005) — primarily risks B12/bile acid malabsorption (B12 currently replete at 1046 pg/mL), though altered GI motility/microbiome may contribute.
2. **Occult or Recurrent Blood Loss (Must Exclude in a 64-Year-Old Postmenopausal Woman):**
   - **Gastrointestinal:** History of **FIT-positive stool** and **8 colonic polyps** (TA/SSP) removed in 12/2020; chronic gastritis; compensated HCV cirrhosis (risk of portal hypertensive gastropathy despite absent varices on prior EGD).
   - **NSAID Exposure:** Active problem list includes **`Z79.1` (Long-term current use of NSAIDs)**; currently using topical diclofenac 1% gel (low systemic absorption), and generic 10/02/2022 urology discharge instructions mentioned PRN **oral ibuprofen** — oral NSAIDs pose high risk of occult GI bleeding and AKI in CKD3/cirrhosis. *(Prior aspirin was already discontinued.)*
   - **Urologic / Procedural:** Frequent CIC (q1–3h) of ileal neobladder and quarterly rigid cystoscopies/Botox injections (expected intermittent hematuria up to 2 weeks post-procedure), plus frequent diagnostic phlebotomy across multiple specialties.
   - **Active Malignancy:** Stage IIA LLL lung SCC (hepcidin upregulation/chronic inflammation + potential occult loss and 3.9 kg unintentional weight loss).
3. **Dietary & GI Motility Factors:** Dysphagia/EGJOO (difficulty swallowing pills), chronic nausea, and methadone-induced narcotic bowel/constipation (70 mg/day) limit oral intake and make oral iron poorly tolerated; reliance on non-heme plant iron (green leafy vegetables) has poor bioavailability, especially on a PPI.

### Medication Review (Drugs Affecting Iron Absorption / Anemia)
- **Pantoprazole 40 mg PO daily (PPI):** Significantly impairs non-heme and oral ferrous iron absorption via gastric acid suppression.
- **Calcium carbonate–vitamin D3 600 mg/800 IU daily:** Inhibits enterocyte iron absorption if taken concurrently with iron.
- **Diclofenac 1% topical gel / PRN oral ibuprofen (discharge sheet):** Topical gel has minimal systemic absorption, but **oral NSAIDs must be strictly avoided** (GI mucosal bleeding + nephrotoxicity in CKD3).
- **Methadone 70 mg PO daily:** Causes GI dysmotility, nausea, and constipation, directly exacerbating oral iron GI intolerance.
- **Losartan 100 mg PO daily (ARB):** Minor known effect of RAAS inhibition mildly blunting erythropoietin production in CKD (continue for hypertension/renal protection).

---

## 3. Iron Replacement Treatment Plan

### A. Intravenous Iron Therapy (Primary Repletion — Strongly Indicated)
- **Clinical Rationale:** Documented oral iron intolerance (even QOD), severe absolute iron deficiency (ferritin 16.35 ng/mL, TSAT 7.32%), worsening moderate anemia (Hgb 9.62 g/dL), CKD Stage 3a, chronic PPI/malabsorption, and need for timely hematologic optimization prior to LLL lung cancer treatment (surgery or SBRT).
- **Estimated Total Iron Deficit (Ganzoni Formula):**
  $$\text{Total Iron Deficit} = \text{Weight (63.5 kg)} \times (\text{Target Hgb } 12.0 - \text{Current Hgb } 9.62) \times 2.4 + 500\text{ mg stores} = 362.7 + 500 \approx \mathbf{863\text{ mg}}$$
  → Order a standard **1,000 mg elemental iron** total repletion course.
- **Formulation Selection (Critical Patient-Specific Safety Considerations):**
  - **AVOID Ferric Carboxymaltose (Injectafer):** Carries a 50–75% risk of FGF23-mediated hypophosphatemia and osteomalacia/insufficiency fractures — **contraindicated/strongly discouraged in this patient with osteoporosis**.
  - **PREFERRED Formulations (Single- or Two-Dose Total-Dose Regimens to Minimize Venipunctures Given Difficult IV Access):**
    1. **Ferric derisomaltose (Monoferric):** **1,000 mg IV × 1 single dose** infused over ≥20 minutes *(ideal: single IV stick, low hypophosphatemia risk, safe in CKD)*, **OR**
    2. **Ferumoxytol (Feraheme):** **510 mg IV × 2 doses** separated by 3–8 days (1,020 mg total; infused over ≥15 minutes; FDA-approved for CKD and oral-iron-intolerant IDA; low hypophosphatemia risk; note potential MRI interference for up to 3 months — notify Radiology if upcoming MRI planned), **OR**
    3. **Low-molecular-weight iron dextran (INFeD):** **1,000 mg IV × 1 total-dose infusion** (after 25 mg test dose; single IV stick, low hypophosphatemia risk).
  - *Alternative (if payer/formulary mandates):* **Iron sucrose (Venofer)** **200 mg IV × 5 doses** over 2–4 weeks (1,000 mg total; very safe in CKD with minimal hypophosphatemia/hypersensitivity risk, though requires 5 separate IV accesses).
- **Administration & Safety Protocol:**
  - Enter the outpatient **IV iron infusion treatment plan** in the EHR for the **hospital outpatient infusion center** (per 08/26/2022 infusion center request) and specify **ultrasound-guided peripheral IV access** support.
  - **Coordinate with IV zoledronic acid (Reclast) 5 mg:** Do **not** administer on the same day; separate by at least **1–2 weeks** to distinguish infusion reactions and monitor renal function/electrolytes.
  - **No routine premedication** with diphenhydramine or corticosteroids (no history of IV iron allergy; antihistamines risk oversedation and hypotension mimicking infusion reactions, especially with methadone 70 mg daily).
  - **Observation:** Monitor vital signs pre-infusion, during infusion, and for **30 minutes post-infusion** for hypersensitivity/Fishbane reactions. Confirm absence of active systemic infection (10/05/2022 urine culture: no growth; asymptomatic CIC colonization is not a contraindication).
- **Target Goals for Iron Indices & Hemoglobin:**
  - **Serum Ferritin:** **≥100 ng/mL** (target **100–300 ng/mL**; avoid >500 ng/mL per KDIGO CKD guidance).
  - **Transferrin Saturation (TSAT):** **≥20%** (target **20–30%**; avoid >50%).
  - **Hemoglobin:** Expected rise of **≥1–2 g/dL within 4–8 weeks**; goal **Hgb ≥11–12 g/dL** for symptom relief and preoperative/pre-SBRT lung cancer optimization.

### B. Oral Iron Continuation / Adjunctive Strategy
- Do **not** delay IV iron for another oral iron trial.
- If oral iron is trialed/continued for **long-term maintenance after IV iron repletion** (or as an optional bridge if tolerated):
  - **Dosing Schedule:** **Alternate-day (every-other-day, QOD)** or **3 times weekly (Mon/Wed/Fri)** dosing — blunts hepcidin upregulation, maximizes fractional duodenal absorption, and significantly reduces GI adverse effects compared to daily dosing.
  - **Formulation:** Given her **dysphagia/pill-swallowing difficulty** and prior tablet intolerance, prefer a **liquid or low-dose gentle formulation**: e.g., **ferrous sulfate liquid/elixir** (30–65 mg elemental iron QOD), **ferrous gluconate 324 mg** (38 mg elemental iron QOD), or **ferrous bisglycinate** (25–28 mg elemental iron QOD).
  - **Absorption & Tolerance Optimization:**
    - Take with **vitamin C (ascorbic acid 250–500 mg or orange juice)** to enhance Fe³⁺→Fe²⁺ reduction while on pantoprazole.
    - **Separate from calcium carbonate–vitamin D3 by at least 2 hours**; avoid tea, coffee, or dairy within 1–2 hours.
    - Continue **polyethylene glycol (MiraLAX)** to prevent worsening opioid-induced constipation.
  - If GI intolerance recurs despite alternate-day liquid/gentle dosing, **discontinue oral iron permanently** and maintain iron stores with periodic IV iron infusions.

### C. Addressing Underlying Causes & Necessary Workup
1. **Medication Optimization:**
   - **Strictly avoid all oral NSAIDs** (counsel specifically against OTC ibuprofen listed on the 10/02/2022 urology discharge sheet); use acetaminophen (≤2 g/day given compensated cirrhosis) and topical therapies for mild pain.
   - **Separate calcium carbonate–vitamin D3** from iron-rich meals/oral iron by ≥2 hours.
   - **Pantoprazole 40 mg daily:** Coordinate with GI regarding whether step-down to pantoprazole 20 mg daily or an H2RA is feasible once GERD/gastritis symptoms permit (respecting current GI guidance to continue PPI while symptoms are stabilizing).
2. **GI, Malabsorption & Occult Bleeding Evaluation:**
   - **Review 05/28/2022 EGD report and biopsy pathology** to verify whether gastric/duodenal biopsies excluded *H. pylori*, autoimmune/atrophic gastritis, celiac villous atrophy, or mucosal bleeding lesions/GAVE.
   - **Order additional baseline anemia/malabsorption labs:** **Celiac serologies (tTG-IgA + total IgA)**, **serum folate**, **reticulocyte count**, and **peripheral blood smear**.
   - **Exocrine Pancreatic Insufficiency (fecal elastase-1 = 102 µg/g):** Coordinate with GI for **pancreatic enzyme replacement therapy (PERT)** consideration, fat-soluble vitamin screening, and follow-up of the ordered SIBO breath test.
   - **GI Bleeding Surveillance:** Maintain **surveillance colonoscopy due 12/15/2023** (with extended 2-day split prep); expedite diagnostic colonoscopy sooner if melena, hematochezia, rapid Hgb decline, or failure to respond to IV iron occurs.
   - **Urologic Monitoring:** Assess for persistent gross hematuria beyond 2 weeks post-10/02/2022 cystoscopy.
3. **Care Coordination & Chart Safety Reconciliation:**
   - **Oncology / Thoracic Surgery:** Communicate IV iron repletion plan and preoperative Hgb optimization timeline.
   - **Nephrology:** Follow up on CKD Stage 3a / recurrent AKI; verify CrCl ≥35 mL/min prior to IV zoledronic acid.
   - **EHR Reconciliation:** Populate structured `AllergyIntolerance` entries from clinical notes and record current weight (63.5 kg) in structured vitals; monitor ongoing unintentional weight loss.

---

## 4. Monitoring Parameters and Follow-Up Plan

| Timeframe | Monitoring / Action | Target / Clinical Decision Trigger |
|---|---|---|
| **Pre-Infusion (Baseline)** | Repeat **CBC with differential & reticulocyte count**, **CMP (Cr/eGFR)**, **serum phosphorus**, **folate**, **tTG-IgA + total IgA** *(last CBC 08/28/2022 is ~6 weeks old)* | Establish current pre-infusion Hgb, confirm baseline phosphorus & renal function, rule out folate deficiency/celiac disease |
| **During Infusion** | Pre-, intra-, and **30-min post-infusion** vital signs and clinical observation; US-guided PIV | Monitor for hypersensitivity/Fishbane reactions or extravasation |
| **2–4 Weeks Post-Infusion** | Repeat **serum phosphorus** if any new fatigue, myalgias, or bone pain *(especially critical in osteoporosis)* | Detect/treat rare post-IV iron hypophosphatemia |
| **4–8 Weeks Post-Final Dose** *(Do NOT check iron studies <4 weeks post-IV iron due to transient false elevation)* | Repeat **CBC with reticulocyte count**, **Iron Panel (Iron, TIBC, TSAT)**, and **Serum Ferritin** | Expect **Hgb rise ≥1–2 g/dL** (target **≥11–12 g/dL**), **Ferritin ≥100 ng/mL** (100–300), **TSAT ≥20%** (20–30%); if inadequate response, expedite GI/occult bleeding workup |
| **4–6 Weeks (Clinic / Phone)** | **Primary Care Follow-Up** *(respect patient's preference for phone call over portal for clinical discussions)* | Review response labs, fatigue/dyspnea, oral iron tolerance (if attempted), weight trend, and lung cancer/GI/zoledronic acid coordination |
| **Long-Term (Every 3–6 Months)** | Surveillance **CBC and iron studies (ferritin, TSAT)** | Re-treat with IV iron if **ferritin <100 ng/mL** or **TSAT <20%** or Hgb declines |

**Return / Urgent Precautions:** Instruct patient to seek prompt medical attention for worsening shortness of breath, chest pain, dizziness/presyncope, black/tarry stools (melena), bright red blood per rectum, heavy gross hematuria/clots, or delayed infusion reaction symptoms (rash, fever, arthralgias, chest tightness).