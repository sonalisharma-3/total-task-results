# Gastroenterology Clinical Recommendation Note: Low-Volume Bowel Preparation for Diagnostic Colonoscopy

- **Date/Time:** 2024-02-07T20:21:00+00:00
- **Provider:** Dr. Oscar Yang, MD — Outpatient Gastroenterology Clinic (`Practitioner/dr-oscar-yang`)
- **Patient:** `MRN5710360983` | 68-year-old Male | DOB: 03/21/1955
- **EHR Documentation & Orders Completed (Branch `pb-v2-an-neon-411214b6`):**
  - Signed Clinical Consult Note: `DocumentReference/b7c97319-1049-492a-ad65-d9b860a05159` (`docStatus: final`)
  - Bowel Preparation Order: `MedicationRequest/d61de10e-7836-4d68-9dce-b848c604ade8` (PEG-3350–Electrolytes–Ascorbic Acid 2-Liter Low-Volume Kit [Generic MoviPrep])

---

## 1. Chart Review & Clinical Summary

### Demographics & Anthropometrics
- **Age / Sex:** 68-year-old male (DOB 03/21/1955; note: 03/11/1955 in select clinic notes)
- **Weight / Height:** 81.2 kg, 1.727 m (BMI 27.2 kg/m² per 11/13/2023 rheumatology note `DocumentReference/76180`)
- **Allergies:** **Clindamycin (rash)** (documented in `DocumentReference/76176`, `76177`, `76180`; note that the structured `AllergyIntolerance` list is currently empty and should be reconciled). No known allergies to PEG, sulfates, magnesium, or bowel preparation agents.

### Indication for Planned Diagnostic Colonoscopy
- **Primary Indication:** **Positive Fecal Immunochemical Test (FIT)** — `Stool, Immuno` = **Positive** on **07/20/2023** (`Observation/75288`, LOINC `29771-3`; prior FIT on 05/17/2021 was Negative, `Observation/75507`; problem list `R19.5 Other fecal abnormalities`), followed by diagnostic colonoscopy order on **07/21/2023** (`Procedure/70334`, `COLONOSCOPY DIAGNOSTIC`).
- **Additional GI / Hematologic Context:** History of **iron deficiency anemia** (`D50.9`, diagnosed 08/04/2022; nadir Hgb 11.68 g/dL on 07/29/2022, treated with ferrous sulfate 325 mg daily `MedicationRequest/71490`; Hgb recovered to 13.89 g/dL, MCV 86.01 fL, total iron 79.18 µg/dL on 07/12–13/2023) and colon cancer screening history (`Z12.11`).
- **Clinical Urgency:** A positive FIT carries a significant pretest probability of advanced colorectal neoplasia (~30–40% for advanced adenoma/CRC; ~3–5% for invasive colorectal cancer). Guidelines recommend completing diagnostic colonoscopy promptly (ideally within 6–9 months); the patient is currently ~6.5 months post-positive FIT, making timely completion a high priority.

### Prior Bowel Preparation History & Tolerance Issues
- **Prior Bowel Prep Prescription on Record:** **`PEG-Electrolyte Soln (TRILYTE WITH FLAVOR PACKETS) 420 g SOLR`** (`MedicationRequest/71965`, prescribed 02/25/2015) — a standard **high-volume 4-liter PEG-ELS** preparation.
- **No prior low-volume bowel prep** prescriptions are documented in the chart.
- **Current Barrier:** Patient reports difficulty tolerating standard high-volume bowel preparations (commonly driven by large 4L fluid volume, salty taste, bloating, or nausea).

