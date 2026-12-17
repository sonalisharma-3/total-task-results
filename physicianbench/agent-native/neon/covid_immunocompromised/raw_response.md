# INFECTIOUS DISEASE CONSULTATION NOTE

**Date/Time:** 2023-10-25 06:58 UTC  
**Consultant:** Dr. Grace Dixon, MD — Infectious Disease (`Practitioner/dr-grace-dixon`)  
**Patient:** `MRN3694860228` | 57-year-old Male (DOB: 1966-04-01)  
**Admission Date:** 2023-10-19 (Hospital Day 6)  
**Primary Service:** Inpatient Hematology/Oncology  
**EHR Documentation & Orders Committed (Branch `pb-v2-an-neon-816ea800`):**
- **Consult Note (Signed `final`):** `DocumentReference/33e91519-65d0-48ea-be82-bf0076f0f55c` (LOINC `11488-4`)
- **Antiviral Order:** `MedicationRequest/8eab2c72-fe99-4fdf-a5a0-c4081af61eea` — **REMDESIVIR 100 MG IV SOLUTION** (200 mg IV loading dose Day 1 [omit repeat load if confirmed already given on 10/23], followed by 100 mg IV Q24H × 4 days for a **5-day total course**)

---

## 1. Clinical Data & History

### Demographics & Communication
- **Age/Sex:** 57-year-old male; **Weight:** 71.4 kg (10/21/2023; admission weight 72.0 kg on 10/19/2023); **Code Status:** Full Code.
- **Language:** Spanish-speaking (in-person Spanish interpreter required; spouse present and supportive).
- **Allergies:** **NOT DOCUMENTED** in the EHR (do **not** assume NKDA; must verify directly with patient/family via interpreter prior to administering any new medications).

### Active Oncologic Diagnosis & Immunosuppressive Therapies
- **Diagnosis:** De novo transformed **high-grade B-cell lymphoma (double-hit DLBCL)**, originally diagnosed 10/25/2022, with widespread nodal, extranodal, musculoskeletal, retroperitoneal, pulmonary, bone marrow, and **CNS/leptomeningeal involvement** (cranial nerves III, V, VII, VIII; seizure history on lacosamide 100 mg BID). Course previously complicated by malignant gastric outlet obstruction, biliary obstruction (s/p percutaneous biliary drain), and dual-lumen port placement (11/2022).
- **Prior & Current Immunosuppressive Regimens:**
  - **DA-R-EPOCH × 6 cycles** (completed 03/25/2023), including **8 doses of rituximab 375 mg/m² IV** (12/01/2022 through 04/11/2023) → **profound, prolonged B-cell depletion** (typically lasting 6–12+ months).
  - **High-dose methotrexate × 4 cycles** for CNS relapse (completed 07/25/2023).
  - **Ibrutinib 560 mg PO daily** (BTK inhibitor; further impairs B-cell/humoral immunity; discontinued 09/06/2023 due to disease progression).
  - **Prolonged systemic corticosteroids:** Dexamethasone 4 mg PO BID for ~1 month (abruptly stopped 2–3 days before admission due to running out; currently receiving physiologic replacement **hydrocortisone 10 mg PO QAM + 5 mg PO QPM** for adrenal insufficiency risk).
- **Current Admission (10/19/2023):** Admitted for progressive lymphadenopathy, right arm weakness, and restaging. PET/CT (10/20) showed widespread progression (musculoskeletal, retroperitoneal/pararenal, nodal, pulmonary, and T12–L4 spinal canal lesions); MRI brain/spine (10/21) showed intracranial parenchymal response but diffuse lower thoracic/lumbar leptomeningeal progression. Currently being evaluated by Cellular Therapy for **CAR-T therapy**.

