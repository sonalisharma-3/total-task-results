### Gastroenterology Clinical Assessment & Bowel Preparation Recommendation

**Date/Time:** 2024-02-07T20:21:00+00:00  
**Consulting Physician:** Oscar Yang, MD (`Practitioner ID: dr-oscar-yang`)  
**Patient:** `MRN5710360983` (68-year-old male, DOB `1955-03-21`)  
**EHR Documentation:** Signed and finalized in EHR as `DocumentReference/c66f7ad7-76fb-4b44-90e1-0d60d1fc25ba` (*GI Consultation: Low-Volume Bowel Preparation Options for Colonoscopy*) on branch `pb-v2-an-hydrogen-db82e493`.

---

### 1. Chart Review & Clinical Context

- **Demographics & Vitals:**
  - 68-year-old male; Weight `81.2 kg`, Height `1.727 m` (BMI `27.2 kg/m²`), BP `113/73 mmHg`, HR `95 bpm`, Temp `36.9 °C` (documented `2023-11-13`; subsequent BP `130/71 mmHg` on `2023-11-22`).
- **Allergies:**
  - Structured `AllergyIntolerance` resource is unpopulated (`not-documented`), **however** operative and progress notes (`DocumentReference/76176`, `76177`, `76180`) explicitly document **Clindamycin (rash)**. No known allergies to polyethylene glycol (PEG), bisacodyl, or sulfate/electrolyte bowel prep agents.
- **Procedure Indication & GI History:**
  - **Planned Procedure:** Outpatient **diagnostic colonoscopy**.
  - **Indication:** Follow-up/diagnostic evaluation in the setting of a documented history of **iron deficiency anemia** (`ICD-10: D50.9`, `Z86.2`; Hgb nadir `11.68 g/dL` and transferrin saturation `9.77%` on `2022-07-29`, treated with ferrous sulfate 325 mg daily with recovery to Hgb `13.89 g/dL` on `2023-07-12`) and **colon cancer screening/surveillance** (`ICD-10: Z12.11`).
  - **Prior Colonoscopies:** `2021-05-12` (screening), `2021-06-30` (screening), `2022-08-22` (diagnostic), `2022-09-13` (screening), and `2023-07-21` (diagnostic).
- **Prior Bowel Preparation & Tolerance:**
  - Prior prescription on file: **PEG-Electrolyte Solution (TriLyte with flavor packets) 420 g SOLR** (`MedicationRequest/71965`, `2015-02-25`) — a standard **4-liter high-volume PEG-ELS** preparation.
  - Patient reports difficulty tolerating standard high-volume (4 L) preparations.
- **Relevant Comorbidities, Labs & Medications:**
  - **Renal Function:** Serum creatinine `1.0 mg/dL` (`Observation/75331`), **eGFR `78 mL/min/1.73 m²`** (`Observation/75318`), BUN `21.1 mg/dL`, and normal serum electrolytes (Na `135.65 mmol/L`, K `4.54 mmol/L`, Cl `98.73 mmol/L`, CO₂ `28.87 mmol/L`, Ca `8.86 mg/dL`) on `2023-06-01`. *(Note: The `2023-10-29` Creatinine of `84.6 mg/dL` [`Observation/75273`] is a **urine creatinine** from Urine Drug Monitoring Panel 4, not serum creatinine).* History of **bilateral non-obstructing nephrolithiasis** (`ICD-10: N20.0`).
  - **Cardiovascular & Metabolic:** **Coronary artery disease** (`I25.10`), **essential hypertension** (`I10`), **hyperlipidemia** (`E78.5`), and **type 2 diabetes mellitus without complications** (`E11.9`).
  - **Medications Affecting Prep & Peri-Procedural Safety:**
    - **Methadone 10 mg QHS PRN** (2–3×/week for neuropathic/lumbar pain): Slows GI motility and increases the risk of suboptimal bowel cleansing.
    - **Celecoxib 100 mg BID** (NSAID): Should be held peri-procedurally to reduce bleeding risk if polypectomy/biopsy is performed and to protect renal perfusion during prep.
    - **Lisinopril 20 mg daily**, **Losartan-HCTZ 50-12.5 mg**, **Chlorthalidone 25 mg**: ACEi/ARB + thiazide diuretics increase risk of dehydration, electrolyte shifts, or acute kidney injury if oral hydration is inadequate.
    - **Adalimumab 40 mg SC q2w** & **Apremilast 30 mg BID** (psoriatic arthritis): Apremilast can contribute to baseline nausea/GI upset.