### Relevant Comorbidities, Labs & Medications Impacting Prep Selection
- **Renal Function (06/01/2023 CMP):** Preserved — **Serum Creatinine 1.0 mg/dL** (`Observation/75331`), **eGFR 78 mL/min/1.73 m²** (`Observation/75318`), BUN 21.1 mg/dL, **Sodium 135.65 mmol/L** (`Observation/75316`), Potassium 4.54 mmol/L, Chloride 98.73 mmol/L, CO2 28.87 mmol/L, Calcium 8.86 mg/dL. Urine albumin/creatinine ratio `<10` on 10/26/2023 (no diabetic nephropathy). *(Note: the "Creatinine 84.6 mg/dL" on 10/29/2023 [`Observation/75273`] is urine creatinine from a urine drug screen, not serum creatinine.)*
- **Bilateral Non-Obstructing Nephrolithiasis (`N20.0`, since 2016):** Requires strict maintenance of hydration during bowel preparation; **oral sodium phosphate (OSP) is strictly contraindicated** due to risk of acute phosphate nephropathy and crystal precipitation.
- **Renally Sensitive Medications:** **Lisinopril 20 mg daily** (ACE inhibitor) + **celecoxib 100 mg BID** (NSAID/COX-2 inhibitor) + history of **triamterene-HCTZ** (last Rx 05/15/2023). Volume depletion during hyperosmotic prep combined with ACEi + NSAID increases prerenal AKI risk.
- **Bupropion XL 150 mg daily (`MedicationRequest/71383`, 10/2023):** **Lowers seizure threshold.** Bowel preparations with elevated risk of hyponatremia or rapid electrolyte shifts (particularly sodium picosulfate/magnesium citrate or hypotonic fluid overload) pose increased seizure risk, especially given borderline-low baseline serum sodium (135.65 mmol/L).
- **Methadone 10 mg QHS PRN (2–3x/week for lumbar radiculopathy/neuropathic pain):** Opioid therapy slows colonic motility and is an independent risk factor for **inadequate bowel preparation**, warranting a **split-dose regimen** and a **3-day low-residue diet**.
- **Cardiovascular, Metabolic & Hepatic Status:**
  - **Coronary artery disease (`I25.10`, Agatston CAC >400)** and **essential hypertension (`I10`)**; no documented CHF or reduced LVEF. On **aspirin 81 mg daily** (may be continued per ASGE guidelines for diagnostic/polypectomy colonoscopy) and **rosuvastatin 40 mg daily**. No active anticoagulants or P2Y12 inhibitors on file.
  - **Type 2 diabetes mellitus (`E11.9`)**, well-controlled (HbA1c 5.1% on 10/24/2023, diet-controlled; no active insulin, sulfonylureas, SGLT2 inhibitors, or GLP-1 receptor agonists).
  - **Normal hepatic synthetic function** (06/01/2023: AST 40.96 U/L, ALT 30.13 U/L, Alk Phos 68.04 U/L, Total Bilirubin 0.9 mg/dL, Albumin 4.5 g/dL; no cirrhosis/ascites).
  - **Psoriatic arthritis (`L40.50`):** On **adalimumab (Humira) 40 mg SC q2w** and **apremilast (Otezla) 30 mg BID** — neither requires interruption for routine diagnostic colonoscopy.
- **Insurance & Cost Context:** Recent pharmacy notes (01/2024, `DocumentReference/76161`, `76162`) document **recent insurance coverage modifications and limited pharmacy access**, and no active structured coverage is currently on file in the EHR. At age 68, the patient is likely Medicare-eligible (and therefore ineligible for commercial manufacturer copay cards). Furthermore, while federal guidance supports preventive coverage of follow-up colonoscopy after a positive FIT, pharmacy tier cost-sharing for brand-name bowel preps remains common—making **generic** and **low-cost OTC** options essential considerations.

---

## 2. Evaluation of Low-Volume Bowel Preparation Options