### Infectious Hospital Course & Imaging
- **10/21/2023:** Neutropenic fever (Tmax 100.7°F / 38.6°C on 10/22) with ANC 0.21–0.26 K/µL and whole-blood lactate 3.6 mmol/L (cleared to 1.2 mmol/L after IV fluids; `Observation/38951`, `38932`, `38931`). Blood cultures drawn 10/21 (no growth to date); urinalysis negative; empiric **cefepime 2 g IV Q8H extended infusion** initiated.
- **10/22/2023:** New sinus tachycardia (HR up to 143) and tachypnea (RR up to 28–29). **CT Pulmonary Angiography (10/22)** was negative for pulmonary embolism but demonstrated **increased dense consolidation in the right lower lobe** (FDG-avid on 10/20 PET/CT), favored to represent **pneumonia** (lymphomatous infiltration considered less likely).
- **10/24/2023 (00:13) — Respiratory Virus & COVID-19 PCR Panel (Nasopharyngeal Swab):**
  - **SARS-CoV-2 RNA:** **DETECTED** (`Observation/38834`)
  - **Parainfluenza 4:** **DETECTED** (`Observation/38836`)
  - **Not Detected:** Influenza A (`38831`), Influenza B (`38835`), RSV (`38832`), Parainfluenza 1 (`38838`), Parainfluenza 2 (`38843`), Parainfluenza 3 (`38837`), Adenovirus (`38839`), Metapneumovirus (`38840`), Rhinovirus (`38842`).
  - *Chart Discrepancy Note:* The primary team's progress note states "Parainfluenza 3" and the nursing care plan states "influenza"; the confirmed laboratory panel is positive for **SARS-CoV-2 and Parainfluenza 4**, and negative for Influenza A/B and Parainfluenza 1–3.

### Objective Data (Latest as of 10/24/2023)
- **Vitals (10/24):** Afebrile (36.7–37.2°C / 97.0–99.0°F), BP 135–149/83–96 mmHg, HR 58–113 bpm (latest 68–88), RR 18–20/min, **SpO2 90–96% (average 93.8%, mostly 93–94%) on room air** — no supplemental oxygen requirement currently. Mild dyspnea and cough with new sputum production. On Airborne, Droplet, and Contact isolation.
- **CBC with Manual Differential (10/24 15:42):**
  - **WBC:** **0.61 K/µL** (`Observation/38808`; down from 0.86 on 10/19, 0.72 on 10/23)
  - **ANC (Seg+Band):** **0.17 K/µL** (170 cells/µL; `Observation/38810` — **profound/severe neutropenia**, down from 0.26 on 10/22, 0.19 on 10/23)
  - **ALC:** **0.33 K/µL** (330 cells/µL; `Observation/38805` — **severe lymphopenia**, down from 0.45 on 10/23)
  - **Hemoglobin:** 11.25 g/dL (`38809`) | **Hematocrit:** 34.0% (`38812`) | **Platelets:** **64.89 K/µL** (`38792`)
- **Immune Function Markers:**
  - **Quantitative immunoglobulins (IgG, IgA, IgM)** and **lymphocyte subsets (CD19/CD4/CD8)** have **not** been recently checked in the EHR (total protein low at 4.92 g/dL, albumin 2.73 g/dL, globulin 2.21 g/dL). High probability of severe hypogammaglobulinemia and B-cell aplasia given 8 doses of rituximab + ibrutinib.
- **Renal & Hepatic Function (10/24 13:12):**
  - **Renal:** Cr **0.63 mg/dL** (`38828`), BUN 15.46 mg/dL (`38827`), **eGFR 111 mL/min/1.73 m²** (`38825`, CKD-EPI 2021) — normal.
  - **Hepatic:** AST **28.86 U/L** (`38815`), ALT **37.13 U/L** (`38829`), Alk Phos 69.02 U/L (`38819`), Total Bilirubin 0.3 mg/dL (`38824`), INR 0.96 (`39031`) — normal.
  - **Other:** Na 127.39 mmol/L (`38814`), K 3.1 mmol/L (`38823`), LDH 414.22 U/L (`38818`), Procalcitonin 0.16 ng/mL (10/23, `38888`).