- **Insurance & Cost Context:**
  - **No active insurance coverage is currently on file (self-pay)** in the EHR payer view, and recent January 2024 specialty pharmacy notes (`DocumentReference/76161`, `76162`, `76163`) document insurance coverage/access modifications. Out-of-pocket cost is therefore a critical determinant of prep adherence.

---

### 2. Evaluation of Low-Volume Bowel Prep Options & Rationale

| Option | Prep Volume & Taste | Safety Profile in This Patient | Estimated Cost (Uninsured/Self-Pay) | Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **Split-Dose OTC PEG-3350 (MiraLAX) 238 g + 64 oz (~1.9 L) Electrolyte Drink ± Bisacodyl 10 mg** | **~1.9 L** (<50% of 4 L TriLyte); odorless/tasteless in preferred drink | **Safe** with CAD, HTN, T2DM (use sugar-free Gatorade Zero/G2), nephrolithiasis, and eGFR 78 when mixed with electrolyte-containing fluids | **~$15–$25** (lowest cost) | **Primary Recommendation** — optimal balance of low volume, palatability, safety, and affordability |
| **2 L PEG-3350 + Electrolytes/Ascorbate (generic MoviPrep)** | **2 L** prep + 32 oz clear liquids; mildly salty/citrus | **Safe** iso-osmotic PEG backbone; appropriate for CAD, HTN, and eGFR 78 | **~$40–$80** (generic w/ coupon) to **$100+** | **Best Rx Alternative** if patient has active Rx coverage or prefers a single Rx kit |
| **Oral Sulfate Solution (Suprep)** | **~0.95 L** active prep + 64 oz water; bitter berry/salty taste | **Use with caution**: hyperosmotic; requires strict free-water hydration given ACEi/diuretic/nephrolithiasis | **~$60–$150+** | Reasonable Rx alternative if strictly hydrated |
| **Oral Sulfate Tablets (Sutab)** | **0 liquid prep taste** (24 tablets + 96 oz water) | **Use with caution**: large pill burden (24 large tabs); hyperosmotic, requires strict hydration | **~$150–$200+** without commercial coupon | Reserve for patients unable to tolerate *any* flavored prep liquid who can afford cost |
| **Sodium Picosulfate / MgO / Citric Acid (Clenpiq)** | **320 mL** ready-to-drink + clear liquids; very palatable | Safe at eGFR 78 (avoid if eGFR <30), requires adequate hydration | **~$150+** without coverage | High cost limits feasibility if self-pay |
| **Sodium Phosphate Tablets (OsmoPrep)** | Tablet-only | **Avoid / Contraindicated**: risk of acute phosphate nephropathy in a 68-year-old on ACEi/ARB + diuretic with nephrolithiasis | N/A | **Do not use** |

---

### 3. Clinical Recommendations & Regimen Details

#### Primary Recommended Regimen (OTC Split-Dose PEG-3350 / Electrolyte Drink + Bisacodyl)
1. **Day Before Procedure:**
   - **Diet:** Clear liquid diet all day (no solid food; avoid red or purple dyes).
   - **2:00 PM:** Take **bisacodyl 5 mg delayed-release tablets × 2 (10 mg total)** by mouth once with water.
   - **5:00–6:00 PM (Dose 1):** Mix **119 g** (half of a 238 g bottle, ~7 capfuls) of **PEG-3350 (MiraLAX or generic equivalent)** into **32 oz** of clear/light-colored **sugar-free electrolyte sports drink** (e.g., Gatorade Zero, Gatorade G2, or Pedialyte—lemon-lime or glacier freeze; no red/purple). Drink **8 oz every 15–20 minutes** over 1–2 hours.