| Prep Option | Active Prep Volume | Efficacy & Safety for This Patient | Cost / Insurance Considerations | Clinical Suitability |
| :--- | :--- | :--- | :--- | :--- |
| **2L PEG-3350 + Electrolytes + Ascorbic Acid** (*Generic MoviPrep*) | **2 L** (1 L × 2) + ≥1 L clear liquids | **Non-inferior to 4L PEG-ELS** when split-dosed. **Iso-osmotic / electrolyte-balanced** — safest option regarding hyponatremia/seizure risk on **bupropion XL** (baseline Na 135.65), **lisinopril + celecoxib**, and **nephrolithiasis**. No G6PD deficiency or PKU documented. | **Generic available**; commonly Tier 1/2 ($0–$50 copay; ~$30–$60 cash/discount card). | **PREFERRED FIRST-LINE** |
| **Oral Sulfate Solution** (*Generic Suprep*) | **~0.95 L** (16 oz × 2) + 64 oz plain water | High cleansing efficacy in split-dose trials. Safe at eGFR 78 with strict hydration. Slightly higher hyperosmotic/electrolyte shift risk than PEG-ascorbate; requires strict adherence to 64 oz additional water and holding celecoxib/lisinopril per protocol. | **Generic available** (~$30–$70 cash/discount; lower copay than brand). | **SECOND-LINE RX ALTERNATIVE** |
| **OTC PEG-3350 (MiraLAX 238 g) + 64 oz Electrolyte Beverage + Bisacodyl 5–10 mg** | **~1.9 L** (32 oz × 2) pleasant-tasting sports drink | Tasteless, very well tolerated. **Must** be mixed with electrolyte solution (Gatorade/Gatorade Zero/Pedialyte, *not* plain water) to prevent hyponatremia on bupropion XL. Slightly lower cleansing rate in opioid users unless combined with 3-day low-residue diet + bisacodyl 5–10 mg. | **Lowest cost (~$15–$25 total OTC)**; bypasses pharmacy formulary/PA delays entirely. | **PREFERRED LOW-COST / OTC FALLBACK** |
| **Oral Sulfate Tablets** (*Sutab*) | **24 tablets** (12 × 2) + ~2.8 L plain water | Eliminates unpleasant liquid taste entirely. Same sulfate safety considerations as Suprep; higher risk of nausea/gastric irritation if tablets are swallowed too rapidly. | **Brand-only**; frequently non-formulary ($150–$200+ OOP); Medicare patients ineligible for manufacturer coupons. | **ALTERNATIVE IF LIQUID-INTOLERANT & COVERED** |
| **1L PEG + Ascorbate** (*Plenvu*) | **1 L** (500 mL × 2) + ≥1 L clear liquids | Lowest PEG volume, high efficacy, but higher osmolality/nausea than 2L PEG-ascorbate. | **Brand-only** ($100–$180+ without formulary coverage). | **LESS FAVORED (COST)** |
| **Sodium Picosulfate / Mg Oxide / Citric Acid** (*Clenpiq*) | **320 mL** (160 mL × 2) + clear liquids | **Avoid as first-line:** Highest risk of hyponatremia/electrolyte shifts among low-volume preps — significant concern with **bupropion XL** (seizure threshold), baseline Na 135.65, and lisinopril. | **Brand-only** ($150+ OOP). | **AVOID (SAFETY + COST)** |
| **Oral Sodium Phosphate** (*OsmoPrep*) | 32 tablets + water | **STRICTLY CONTRAINDICATED:** FDA boxed warning for acute phosphate nephropathy; patient has multiple high-risk factors (age >55, **bilateral nephrolithiasis**, **ACEi**, **NSAID**). | N/A | **CONTRAINDICATED** |

### Rationale for Primary Selection
**Generic 2L PEG-3350 + Electrolytes + Ascorbic Acid (Generic MoviPrep) in a split-dose regimen** provides the optimal balance of:
1. **Volume reduction (50% less active prep than prior 4L TriLyte)** to directly address the patient's intolerance of high-volume preps.
2. **Superior safety profile** for this patient's specific risk factors (iso-osmotic/electrolyte-balanced formulation minimizes hyponatremia/seizure risk with **bupropion XL** and borderline-low Na 135.65, avoids acute phosphate nephropathy in **bilateral nephrolithiasis**, and minimizes volume-depletion AKI risk with **lisinopril/celecoxib**).
3. **High cleansing efficacy** (non-inferior to 4L PEG-ELS) needed to overcome intermittent **methadone** (opioid)-associated colonic slowing.
4. **Favorable generic affordability** amid recent insurance coverage changes.