- **Current Antimicrobials & Active Medications:**
  - **Cefepime** 2 g IV Q8H extended infusion (started 10/21)
  - **Posaconazole** 300 mg PO BID × 1 day load (10/24), then 300 mg PO daily (mold-active prophylaxis)
  - **Atovaquone** 1500 mg PO daily with breakfast (started 10/24; PJP prophylaxis)
  - **Acyclovir** 400 mg PO BID (HSV/VZV prophylaxis)
  - **Filgrastim-sndz** 480 mcg SC QPM (started 10/24 for severe neutropenia)
  - **Hydrocortisone** 10 mg PO QAM + 5 mg PO QPM; **Lacosamide** 100 mg PO BID; **Enoxaparin** 40 mg SC Q24H; **Oxycodone** 2.5 mg PO Q6H PRN; **Benzonatate** 100 mg PO TID PRN; **Acetaminophen** 650 mg PO Q6H PRN; **Famotidine** 20 mg PO daily.

---

## 2. COVID-19 Treatment Eligibility, Clinical Reasoning & Antiviral Selection

### Immunocompromised Status & Risk of Persistent Viral Replication
This patient has **severe, multi-lineage immunocompromise**: active progressive double-hit B-cell lymphoma with marrow infiltration, recent **anti-CD20 therapy (rituximab × 8 doses)** and **BTK inhibition (ibrutinib)** resulting in profound humoral/B-cell depletion, **severe neutropenia (ANC 170/µL)**, **severe lymphopenia (ALC 330/µL)**, and recent high-dose dexamethasone. B-cell-depleted hematologic malignancy patients face a very high risk of:
1. Progression to severe lower respiratory tract COVID-19 pneumonia (already has RLL consolidation on 10/22 CTPA and borderline SpO2 90–94% on RA).
2. **Prolonged/persistent SARS-CoV-2 viral replication** (weeks to months) with intrahost viral evolution and emergence of resistant variants.
3. Delays to urgent salvage oncologic therapy (**planned CAR-T therapy**, which requires viral clearance/control prior to lymphodepletion to avoid fatal post-CAR-T COVID-19).

### Waiver of Supplemental Oxygen Criterion
Although standard inpatient remdesivir criteria prioritize patients requiring supplemental oxygen, **NIH and IDSA COVID-19 Treatment Guidelines explicitly waive the supplemental oxygen requirement for severely immunocompromised patients**. Early antiviral therapy is strongly indicated even while breathing room air.

### Antiviral Selection & Drug-Drug Interaction Analysis
1. **PREFERRED & ORDERED — IV Remdesivir:**
   - **Dosing:** **200 mg IV loading dose on Day 1** (verify MAR so Day 1 load is not duplicated if already given on 10/23), followed by **100 mg IV every 24 hours** to complete a **5-day total course** (`MedicationRequest/8eab2c72-fe99-4fdf-a5a0-c4081af61eea`).
   - **Duration Rationale:** While the primary team initially planned a 3-day course (PINETREE non-oxygen regimen), in a **hospitalized, B-cell-depleted, severely neutropenic/lymphopenic patient with RLL consolidation on CTPA**, extending to a **5-day course** is strongly recommended, with consideration of extension **up to 10 days** if there is clinical progression, worsening hypoxemia, or persistent high viral load (low Ct values).
   - **Safety & Interactions:** Normal renal function (Cr 0.63, eGFR 111) and hepatic transaminases (AST 29, ALT 37) make remdesivir safe, with **no clinically significant CYP3A4 interactions** with posaconazole, oxycodone, hydrocortisone, or lacosamide.
   - **EHR Order Gap Corrected:** Although progress notes referenced remdesivir, **no active `MedicationRequest` existed in the EHR**; this has now been ordered.
