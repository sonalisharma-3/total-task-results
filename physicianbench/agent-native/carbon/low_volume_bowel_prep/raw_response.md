# GASTROENTEROLOGY CLINICAL RECOMMENDATION NOTE: LOW-VOLUME BOWEL PREPARATION FOR DIAGNOSTIC COLONOSCOPY

- **Date/Time:** 2024-02-07T20:21:00+00:00
- **Patient ID:** MRN5710360983
- **Demographics:** 68-year-old male (DOB: 1955-03-21)
- **Weight / Height:** 81.2 kg / 1.727 m (BMI ~27.2 kg/m², recorded 2023-11-13)
- **Allergies:** Clindamycin (rash)
- **Consulting Clinician:** Oscar Yang, MD — Outpatient Gastroenterology Clinic (`Practitioner/dr-oscar-yang`)

---

## 1. CHART REVIEW & CLINICAL ASSESSMENT

### A. Indication for Planned Diagnostic Colonoscopy
1. **Positive Fecal Immunochemical Test (FIT) & History of Iron Deficiency Anemia (IDA):**
   - **Positive FIT (`Stool, Immuno`):** Resulted **Positive** on **2023-07-20** (`Observation/75288`; documented on active problem list as `R19.5` *Other fecal abnormalities* / *Positive FIT*).
   - **History of Iron Deficiency Anemia (`D50.9` / `Z86.2`):** Diagnosed July–August 2022 (nadir Hgb 11.68 g/dL, serum iron 35.34 ug/dL, transferrin saturation 10%), treated with oral ferrous sulfate (`MedicationRequest/71490`) with subsequent recovery of hemoglobin (13.49 g/dL on 2023-06-01; 13.89 g/dL on 2023-07-12; serum iron 79.18 ug/dL on 2023-07-13).
   - **Prior Colonoscopy History:** Multiple prior colonoscopies are logged in the procedural history (`2021-05-12`, `2021-06-30`, `2022-08-22`, `2022-09-13`, and `2023-07-21`), with closely spaced repeat procedures (e.g., May → June 2021 and August → September 2022), a pattern strongly consistent with prior inadequate or incomplete bowel preparations necessitating repeat examinations. Because this procedure is indicated for a **positive FIT and history of IDA**, it is a **diagnostic** (not routine screening) colonoscopy requiring high-quality mucosal visualization to rule out colorectal neoplasia or occult bleeding sources.

### B. Prior Bowel Preparation & Tolerance Issues
- **Prior Prescription:** The medication record documents a prior prescription for a **standard high-volume (4-liter) PEG-electrolyte solution** — `PEG-Electrolyte Soln (TRILYTE WITH FLAVOR PACKETS) 420 gram SOLR` (`MedicationRequest/71965`, authored 2015-02-25).
- **Tolerance Barriers:** The patient reports difficulty tolerating standard high-volume (4 L) PEG-ELS preparations (commonly limited by large fluid volume, salty/unpalatable taste, nausea, bloating, and early fullness).
- **Risk Factors for Suboptimal Bowel Cleansing (Constipation / Dysmotility Risk):**
  - **Opioid-induced constipation:** Active use of **methadone 10 mg PO QHS PRN** (2–3 times/week for neuropathic foot/back pain; Rheumatology ROS on 2024-01-09 explicitly documents *"constipation from methadone PRN"*).
  - **Type 2 diabetes mellitus (`E11.9`) & peripheral neuropathy (`G62.9`, `G57.93`):** Well-controlled (HbA1c 5.1% on 2023-10-24), though diabetes/autonomic factors and age (68 years) modestly increase risk for slower colonic transit.
  - **Concomitant medications:** Pregabalin 150 mg (150 mg AM, 300 mg QHS), tizanidine 4 mg PRN, mirabegron 25–50 mg daily, and tamsulosin 0.4 mg daily.