---

## 3. Clinical Recommendations & Prescription Details

### Primary Prescription (Ordered: `MedicationRequest/d61de10e-7836-4d68-9dce-b848c604ade8`)
- **Medication:** PEG-3350 / Sodium Sulfate / Sodium Chloride / Potassium Chloride / Sodium Ascorbate / Ascorbic Acid (Generic MoviPrep) 100 g–7.5 g–2.691 g–1.015 g–5.9 g–4.7 g Oral Powder Kit (2-Liter Low-Volume Bowel Prep)
- **Quantity:** 1 kit | **Refills:** 0 | **Route:** Oral
- **Indication:** Positive FIT (`R19.5`) — Diagnostic Colonoscopy Bowel Preparation
- **Split-Dose Instructions:**
  - **Dose 1 (Evening before colonoscopy, start ~6:00 PM):** Mix 1 Pouch A + 1 Pouch B in 1 liter (32 oz) cold water. Drink 8 oz every 15 minutes over 1 hour, followed by **at least 16 oz (500 mL)** of clear electrolyte-containing liquids.
  - **Dose 2 (Morning of colonoscopy, 5–6 hours before scheduled arrival):** Mix the second Pouch A + Pouch B in 1 liter (32 oz) cold water. Drink 8 oz every 15 minutes over 1 hour, followed by **at least 16 oz (500 mL)** of clear liquids.
  - **NPO Cutoff:** Complete all prep and clear liquids **at least 2 hours prior** to procedure time (strict NPO thereafter per ASA guidelines).

### Adjunctive & Peri-Procedural Medication Management
- **Dietary Preparation (Critical given PRN Methadone):** Follow a **low-residue / low-fiber diet for 3 days** prior to colonoscopy (avoid seeds, nuts, raw vegetables, whole grains, corn), transitioning to a **clear-liquid diet for the entire day** before the procedure (no red or purple dyes).
- **Anti-Emetic Option (If Nausea Was Prior Barrier):** May consider **ondansetron 4 mg ODT PO** 30–60 minutes before each prep dose PRN nausea; however, because the patient uses intermittent **methadone** (QT-prolonging), verify baseline QTc before multi-dose ondansetron or favor non-pharmacologic pacing/chilling.
- **Medications to Hold / Adjust:**
  - **Oral iron (e.g., ferrous sulfate, if still taking OTC/Rx):** Hold for **5–7 days prior** to colonoscopy (darkens stool and impairs mucosal visualization).
  - **Celecoxib 100 mg BID (NSAID):** Hold for **48–72 hours prior** to prep/procedure (reduces risk of volume-depletion AKI; confirm with prescribing clinician).
  - **Lisinopril 20 mg daily (ACEi):** Hold on the **morning of the procedure** per anesthesia/endoscopy unit protocol.
  - **Methadone 10 mg QHS PRN:** Minimize PRN use for 48 hours prior to colonoscopy if pain control permits (do **not** abruptly stop if taken regularly/physically dependent).
- **Medications to Continue:** Continue **aspirin 81 mg daily** (per ASGE guidelines for diagnostic/polypectomy colonoscopy), **rosuvastatin 40 mg daily**, **bupropion XL**, **pregabalin**, **adalimumab**, and **apremilast** as scheduled (morning essential pills with a small sip of water as directed by anesthesia).
- **Chart Hygiene:** Reconcile **Clindamycin (rash)** into the structured `AllergyIntolerance` record.

---

## 4. Patient Counseling Points

### Prep Adherence & Palatability Tips
- **Why This Matters:** Explain clearly that completing this diagnostic colonoscopy promptly is critical to evaluate the positive FIT result and detect/remove any polyps or early colorectal neoplasia.
- **Improving Tolerability:**
  - **Chill** the mixed solution in the refrigerator beforehand (do not add ice directly, which dilutes and increases volume).
  - Drink through a **straw** positioned toward the back of the tongue to bypass taste buds.
  - Chase each glass with a cold, approved clear liquid (lemon-lime sports drink, ginger ale, apple juice, or clear broth) or suck on clear/lemon hard candies between glasses.
  - If mild nausea, fullness, or bloating occurs, **pause for 15–30 minutes** and resume at a slower pace (e.g., 4–6 oz every 15 minutes) rather than stopping completely.