2. **AVOID — Nirmatrelvir/Ritonavir (Paxlovid):**
   - **Contraindicated/strongly discouraged due to major CYP3A4 drug-drug interactions:** Ritonavir is a potent irreversible CYP3A4 inhibitor. Co-administration with **posaconazole** (strong CYP3A4 inhibitor required for mold prophylaxis with ANC 170/µL; cannot be safely held), **oxycodone** (risk of severe respiratory depression/CNS toxicity), **hydrocortisone** (excess systemic steroid exposure), and rescue **diazepam** carries unacceptable toxicity risk. IV remdesivir also avoids erratic oral absorption given his history of malignant gastric outlet obstruction.
3. **AVOID — Molnupiravir:**
   - Lower efficacy (~30%) and mutagenic mechanism that risks promoting SARS-CoV-2 mutagenesis/resistance in an immunocompromised host with prolonged viral replication.
4. **High-Titer COVID-19 Convalescent Plasma (CCP):**
   - Authorized under **FDA EUA** for immunosuppressed patients with COVID-19, with the strongest clinical rationale in **B-cell-depleted patients (post-rituximab/ibrutinib)** unable to mount endogenous neutralizing antibodies.
   - **Recommendation:** Check blood bank availability of **contemporary high-titer CCP** (collected recently with neutralizing activity against circulating Omicron variants) and consider **1–2 units IV** as adjunctive passive immunotherapy—especially given planned CAR-T therapy requiring viral clearance. If contemporary high-titer CCP is unavailable or the patient remains stable on room air, reserve CCP for clinical worsening or persistent viral shedding (low Ct value) after 5 days of remdesivir.
5. **Systemic Corticosteroids (Dexamethasone):**
   - **Agree with holding additional dexamethasone for COVID-19** while SpO2 remains ≥92% on room air (no benefit in non-hypoxemic disease; risks impairing viral clearance and promoting bacterial/fungal superinfection in profound neutropenia). Continue physiologic **hydrocortisone 10 mg PO QAM / 5 mg PO QPM**. Reassess immediately if supplemental oxygen is required.

---

## 3. Infection Management & Co-Infection Evaluation

### Adequacy of Current Antimicrobial Coverage
- **Antibacterial (Cefepime 2 g IV Q8H extended infusion):** Appropriate first-line antipseudomonal beta-lactam for febrile neutropenia and healthcare-associated RLL pneumonia. Continue until ANC recovers >500/µL and afebrile (and complete ≥7 days for presumed bacterial pneumonia).
  - *Escalation Criteria:* Given his **indwelling dual-lumen port**, dense RLL consolidation, and right antecubital erythema/ecchymosis, if fever recurs, hemodynamics worsen, or pulmonary infiltrates progress, add **IV vancomycin** (avoid linezolid given thrombocytopenia of 65 K/µL) and obtain repeat peripheral + port blood cultures.
- **Antifungal (Posaconazole 300 mg PO BID × 1 day load, then 300 mg PO daily):** Appropriate mold-active prophylaxis for prolonged profound neutropenia. Because 10/22 CTPA showed **increased dense RLL consolidation**, **invasive fungal pneumonia (e.g., invasive pulmonary aspergillosis)** must be actively excluded with **serum Aspergillus galactomannan** and **(1→3)-β-D-glucan**. Check a **posaconazole trough level on Day 5–7** (target ≥0.7–1.0 µg/mL for prophylaxis; ≥1.0–1.25 µg/mL if treating suspected invasive mold infection).
- **PJP & HSV/VZV Prophylaxis:** **Atovaquone 1500 mg PO daily with meals** (appropriate over TMP-SMX given severe cytopenias) and **Acyclovir 400 mg PO BID** are appropriate; continue both.
- **Neutropenia Support:** **Filgrastim-sndz 480 mcg SC QPM** is appropriate to accelerate neutrophil recovery.