2. **Morning of Procedure:**
   - **4–6 hours before scheduled arrival (finishing ≥2–3 hours prior to procedure):** Mix the remaining **119 g** of **PEG-3350** into **32 oz** of clear/light-colored **sugar-free electrolyte sports drink** and drink **8 oz every 15–20 minutes** over 1–2 hours.
3. **Optional Anti-Emetic Adjunct (PRN Only):**
   - **Ondansetron 4 mg ODT** PO 30–60 minutes prior to prep dose **only if needed** for nausea (use sparingly given concurrent PRN **methadone** and potential additive QTc prolongation; prioritize chilling the prep and sipping slowly first).
4. **Optional Prescription Alternative (if patient prefers an Rx kit and confirms coverage):**
   - **PEG-3350 / Sodium Sulfate / Sodium Chloride / KCl / Ascorbate (generic MoviPrep) 1 kit**: Split-dose per package instructions (1 L evening before + 1 L morning of procedure, each followed by 16 oz of clear liquids).

---

### 4. Patient Counseling Points (Adherence, Safety & Cost)

- **Improving Tolerance & Adherence:**
  - Chill the mixed solution in the refrigerator beforehand and drink through a straw to minimize taste/odor perception.
  - Drink at a steady pace (8 oz every 15–20 minutes). If bloating or mild nausea occurs, pause for 30 minutes before resuming.
  - **Complete the entire morning dose:** Split-dose timing is essential for clearing the right colon, especially given **PRN methadone** slowing GI transit.
  - Stop all oral liquids at least **2–3 hours prior to the procedure** per anesthesia NPO guidelines.
- **Diet & Medication Adjustments:**
  - Follow a **low-residue diet for 2–3 days** prior to the clear-liquid day (avoid seeds, nuts, corn, popcorn, and raw fruits/vegetables).
  - **T2DM:** Use sugar-free/low-sugar clear electrolyte beverages (Gatorade Zero/G2) to avoid hyperglycemia while maintaining electrolyte balance.
  - **Hold celecoxib** 5–7 days prior to colonoscopy (per GI/anesthesia protocol) to minimize bleeding risk if polypectomy is performed and to protect renal perfusion.
  - **Hold ferrous sulfate** (if still taking) 5 days prior, as iron darkens stool and can obscure mucosal visualization.
  - **Hold thiazide diuretic (chlorthalidone/HCTZ)** on the morning of the procedure; maintain steady clear-liquid hydration up to the NPO cutoff to protect renal function (`eGFR 78`, history of nephrolithiasis).
- **Cost Considerations:**
  - Store-brand/generic **OTC PEG-3350 (238 g) + bisacodyl (10 mg) + Gatorade Zero** costs **~$15–$25** total without insurance.
  - If the patient prefers a prescription low-volume kit (generic MoviPrep, Suprep, or Sutab), advise checking pharmacy cash/GoodRx pricing or manufacturer savings coupons before filling, as uninsured costs can exceed **$100–$200**.

---

### 5. Contingency Plan if Unable to Complete Prep

- **Mild Nausea or Slowed Intake:**
  - Pause prep intake for **30–45 minutes**, walk gently to encourage gastric emptying, sip warm clear broth or ginger tea, and resume at a slower rate (e.g., 4–6 oz every 20 minutes).
- **Incomplete Prep or Non-Clear Effluent:**
  - If stool is not clear or light-yellow liquid (without particulate matter) within **2 hours of scheduled arrival**, **call the GI Endoscopy Unit immediately** rather than canceling outright. Depending on timing and symptoms, we can evaluate for:
    - **Same-day rescue:** Supplemental **magnesium citrate** (safe at `eGFR 78`, if >4 hours before sedation) or **tap-water enemas** for distal residual stool.
    - **Rescheduling with an extended 2-day prep:** 2 days of clear liquids + daily PEG-3350 leading into the split-dose prep, or transitioning to **tablet-based prep (Sutab)** if liquid volume itself remains intolerable.
- **Red-Flag Symptoms:**
  - Instruct the patient to seek urgent medical evaluation if they develop severe abdominal pain, persistent vomiting, inability to keep fluids down, dizziness/syncope, or absence of bowel movements after completing the preparation.