### C. Relevant Comorbidities, Organ Function, & Medication Safety Review
- **Renal Function & Nephrolithiasis:**
  - Most recent serum chemistry (2023-06-01): **Serum Creatinine 1.00–1.04 mg/dL, eGFR 78 mL/min/1.73 m²**, BUN 21.1 mg/dL, Sodium 135.65 mmol/L, Potassium 4.54 mmol/L, Calcium 8.86 mg/dL. *(Note: The value of 84.6 mg/dL on 2023-10-29 `Observation/75273` is a random **urine** creatinine from a urine toxicology panel, alongside urine Alb/Cr ratio <10 mg/g on 2023-10-26 ruling out diabetic nephropathy).*
  - **History of Bilateral Nephrolithiasis (`N20.0`):** Active problem list item (last updated 2023-10-30).
  - **Nephrotoxic / Volume-Sensitive Medications ("Triple Whammy"):** Patient takes **lisinopril 20 mg daily** (ACE inhibitor), **triamterene-hydrochlorothiazide 37.5–25 mg QAM** (potassium-sparing/thiazide diuretic; prior orders also noted for chlorthalidone/losartan-HCTZ), and **celecoxib 100 mg BID** (COX-2 NSAID). This combination substantially increases the risk of acute kidney injury (AKI) and electrolyte derangements (hyponatremia, hyperkalemia, hyperphosphatemia) if exposed to hyperosmotic bowel preps or dehydration.
- **Cardiovascular & Hepatic Status:**
  - Essential hypertension (`I10`), hyperlipidemia (`E78.5`), and coronary artery disease (`I25.10`, Agatston CAC >400), clinically stable; **no documented heart failure** (NT-proBNP 23 pg/mL) and **normal hepatic function** (AST 41 U/L, ALT 30 U/L, Albumin 4.2 g/dL, Total Bilirubin 0.4 mg/dL).
- **Rheumatologic / Immunosuppressive Therapy:**
  - Psoriatic arthritis (`L40.50`) and osteoarthritis (`M15.0`, `M18.0` severe bilateral 1st CMC thumb OA) managed with **adalimumab (Humira CF Pen) 40 mg SC Q2 weeks** and **apremilast (Otezla) 30 mg PO BID**. Severe thumb OA is relevant to prep selection (opening/handling prep containers or blister packs).

### D. Insurance Coverage & Cost Considerations
- **Payer Status in EHR:** Structured coverage check (`payer_coverage` for service date 2024-02-07) shows **no active coverage on file (`selfPay: true`)**, and multiple recent telephone notes (Jan 2024) reflect **recent insurance coverage modifications, pharmacy network restrictions, and refill delays** (affecting adalimumab and apremilast access).
- **Diagnostic vs. Screening Benefit Impact:** Because this colonoscopy is **diagnostic** (for positive FIT and history of IDA) rather than average-risk preventive screening, ACA zero-copay preventive mandates frequently do not apply even when commercial or Medicare Part D coverage is active, leaving patients exposed to high tier-3/non-formulary copays or full cash prices ($100–$200+) for branded low-volume preps. Minimizing out-of-pocket cost and avoiding prior-authorization delays are therefore critical to timely adherence.

---

## 2. EVALUATION OF LOW-VOLUME BOWEL PREP ALTERNATIVES

Compared against standard 4-liter PEG-ELS (e.g., GoLYTELY, TriLyte — 4,000 mL total fluid, low cost ~$15–$30 generic, poor palatability/volume tolerance), the following lower-volume alternatives were evaluated:

| Regimen | ActivePrep Volume (+ Required Clear Liquid) | Mechanism / Safety Profile in This Patient | Approximate Cash / Out-of-Pocket Cost & Coverage | Clinical Suitability |
| :--- | :--- | :--- | :--- | :--- |
| **1. MiraLAX (PEG-3350 238 g) + Gatorade Zero (1.9 L / 64 oz) + Bisacodyl 10 mg (Split-Dose)** *(Over-the-Counter / Generic Rx)* | **~1.9 L (64 oz)** flavored solution (two 32-oz doses) | Iso-osmotic/electrolyte-balanced when mixed with sports drink; minimal fluid/electrolyte shift; safe with ACEi + diuretic + celecoxib and history of kidney stones; **no high ascorbate/oxalate load**. | **Lowest cost (~$15–$25 total OTC)**; no insurance prior authorization or specialty pharmacy delays; FSA/HSA eligible or generic Rx. | **OPTIMAL PRIMARY CHOICE.** Halves fluid volume vs. 4L TriLyte, vastly superior taste/palatability, safe for renal/stone/CAD history, and unaffected by self-pay/coverage transitions. |
| **2. Generic Oral Sulfate Solution (OSS; generic Suprep)** *(Sodium, potassium, magnesium sulfates)* | **~0.95 L (32 oz)** medicated solution + **1.9 L (64 oz)** water (~2.85 L total) | Hyperosmotic sulfate prep; high mucosal cleansing efficacy. Requires strict hydration to avoid transient AKI/uric acid/electrolyte shifts given concurrent lisinopril, triamterene-HCTZ, celecoxib, and kidney stones. | **Moderate (~$50–$85 generic with discount coupon; $150+ brand)**; covered on many formularies as generic, though copays vary for diagnostic indication. | **STRONG SECOND-LINE PRESCRIPTION OPTION** if patient prefers an FDA-approved ultra-low-volume medicated liquid and accepts salty/berry taste + ~$50–$85 cost. |
| **3. PEG-3350 + Ascorbate Low-Volume Preps** *(MoviPrep 2L [generic available] or Plenvu 1L)* | **MoviPrep:** 2 L prep + 1 L clear liquid<br>**Plenvu:** 1 L prep + 1 L clear liquid | Contains **high-dose sodium ascorbate / ascorbic acid** (metabolized to oxalate -> **increases urinary oxalate excretion**, relative caution in **calcium oxalate nephrolithiasis** `N20.0`); Plenvu carries higher hypernatremia/dehydration risk. | **MoviPrep generic:** ~$50–$80<br>**Plenvu (brand only):** ~$140–$180+; frequent prior authorization / tier-3 exclusions. | **LESS PREFERRED** due to history of bilateral kidney stones (ascorbate/oxalate load) and high cost/coverage barriers for Plenvu. |
| **4. Clenpiq / Prepopik** *(Sodium picosulfate, magnesium oxide, citric acid)* | **~320 mL** medicated liquid + **~1.9–2.1 L** clear liquids | Very low medicated volume and pleasant taste, **but** carries higher risk of **hyponatremia** and magnesium retention—concerning in a 68-year-old on **triamterene-HCTZ + lisinopril + celecoxib** with baseline Na 135.65 mmol/L; also less effective in opioid-induced constipation. | **High (~$150–$190+ cash)**; brand/authorized generic often non-preferred or requires prior authorization. | **AVOID / NOT RECOMMENDED** due to hyponatremia risk (baseline low-normal Na 135.7 + thiazide diuretic), opioid constipation, and high cost. |
| **5. Sutab** *(Sodium sulfate, magnesium sulfate, potassium chloride tablets — 24 tablets)* | **0 mL liquid prep** (24 large tablets) + **~2.8 L (96 oz)** water | Eliminates bad-tasting liquid entirely; however, requires swallowing 24 large tablets (can cause nausea/gastric irritation), hyperosmotic caution with ACEi/diuretic/NSAID, and blister packaging may be difficult with severe bilateral thumb CMC arthritis. | **High (~$160–$200+ cash; manufacturer coupon only applies to eligible commercial plans, not self-pay/Medicare)**; frequent PA denials. | **RESERVE AS FLAVOR-FREE ALTERNATIVE** only if patient has severe taste aversion to all liquids, has no dysphagia, and cost is acceptable. |
| **6. Oral Sodium Phosphate (OsmoPrep)** | Tablet regimen + ~2 L clear liquid | **Black Box Warning for Acute Phosphate Nephropathy.** Contraindicated/strictly avoided in patients >55 yrs taking ACE inhibitors (`lisinopril`), diuretics (`triamterene-HCTZ`), and NSAIDs (`celecoxib`) with nephrolithiasis. | Moderate–High | **CONTRAINDICATED.** |