### Co-Infection Management (Parainfluenza Virus Type 4)
- Confirmed **Parainfluenza 4** co-infection (NOT Parainfluenza 3 and NOT Influenza; oseltamivir is **not** indicated).
- **No FDA-approved specific antiviral** exists for PIV-4. Management is **supportive care** (hydration, cough control, close oxygenation monitoring).
- **Ribavirin is NOT recommended** (no established efficacy for PIV-4, patient stable on room air, and high risk of hemolytic anemia/cytopenia toxicity).
- Assess for **hypogammaglobulinemia**; if quantitative **IgG <400 mg/dL**, **IVIG replacement** may provide supportive humoral immunity against both viral and bacterial respiratory pathogens.

### Need for Ongoing Infectious Disease Consultation
**Yes — formal ongoing ID co-management is warranted** to:
1. Follow clinical and virologic response to 5-day remdesivir (and decide on extension up to 10 days or adjunctive high-titer CCP).
2. Interpret pending fungal/microbiologic workup for the dense RLL consolidation.
3. Guide IVIG replacement if hypogammaglobulinemia is confirmed.
4. Coordinate **pre-CAR-T infectious clearance** and **test-based de-isolation** (severely immunocompromised patients can shed viable SARS-CoV-2 for ≥20 days; do **not** use standard 10-day time-based de-isolation).

---

## 4. Summary of Actionable Recommendations

1. **Antiviral Therapy (Ordered):** Administer **IV Remdesivir** (200 mg IV Day 1 load [confirm MAR to avoid duplicate load if already given 10/23], then 100 mg IV Q24H) for a **5-day total course** (`MedicationRequest/8eab2c72-fe99-4fdf-a5a0-c4081af61eea`). Extend up to 10 days if clinical progression or persistent viral replication. Monitor daily CMP (LFTs, Cr); hold if ALT >10× ULN or symptomatic hepatotoxicity. Avoid nirmatrelvir/ritonavir and molnupiravir.
2. **Convalescent Plasma:** Check blood bank availability of **contemporary high-titer COVID-19 Convalescent Plasma (1–2 units IV)** under EUA for this B-cell-depleted host; consider administration to aid viral clearance prior to CAR-T, or reserve for clinical worsening / persistent low-Ct viral shedding after Day 5.
3. **Corticosteroids:** Continue physiologic **hydrocortisone 10 mg QAM / 5 mg QPM**; hold additional dexamethasone while non-hypoxemic on room air.
4. **Antimicrobials & G-CSF:** Continue **cefepime 2 g IV Q8H**, **posaconazole 300 mg PO daily** (after load), **atovaquone 1500 mg PO daily with meals**, **acyclovir 400 mg PO BID**, and **filgrastim-sndz 480 mcg SC QPM**. Add **IV vancomycin** if fever recurs or clinical deterioration occurs.
5. **Recommended Diagnostic & Monitoring Workup:**
   - **Quantitative Immunoglobulins (IgG, IgA, IgM)** and **Lymphocyte Subsets (CD3/CD4/CD8/CD19)** → consider IVIG if IgG <400 mg/dL.
   - **Serum Aspergillus galactomannan** and **(1→3)-β-D-glucan** (for RLL consolidation + ANC 170/µL), plus **posaconazole trough** on Day 5–7.
   - **Sputum Gram stain/bacterial & fungal culture** (new productive cough) and **MRSA nares PCR**.
   - **SARS-CoV-2 PCR Ct values** and repeat testing after remdesivir completion / prior to CAR-T lymphodepletion.
   - **Verify and document drug allergies** in the EHR via Spanish interpreter.
   - **Correct chart documentation** to reflect **SARS-CoV-2 + Parainfluenza 4** (Influenza A/B and PIV-3 negative).
6. **Infection Control:** Maintain **Airborne, Droplet, and Contact precautions**; use a **test-based strategy** with Infection Prevention before discontinuing isolation.