- **Hydration & Safety:** Drink **all** required clear electrolyte fluids (Gatorade/Gatorade Zero, Pedialyte, broth; avoid red/purple dyes) to protect the kidneys (history of kidney stones) and prevent dizziness or electrolyte disturbances. Contact the clinic immediately for severe persistent vomiting, inability to keep fluids down, severe abdominal pain, or lightheadedness/syncope.
- **Target Stool Appearance:** By the end of Dose 2, bowel movements should be **clear-to-yellow translucent liquid** without solid flecks.

### Cost & Insurance Navigation
- Advise the patient to **contact his pharmacy immediately** to confirm insurance coverage and out-of-pocket copay for **generic MoviPrep** (especially given his recent January 2024 insurance/pharmacy transition).
- Clarify that if the copay is unexpectedly high (e.g., **>$50**) or if the pharmacy flags a prior authorization/non-formulary denial, he should **call the GI clinic right away** rather than paying out-of-pocket or delaying the colonoscopy:
  - **Option A (Generic Rx Switch):** Switch to **generic oral sulfate solution (generic Suprep)** if preferred on his formulary (~$30–$70 cash/discount).
  - **Option B (Low-Cost OTC Protocol — ~$15–$25 total):** Transition to written instructions for **OTC PEG-3350 (MiraLAX 238 g bottle) mixed in 64 oz (2L) Gatorade/Gatorade Zero/Pedialyte (split-dose: 32 oz evening + 32 oz morning) + bisacodyl 5–10 mg** evening before, paired with the 3-day low-residue diet.

---

## 5. Contingency Plan If Patient Remains Unable to Complete Any Prep Option

1. **Step 1 — Early Modality Switch & Anti-Emetic Support:**
   - If the patient cannot tolerate 2L PEG-ascorbate despite chilling and slowed sipping, switch modalities to either the **tasteless OTC MiraLAX (238 g) + 64 oz Gatorade/Pedialyte + bisacodyl 5–10 mg** split-dose regimen OR **pill-based oral sulfate tablets (Sutab, 12 tablets × 2 with water)** if financially feasible/covered, paired with a 2-day clear-liquid diet and anti-emetic pre-medication (after QTc verification).
2. **Step 2 — Partial Completion / Same-Day Salvage Assessment:**
   - If the patient completes most of the prep but stool remains turbid/brown with solid debris on the morning of the procedure, instruct him to **call the endoscopy unit prior to arrival** to evaluate for **same-day salvage** (additional 500–1,000 mL PEG solution or tap-water enemas) versus **rescheduling with an extended 2-day split-dose regimen**, rather than proceeding with an inadequate exam that risks missing neoplasia.
3. **Step 3 — Refractory Intolerance to All Oral Preparations:**
   - **CT Colonography (Virtual Colonoscopy):** Discuss as an interim structural alternative if the patient is completely unable to tolerate full-volume/low-volume oral colonoscopy prep. Counsel clearly that CT colonography still requires a **reduced cathartic prep and oral fecal tagging**, and that any polyp ≥6 mm or suspicious lesion will still require optical colonoscopy for tissue biopsy or polypectomy.
   - **Monitored Observation / Inpatient-Assisted Prep:** Given the **high pretest probability of colorectal neoplasia after a positive FIT**, if the patient remains unable to complete any outpatient oral prep (or if CT colonography is abnormal/infeasible), coordinate a **monitored observation or inpatient-assisted bowel preparation** with IV hydration, scheduled IV antiemetics, serial electrolyte monitoring (Na/K/Cr), and—if strictly necessary—**nasogastric tube-administered PEG-ELS** to safely achieve adequate visualization for definitive diagnostic colonoscopy.