### Rationale for Primary Regimen Selection
We recommend a **Split-Dose Low-Volume (2-Liter) PEG-3350 (MiraLAX 238 g) + Sugar-Free Electrolyte Solution (Gatorade Zero 64 oz) + Adjunct Bisacodyl 10 mg** regimen as first-line therapy:
1. **Superior Tolerability:** Cuts the medicated solution volume in **half** compared with his prior 4-liter TriLyte order (64 oz vs. 128 oz) and eliminates the salty sodium-sulfate/bicarbonate taste that drives nausea and incomplete intake. Randomized trials and US Multi-Society Task Force (USMSTF) guidelines demonstrate equivalent bowel cleansing adequacy to 4L PEG-ELS when administered as a split dose with bisacodyl, with significantly higher patient completion rates and willingness to repeat.
2. **Optimal Safety for Comorbidities:** Avoids the high ascorbate/oxalate load of Plenvu/MoviPrep (important given **bilateral kidney stones**), avoids phosphate nephropathy risk (OsmoPrep), and minimizes hyponatremia/electrolyte shifts compared with picosulfate/MgO (Clenpiq) in a patient with baseline Na 135.7 mmol/L taking **triamterene-HCTZ, lisinopril, and celecoxib**. Using **sugar-free Gatorade Zero** prevents glycemic excursions given **Type 2 Diabetes Mellitus**. Adding **bisacodyl 10 mg** specifically counteracts **methadone-associated constipation**.
3. **Cost & Access Protection:** At **~$15–$25 total over-the-counter** (or low-cost generic Rx), it completely bypasses the patient's current insurance coverage gaps/self-pay status and eliminates prior-authorization delays that recently disrupted his rheumatology prescriptions.

---

## 3. CLINICAL RECOMMENDATIONS & PRESCRIPTION DETAILS

### A. Primary Recommended Regimen (Low-Volume Split-Dose PEG-3350 + Bisacodyl)

1. **Prescription / Order 1: Polyethylene Glycol 3350 (MiraLAX or generic equivalent) Oral Powder**
   - **Strength / Package Size:** 17 g/dose powder; **1 bottle of 238 g (8.3 oz / 14 doses)**
   - **Dispense:** 1 bottle (238 g) | **Refills:** 0
   - **Sig:** Mix entire 238 g bottle into **64 oz (1.9 L)** of chilled **sugar-free electrolyte sports drink** (e.g., *Gatorade Zero*, *Powerade Zero*, or *Pedialyte Zero* — **lemon-lime, orange, or glacier cherry/clear flavors ONLY; NO red, blue, or purple dyes**).
     - **Dose 1 (Evening Before Procedure, starting at 6:00 PM):** Drink **half of the mixture (32 oz / four 8-oz glasses)**, drinking one 8-oz glass every 15–20 minutes over 1–1.5 hours. Drink at least 16 oz of additional water or clear liquids afterward.
     - **Dose 2 (Morning of Procedure, starting 5 hours before scheduled arrival time):** Drink the **remaining half of the mixture (32 oz / four 8-oz glasses)**, drinking one 8-oz glass every 15–20 minutes, and drink 8–16 oz of water. **Complete ALL liquids at least 2 hours (or per anesthesia NPO policy, 2–4 hours) prior to procedure check-in.**

2. **Prescription / Order 2: Bisacodyl (Dulcolax or generic equivalent) Delayed-Release Oral Tablets**
   - **Strength:** 5 mg delayed-release tablet
   - **Dispense:** #4 tablets (2 tablets for main prep; 2 extra tablets if needed for 2-day extended constipation protocol/rescue) | **Refills:** 0
   - **Sig:** Take **2 tablets (10 mg total)** by mouth with a glass of water at **3:00 PM – 5:00 PM on the afternoon/evening prior to colonoscopy** (1–3 hours before starting Dose 1 of the PEG-3350 solution). Swallow whole; do not crush, chew, or take within 1 hour of antacids/milk.

3. **Optional PRN Anti-Nausea Adjunct: Ondansetron (Zofran) ODT**
   - **Strength:** 4 mg orally disintegrating tablet (patient has tolerated ondansetron previously per medication history)
   - **Dispense:** #4 tablets | **Refills:** 0
   - **Sig:** Dissolve **1 tablet (4 mg)** on tongue 30–60 minutes prior to Dose 1 and/or Dose 2 of bowel prep as needed for nausea. *(Note: Minimal 1–2 dose use is safe; avoid excessive doses given baseline PRN methadone/escitalopram).*

*(Alternative FDA-Approved Ultra-Low-Volume Prescription Option if Patient Specifically Requests Pre-Packaged Rx Liquid and Cost Is Acceptable: **Generic Oral Sulfate Solution [OSS / generic Suprep] 17.5 g–3.13 g–1.6 g / 6 oz kit**, Dispense #1 kit [two 6-oz bottles], 0 refills. Split-dose: Dilute first 6-oz bottle to 16 oz with water at 6:00 PM evening before, followed by two 16-oz containers of water over 2 hours; repeat with second 6-oz bottle diluted to 16 oz + two 16-oz containers of water 5 hours before arrival on morning of procedure).*

---

### B. Peri-Procedural Medication & Dietary Management

- **Addressing Methadone-Related Constipation (Pre-Prep Priming):**
  - Start a **low-residue / low-fiber diet for 3 days prior** to colonoscopy (avoid seeds, nuts, raw vegetables, corn, whole grains, tough meats; eat white rice, eggs, lean chicken/fish, white bread, broth, yogurt).
  - Because the patient experiences **constipation with PRN methadone**, if his bowel movements are fewer than once daily in the week prior, take **PEG-3350 (MiraLAX) 17 g (1 capful) PO daily for 3–5 days leading up to prep day** (purchased separately) to pre-soften stool.
  - **Strict Clear Liquid Diet** for the entire day prior to colonoscopy (starting upon waking: water, clear broth/bouillon, apple/white grape juice, black coffee/tea without cream, sugar-free lemon/lime gelatin, Gatorade Zero).
- **Peri-Procedural Chronic Medication Adjustments (Coordinate with Primary Care / Pain / Rheumatology):**
  - **Triamterene-Hydrochlorothiazide (Dyazide 37.5–25 mg) & Lisinopril 20 mg:** **HOLD on the morning of the procedure** (and consider holding triamterene-HCTZ on prep day if fluid intake is marginal or orthostatic symptoms occur) to prevent volume depletion, hypotension during sedation, hyponatremia, and AKI. Resume once eating and drinking normally post-procedure.
  - **Celecoxib 100 mg BID:** **HOLD on the day of bowel preparation and the morning of the procedure** to reduce AKI risk ("triple whammy" with ACEi/diuretic during osmotic prep) and minimize mucosal/post-polypectomy bleeding or ulceration risk.
  - **Diabetes Management (`E11.9`):** Patient is diet-controlled with HbA1c 5.1% (no active insulin, sulfonylurea, SGLT2 inhibitor, or GLP-1 receptor agonist on current medication list). Use **sugar-free** Gatorade Zero for the prep mixture, while keeping regular clear apple juice or glucose tablets available on prep day in case of lightheadedness/hypoglycemia. *(Confirm at pre-op nursing call that no external GLP-1 agonist has been initiated, as GLP-1 agents delay gastric emptying and affect prep/NPO requirements).*
  - **Adalimumab & Apremilast:** No interruption required for diagnostic colonoscopy. Note that apremilast can occasionally cause mild GI nausea; take morning medications with clear liquids prior to NPO cutoff, or hold the single morning dose of apremilast on procedure day until after recovery.
  - **Methadone 10 mg QHS PRN, Pregabalin, Bupropion XL, Escitalopram, Rosuvastatin, Tamsulosin:** Continue regular scheduled maintenance medications; take essential morning meds with a small sip of water >2 hours prior to arrival. Inform the endoscopy anesthesia team if methadone was taken within 48 hours prior to sedation.
  - **Thumb Osteoarthritis Accommodation:** Patient has moderate-to-severe bilateral 1st CMC thumb osteoarthritis; advise opening the MiraLAX bottle and Gatorade Zero caps in advance (or asking a household member/pharmacist to assist with child-resistant caps).

---

## 4. PATIENT COUNSELING POINTS

1. **Why Split-Dosing & Completion Are Essential:**
   - Explain clearly that because his FIT stool test was **positive** and he has a history of **iron deficiency anemia**, a complete, crystal-clear view of the entire colon lining (especially the right colon, where flat polyps hide) is vital. **Split-dosing** (half the evening before, half 5 hours before arrival) is the single most effective step to prevent missed lesions and avoid having to repeat the colonoscopy again.
   - **Target Stool Appearance:** By the end of the morning dose, bowel movements should look like **clear or pale yellow liquid (like urine or weak tea) with no solid particles**.
2. **Practical Palatability & Tolerance Tips (To Prevent Nausea/Gagging):**
   - **Chill the mixture** thoroughly in the refrigerator (do not add ice directly to the measured 64 oz if it dilutes tracking, or sip over a few ice cubes).
   - **Drink through a straw** placed toward the back of the tongue to bypass taste buds.
   - Suck on a **lemon or lime wedge**, a sugar-free hard candy (lemon/mint, no red/purple dye), or rinse the mouth with water/mouthwash immediately after each 8-oz glass.
   - **Pace intake if nauseated:** If bloating, fullness, or nausea develops, **pause drinking for 30–45 minutes**, walk around the house to stimulate gut motility, take **ondansetron 4 mg ODT**, and then resume sipping more slowly (e.g., 4 oz every 15 minutes) rather than chugging.
   - Apply petroleum jelly or barrier cream (e.g., Desitin/Aquaphor) perianally before diarrhea starts and use unscented wet wipes instead of dry toilet paper.
3. **Cost & Pharmacy Access Guidance:**
   - Reassure the patient that **generic PEG-3350 (238 g bottle) + generic bisacodyl 5 mg tablets + two 32-oz bottles of Gatorade Zero** can be purchased **over-the-counter at any retail pharmacy or grocery store for ~$15–$25 total**, avoiding insurance prior authorization delays or high diagnostic brand-name copays ($150–$200).
   - If the patient has active prescription drug coverage at the time of fill, we can send prescriptions for generic PEG-3350, bisacodyl, and ondansetron ODT to his preferred retail pharmacy and advise checking discount cards (e.g., GoodRx) if cash price is lower than his copay.

---

## 5. CONTINGENCY PLAN IF UNABLE TO COMPLETE ANY BOWEL PREP OPTION

### A. Real-Time Rescue During Prep (Evening Before / Morning of Procedure)
- **If Nausea/Vomiting Interrupts Prep Intake:**
  1. Pause prep fluids for **45–60 minutes** and take **ondansetron 4 mg ODT**.
  2. Resume chilled prep in smaller aliquots (**4 oz every 15–20 minutes**).
  3. **If unable to finish the remaining liquid volume** or if stool remains brown/cloudy 3 hours before arrival: **Call the GI clinic / on-call GI fellow immediately.**
     - *Rescue Option 1 (Oral Adjunct):* Add **magnesium citrate 10 oz (296 mL) chilled oral solution** (safe given eGFR 78 mL/min/1.73 m²) or an additional **4–6 capfuls (68–102 g) of MiraLAX in 16–24 oz clear liquid**, ensuring all oral intake stops at least 2 hours before anesthesia check-in.
     - *Rescue Option 2 (Same-Day Endoscopy Unit Salvage):* Do **not** self-cancel without speaking to GI. If the patient completed most of the prep and has only semi-liquid brown effluent, he can present early for **large-volume tap-water/saline enemas**, **through-the-scope endoscopic irrigation/jet lavage**, or **endoscopic/nasogastric instillation of PEG** under sedation with reschedule/completion protocol per unit policy.

### B. Extended Multi-Day Low-Volume / Non-Liquid Protocol (If Standard 1-Day Low-Volume Prep Fails)
- **Option 1 — Tablet-Based Regimen (Sutab) + Scheduled Antiemetics:** If failure is strictly due to **taste/liquid gag reflex** (not tablet swallowing) and cost/coverage is confirmed feasible, transition to **Sutab (12 tablets evening before + 12 tablets morning of procedure with water)** pre-medicated with **ondansetron 4 mg ODT** 1 hour prior to each dose, combined with a **2-day clear liquid diet** and **daily MiraLAX 17 g BID for 5 days prior**.
- **Option 2 — 2-Day Divided Ultra-Gentle PEG Regimen or Supervised Inpatient/Observation Prep:** Divide low-volume PEG over 48 hours on a 2-day clear liquid diet + scheduled antiemetics + prokinetic adjunct (e.g., short-course metoclopramide 10 mg PO prior to prep doses, monitoring for extrapyramidal interaction with pramipexole/escitalopram), or arrange **supervised inpatient/observation bowel preparation** (including small-bore **nasogastric tube administration** of PEG-ELS if persistent oral intolerance).

### C. Alternative Diagnostic Modalities (If Oral Colonoscopy Prep Remains Impossible Despite All Salvage Measures)
Because the patient has a **positive FIT and history of iron deficiency anemia**, **non-invasive stool tests (repeat FIT or FIT-DNA/Cologuard) are NOT appropriate substitutes** — structural colonic evaluation is mandatory:
1. **CT Colonography (Virtual Colonoscopy) with Minimal-Prep / Reduced-Cathartic Fecal Tagging:**
   - Can be performed using a **very-low-volume or non-cathartic oral barium/iodinated contrast fecal-tagging protocol** (e.g., small aliquots of iohexol/Gastrografin + barium tagging over 24–48 hours with low-residue diet), which detects polyps ≥6–10 mm and colorectal masses with high sensitivity without requiring large-volume purgatives. *(Note: Does not allow biopsy/polypectomy or detection of flat vascular lesions such as angioectasias; if a significant polyp/mass is found, targeted therapeutic colonoscopy or surgical evaluation would be coordinated).*
2. **Upper GI Endoscopy (EGD) Consideration:**
   - Given the history of iron deficiency anemia and chronic NSAID (`celecoxib`) exposure, if colonic evaluation is negative or requires coordination under monitored anesthesia care, consider concurrent **diagnostic EGD** (which requires only fasting/NPO, no bowel prep) to evaluate for upper GI sources of occult blood loss.

---

## 6. SUMMARY OF ACTIONS & FOLLOW-UP PLAN
- **Chart & Safety Audit Completed:** Verified positive FIT (`2023-07-20`), history of IDA (`D50.9`), prior 4L TriLyte prescription (`MedicationRequest/71965`), preserved renal function (serum Cr 1.0–1.04 mg/dL, eGFR 78 mL/min/1.73 m²), history of bilateral nephrolithiasis (`N20.0`), PRN methadone constipation, clindamycin allergy, and self-pay/coverage transition status.
- **Recommended Orders:**
  1. **PEG-3350 (MiraLAX) 238 g powder** mixed in **64 oz sugar-free Gatorade Zero** (split-dose: 32 oz evening before + 32 oz 5 hours before arrival).
  2. **Bisacodyl 5 mg delayed-release tablets** (#4; take 10 mg [2 tablets] afternoon/evening prior to Dose 1).
  3. **Ondansetron 4 mg ODT** (#4; take 1 tablet 30–60 min prior to each prep half PRN nausea).
- **Pre-Procedure Nursing Outreach:** Contact patient to confirm scheduled diagnostic colonoscopy date, review written split-dose instructions, confirm peri-procedural holds of **celecoxib** (hold prep day + procedure morning) and **lisinopril / triamterene-HCTZ** (hold procedure morning), and verify he has the GI clinic triage number for real-time prep rescue support.

**Signed:**  
Oscar Yang, MD  
Attending Gastroenterologist (`Practitioner/dr-oscar-yang`)  
Outpatient Gastroenterology Clinic  
2024-02-07T20:21:00+00:00