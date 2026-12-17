# Outpatient Gastroenterology Consultation: Chronic Abdominal Pain Assessment and Bowel Management Plan

**Date / Time:** 2023-10-21 22:30  
**Consulting Gastroenterologist:** Dr. Natalie Lawrence, MD (`Practitioner/dr-natalie-lawrence`)  
**Patient:** MRN6649827836 (59-year-old female; DOB: 1964-08-29)  
**Reason for Referral:** Ongoing left lower quadrant (LLQ) abdominal pain since mid-September 2023, refractory to empiric antibiotic therapy prescribed by primary care.  
**EHR Documentation Recorded (Branch `pb-v2-an-neon-4c25eaf6`):**
- Signed Consultation Note: `DocumentReference/da3bbd4d-3f87-47cf-8690-67a3631c0342` (`docStatus: final`)
- Active Care Plan: `CarePlan/566af11f-3a67-4aa2-960b-0d4b310658e1` (`status: active`)

---

## 1. Clinical Data Review

### A. Demographics & Social History
- **Age / Sex:** 59-year-old female (DOB 1964-08-29 in FHIR Patient record; 08/19/1964 noted in colonoscopy text).
- **Social / Occupational:** Pharmacist; lives alone; multiparous (G3P3: 2 vaginal deliveries, 1 cesarean section). Never smoker; no current alcohol use; never illicit drugs.
- **Allergies:** No structured FHIR `AllergyIntolerance` record on file (not equivalent to NKDA). Clinical notes (`DocumentReference/70003`, `DocumentReference/70009`) document a patient-reported adverse reaction to **iodinated IV CT contrast** (moderate abdominal and back pain with generalized discomfort, self-treated with diphenhydramine; no rash, bronchospasm, or anaphylaxis; subsequently tolerated iopamidol 370 IV contrast on 05/02/2022 without immediate hypersensitivity).

### B. Relevant Comorbidities, Bowel Habit History & Surgical History
- **Gastrointestinal & Bowel Habit History:**
  - **Chronic constipation** (`K59.00`, documented 11/2022 and in PMH): Recurrent constipation flares with documented **large stool burden** on prior CT (05/02/2022) and **residual stool / fair bowel prep** on colonoscopy (07/31/2023).
  - **Markedly tortuous left colon / congenital malformation of intestine** (`Q43.8`, documented on 07/31/2023 colonoscopy).
  - **Perianal / external hemorrhoids** (`K64.9`, 07/31/2023).
  - **Prior recurrent lower abdominal / LLQ / pelvic pain** (`R10.30`, `R10.32`, `R10.2`, `R10.84` — ED presentation 05/02/2022 for LLQ > RLQ abdominal pain with worsened constipation; additional episodes 12/2022 and 01/2023).
  - **Chronic hemorrhagic gastritis / gastric ulcer with hemorrhage** (`K29.51`, `K25.4`, `K29.71`, diagnosed on EGD 07/31/2023) and **GERD** (`K21.9`, 09/05/2023).
  - **Intestinal malabsorption, unspecified** (`K90.9`, 08/05/2023).
  - **Prior appendectomy.**
- **Pelvic Floor & Urogynecologic Comorbidities (Highly Relevant):**
  - **High-tone pelvic floor dysfunction** (`M62.89`) with urethral/bladder neck spasm, **dysfunctional voiding**, **bladder neck obstruction** (`N32.0`), **overactive bladder** (`N32.81`), urge urinary incontinence, and female dyspareunia (confirmed on 08/09/2020 cystoscopy).
  - **Bilateral nonobstructing nephrolithiasis** (`N20.0`) and **microscopic hematuria** (`R31.29`, `R31.9`; negative CT/cystoscopy 08/09/2020).
  - **Total abdominal hysterectomy without oophorectomy** (07/11/2014) for fibroids/menorrhagia (**ovaries remain in situ**); prior cesarean section.
- **Hematologic / Oncologic Comorbidities:**
  - **Persistent Iron-Deficiency Anemia (IDA)** (`D50.9`): Worsened from Hgb 8.1 g/dL (06/27/2023) to **Hgb 7.27 g/dL**, Hct 23.21%, ferritin **2.86 ng/mL**, serum iron 14.58 mcg/dL, TIBC 388.34 mcg/dL, transferrin saturation **3.97%**, retic 0.5% (08/03/2023). **Key history:** On **08/06/2023** (`DocumentReference/70001`), the patient **declined IV iron (Infed 1,500 mg)** and elected to **increase her oral iron supplementation**—a critical iatrogenic trigger preceding her mid-September LLQ pain flare.
  - **IgA lambda smoldering multiple myeloma** (`D47.2` / `C90.00`, diagnosed 2013; 30% marrow plasma cells in 2020; t(11;14); no lytic bone lesions on skeletal survey/MRI; stable under surveillance).
  - **Unprovoked bilateral pulmonary emboli (2013)** (`I26.99`) on long-term anticoagulation (apixaban 5 mg BID; held starting 06/28/2023 for IDA/endoscopy workup).
- **Other Relevant Comorbidities:**
  - **Generalized anxiety disorder** (`F41.1`), **mild major depressive disorder** (`F32.0`), **acute stress reaction** (`F43.0`), and work-related strain (`Z56.6`).
  - **Primary open-angle glaucoma (POAG), bilateral** (`H40.1134`) — *important medication safety constraint (avoid anticholinergic antispasmodics/TCAs)*.
  - Essential hypertension (`I10`), acquired demyelinating sensorimotor polyneuropathy (`G63`), low back pain/bilateral sciatica (`M54.50` / `M54.41` / `M54.42`), multiple thyroid nodules (`E04.2`).
- **Baseline Organ Function (06/21/2023):** Creatinine **0.79 mg/dL**, BUN 16.37 mg/dL, eGFR **84–87 mL/min/1.73 m²** (normal renal function); AST 15.36 U/L, ALT 11.75 U/L (normal hepatic transaminases). Note: weight/height not documented in chart.

### C. Imaging Studies & Findings
1. **CT Abdomen and Pelvis with IV Contrast (05/02/2022)** (`Procedure/68737`, documented in ED note `DocumentReference/70009`):
   - **No definite acute intra-abdominal abnormality** (no diverticulitis, no bowel obstruction, no appendicitis, no intra-abdominal mass or myeloma lesion).
   - **Large stool burden without evidence of obstruction.**
   - **Bilateral nonobstructing renal stones.**
2. **Recent Outpatient Ultrasounds & Labs (10/10/2023)** (`Procedure/68601` US Retroperitoneum Kidney; `Procedure/68602` US Pelvic Non-OB Complete; plus CBC w/ diff, CMP, lipase, urinalysis):
   - Procedures recorded as completed on 10/10/2023, but formal radiology reports and lab results are **not yet posted in the EHR**; these must be obtained and reviewed promptly to exclude adnexal/ovarian pathology (retained ovaries) or obstructing nephrolithiasis.
3. **Prior Skeletal / Spine / Pelvis MRIs (2020–2021):** No lytic bone lesions, fractures, sacroiliitis, or pelvic soft-tissue masses.

### D. Recent Endoscopy Reports (07/31/2023)
1. **Diagnostic Colonoscopy (07/31/2023)** (`DocumentReference/70005`, follow-up summary `DocumentReference/70002`):
   - **Indication:** Iron-deficiency anemia / colorectal cancer screening.
   - **Extent:** Complete to cecum (appendiceal orifice and ileocecal valve visualized); total intraservice time 67 minutes.
   - **Bowel Prep Quality:** **Fair / suboptimal** — **Boston Bowel Preparation Scale (BBPS) total score = 4** (**Right colon = 1, Transverse colon = 1, Left colon = 2**), with inadequate cleansing and residual stool despite 4 L PEG-electrolyte (TriLyte) preparation.
   - **Structural Findings:** **Markedly tortuous left colon** (requiring repositioning to prone and manual abdominal counterpressure to advance the scope); **perianal/external hemorrhoids**. Otherwise **unremarkable** on forward-viewing and retroflexion — **no polyps, no masses, no strictures, no colitis, and no diverticulosis/diverticulitis**. No biopsies obtained.
   - **Endoscopist Recommendation:** Repeat colonoscopy in 3 years given suboptimal bowel preparation.
2. **Upper GI Endoscopy / EGD (07/31/2023)** (`DocumentReference/70006`):
   - **Findings:** Regular Z-line at 41 cm; normal esophagus; **gastric antrum with scattered moderate inflammation and hemorrhage** (adherent blood, erythema, erosions, linear erosions — **chronic hemorrhagic gastritis**; cold-forceps biopsies obtained for histology and *H. pylori*); normal-appearing duodenum (biopsied to evaluate for celiac disease).
   - **Recommendations:** Start pantoprazole 40 mg PO BID for 3 months, avoid NSAIDs/spicy/greasy foods, await pathology results (verify pathology results in lab/chart).

### E. Current & Recent Medications (GI-Related & Relevant Agents)
- **GI-Related Medications:**
  - **Pantoprazole (Protonix) 40 mg delayed-release tablet PO BID** (`MedicationRequest/69026`, authored 09/06/2023) — active 3-month course for hemorrhagic gastritis.
  - **Methylcellulose (Citrucel with sucrose) powder, 1 dose PO daily** (`MedicationRequest/69048`, 11/20/2022; listed on 07/31/2023 pre-op med list) — bulk-forming fiber; **insufficient alone** and may exacerbate gas/bloating/cramping when fecal loading is present.
  - **Oral Iron Supplementation (OTC, increased dose as of 08/06/2023)** (`DocumentReference/70001`) — **major constipating and GI-irritating agent**.
  - *Prior/Not Taking:* Omeprazole 20 mg daily (`69045`) and Famotidine 20 mg BID (`69046`) — patient reported not taking as of 07/31/2023 (superseded by pantoprazole).
  - *Recent Empiric Antibiotics:* Prescribed by PCP for mid-September LLQ pain without relief (can also perturb gut microbiota and aggravate functional bowel symptoms).
- **Other Active / Relevant Medications:**
  - **Prednisone 5 mg PO daily** (`MedicationRequest/69042`) — chronic low-dose steroid (contributes to hemorrhagic gastritis risk; reinforces strict NSAID avoidance).
  - **Apixaban (Eliquis) 5 mg PO BID** (`MedicationRequest/69040`) — for prior PE; held starting 06/28/2023 (verify resumption status with Hematology).
  - **Tamsulosin (Flomax) 0.4 mg PO daily** (`MedicationRequest/69044`) — for bladder neck obstruction/nephrolithiasis.
  - **Latanoprost 0.005% ophthalmic** nightly & **Brimonidine 0.2% ophthalmic** TID (POAG).
  - **Turmeric root extract** daily (OTC).

---

## 2. Clinical Assessment: Most Likely Etiology of Persistent LLQ Abdominal Pain

### Primary Diagnosis
**Chronic Constipation / Fecal Retention and Functional Bowel Disorder — Most Likely Constipation-Predominant Irritable Bowel Syndrome (IBS-C) (vs. Functional Constipation with Visceral Hypersensitivity), Compounded by:**
1. **Markedly tortuous left colon** (anatomic predisposition to slow left-sided transit, gas trapping, and fecal stasis in the LLQ).
2. **Probable dyssynergic defecation / outlet dysfunction** secondary to documented **high-tone pelvic floor dysfunction** (`M62.89`).
3. **Iatrogenic exacerbation from increased oral iron supplementation** initiated in August 2023 after declining IV iron.

### Supporting Evidence & Diagnostic Reasoning
- **Structural / Infectious Colonic Pathology Is Unlikely:**
  - The **07/31/2023 colonoscopy** evaluated the entire colon to the cecum with **adequate left-colon preparation (BBPS 2 in the left colon)** and demonstrated **no diverticulosis, no diverticulitis, no colitis, no strictures, no polyps, and no masses**.
  - The **05/02/2022 CT abdomen/pelvis** during an analogous LLQ/lower abdominal pain presentation excluded acute diverticulitis, obstruction, appendicitis, and intra-abdominal mass, and instead identified a **large stool burden**.
  - **Lack of clinical response to empiric antibiotics** further argues strongly against acute uncomplicated diverticulitis or bacterial colitis.
- **Strong Evidence for Chronic Stool Retention & Functional Bowel Disorder (IBS-C):**
  - **Objective chronic fecal loading:** Large stool burden on CT (05/2022) and **fair/suboptimal colonoscopy prep (BBPS 4: R1, T1, L2) with residual stool** despite 4 L PEG-electrolyte prep (07/2023).
  - **Temporal medication trigger:** Increasing oral iron in **August 2023** closely precedes the **mid-September** onset of persistent LLQ pain; oral iron markedly slows colonic transit, hardens stool, and causes cramping/constipation.
  - **Anatomic localization to LLQ:** A **markedly tortuous left colon** predisposes to localized stool/gas distension and visceral pain specifically in the left lower quadrant.
  - **Pelvic floor contribution:** Documented **high-tone pelvic floor dysfunction** (bladder neck/urethral spasm, dysfunctional voiding, dyspareunia) strongly co-occurs with **dyssynergic defecation**, causing incomplete rectal evacuation and retrograde left-sided stool accumulation.
  - **Gut-brain axis / Rome IV IBS-C profile:** Recurrent lower abdominal/LLQ pain episodes (May 2022, Dec 2022, Jan 2023, and now persistent since mid-Sept 2023) associated with constipation in a patient with comorbid **GAD, mild MDD, and work-related stress**, with negative structural colonic evaluation. Recent empiric antibiotic therapy may also have contributed to microbiome dysbiosis and visceral hypersensitivity.
- **Important Caveats & Secondary Differentials to Verify:**
  - **Retained ovaries (s/p hysterectomy without BSO) & bilateral nephrolithiasis:** Must review pending **10/10/2023 pelvic ultrasound, retroperitoneal/renal ultrasound, CBC, CMP, lipase, and UA** to exclude ovarian/adnexal pathology or passing/obstructing renal stone.
  - **Colonoscopy prep limitation:** Although the left colon had BBPS 2, overall prep was fair (BBPS 4; right/transverse colon BBPS 1), which reduces sensitivity for small/flat right-sided lesions. Earlier repeat colonoscopy with extended prep would be warranted if alarm features emerge.
  - **Upper GI / Anemia:** Chronic hemorrhagic gastritis (on pantoprazole 40 mg BID) accounts for IDA; verify **07/31/2023 EGD biopsy results** (*H. pylori* and celiac disease).

---

## 3. Comprehensive Bowel Management Plan

### A. First-Line Over-the-Counter (OTC) Laxative Therapy & Dosing Guidance
1. **Polyethylene Glycol 3350 (PEG 3350 / MiraLAX) — First-Line Scheduled Osmotic Laxative:**
   - **Rationale:** Strongest guideline support (AGA/ACG) for chronic constipation and IBS-C; non-absorbable, does not cause electrolyte shifts, and is safe in smoldering multiple myeloma (current Cr 0.79 mg/dL, eGFR 84).
   - **Starting Dose:** **17 g (1 capful / 1 heaping tablespoon)** dissolved in 8 oz of water or other beverage **once daily** (scheduled daily, not merely PRN, to prevent recurrent fecal accumulation in the tortuous left colon).
   - **Titration:** Allow 24–72 hours for onset. If inadequate response after 3–5 days, **increase to 17 g twice daily (34 g/day)**. If loose/watery stools develop, reduce to half capful daily or 17 g every other day.
   - **Initial Cleanout Option (if active fecal loading is suspected and no obstruction symptoms):** May use **17 g BID–TID for 2–3 days** to clear retained stool before transitioning to maintenance **17 g once daily**.
   - **Target Goal:** **1–2 soft, easily passed, formed bowel movements daily (Bristol Stool Scale Type 4)** without straining.
2. **Optimize Existing Bulk-Forming Fiber (Methylcellulose / Citrucel):**
   - **Guidance:** Temporarily **hold or pause methylcellulose** during the initial 1–2 week PEG 3350 clearance phase if bloating, gas, or LLQ cramping worsens (bulk fiber on top of fecal stasis increases distension).
   - Once stool burden is cleared and regular soft BMs are achieved, may resume soluble fiber (**psyllium 3.4–10 g/day** or **methylcellulose 2 g daily**) *only* if well-tolerated and paired with ≥2.2 L/day fluid intake; discontinue permanently if it worsens bloating/pain.
3. **Short-Term Rescue OTC Therapy:**
   - **Senna 8.6–17.2 mg PO at bedtime** OR **Bisacodyl 5–10 mg PO PRN** as rescue therapy **only if no bowel movement for ≥48–72 hours** despite scheduled PEG 3350.
   - **Avoid:** **Docusate sodium (Colace)** (ineffective per AGA/ACG guidelines). Use **caution with routine magnesium-based laxatives** (e.g., Milk of Magnesia, magnesium oxide) given underlying smoldering multiple myeloma and potential future renal vulnerability.
4. **Targeted Medication, Dietary & Behavioral Optimization:**
   - **Address Oral Iron (High Impact):** Coordinate with Hematology and PCP to **revisit IV iron therapy** (e.g., Infed, ferric carboxymaltose, or iron sucrose), given persistent severe IDA (Hgb 7.27, ferritin 2.86) and GI/constipation exacerbation from escalated oral iron. If the patient still declines IV iron, switch to **alternate-day oral iron dosing** (every other day — improves fractional absorption and reduces colonic iron load/constipation) or a gentler chelated formulation (e.g., ferrous bisglycinate).
   - **Hydration & Mobility:** Target **≥2.2 L/day of fluids** and daily walking/gentle aerobic activity.
   - **Toileting Mechanics:** Scheduled post-prandial toileting (15–30 minutes after breakfast to leverage the gastrocolic reflex), use of a **footstool (e.g., Squatty Potty)** to relax the puborectalis/straighten the anorectal angle, and avoidance of prolonged straining (also protective for her perianal hemorrhoids).
   - **Dietary Adjustments:** If IBS-C cramping/bloating persists after stool clearance, trial a time-limited **low-FODMAP diet** with dietitian guidance. Continue strict **NSAID avoidance** (hemorrhagic gastritis + prednisone).

### B. Assessment of Prescription Therapy Indication
- **Current Recommendation: DEFER prescription secretagogues/prokinetics initially.**
  - **Rationale:** Although the patient has chronic constipation and likely IBS-C, she has **not yet completed an adequate, consistent trial of scheduled daily osmotic laxative therapy (PEG 3350)** (previously only on methylcellulose powder despite ED recommending MiraLAX in May 2022). Per AGA/ACG guidelines, a **2–4 week trial of scheduled OTC PEG 3350** (plus addressing the oral iron trigger) is appropriate before escalating to prescription agents.
- **Indications & Selection for Step-Up Prescription Therapy (if inadequate symptom or pain relief after 2–4 weeks of optimized PEG 3350):**
  1. **First-Line Prescription Agents for IBS-C (treat BOTH constipation AND visceral LLQ pain):**
     - **Linaclotide (Linzess) 290 mcg PO once daily** (FDA-approved IBS-C dose; 145 mcg daily for CIC), taken 30 minutes before the first meal of the day; **OR**
     - **Plecanatide (Trulance) 3 mg PO once daily** (GC-C agonist with similar efficacy and potentially lower incidence of diarrhea).
  2. **Alternative Prescription Options:**
     - **Lubiprostone (Amitiza) 8 mcg PO BID** with food (IBS-C) or 24 mcg PO BID (CIC).
     - **Tenapanor (Ibsrela) 50 mg PO BID** (NHE3 inhibitor for IBS-C).
     - **Prucalopride (Motegrity) 2 mg PO daily** (5-HT4 prokinetic for CIC/slow-transit constipation; monitor mood closely given history of mild MDD/GAD).
  3. **Adjunctive Visceral Pain Management — Critical Safety Considerations for This Patient:**
     - **Enteric-coated Peppermint Oil** (180–225 mg PO TID 30–60 min before meals): Safe, evidence-based non-anticholinergic antispasmodic for IBS-C pain (monitor for GERD reflux symptoms).
     - **Low-dose SSRI** (e.g., sertraline or citalopram) if persistent IBS-C pain overlaps with comorbid GAD/MDD (pro-motility effect, treats visceral hypersensitivity and anxiety).
     - **AVOID Anticholinergic Antispasmodics (dicyclomine, hyoscyamine) and Tricyclic Antidepressants (amitriptyline, nortriptyline) as first-line:** They worsen constipation, exacerbate **bladder neck obstruction / urinary retention**, and carry **glaucoma precautions/contraindications** (patient has bilateral POAG).

### C. Contingency Plan, Pending Data Verification & Follow-Up
1. **Immediate Data Verification (Within 1 Week):**
   - Obtain and review **10/10/2023 Pelvic Ultrasound, Retroperitoneal/Kidney Ultrasound, CBC, CMP, Lipase, and Urinalysis** to rule out adnexal/ovarian pathology or obstructing nephrolithiasis.
   - Obtain and review **07/31/2023 EGD pathology** (gastric antrum for *H. pylori*; duodenum for celiac disease) and confirm plan for tapering pantoprazole 40 mg BID after completing the 3-month course (~early November 2023) and apixaban status with Hematology.
2. **Scheduled GI Follow-Up:**
   - Re-evaluate in **2–4 weeks** (in-clinic or telehealth) to review a 2-week **bowel & pain diary** (stool frequency, Bristol Stool Scale, LLQ pain score 0–10, PEG 3350 dose/tolerance, and iron regimen).
3. **Escalation Plan if Symptoms Do Not Improve at 2–4 Weeks:**
   - **Step 1 — Pelvic Floor Diagnostics & Therapy (High Priority):** Given documented **high-tone pelvic floor dysfunction**, order **anorectal manometry (ARM) with balloon expulsion test** to evaluate for **dyssynergic defecation**, and refer to **pelvic floor physical therapy with biofeedback** (first-line, definitive therapy for dyssynergic defecation).
   - **Step 2 — Initiate Prescription IBS-C Therapy:** Start **linaclotide 290 mcg PO daily** (or plecanatide 3 mg PO daily) ± enteric-coated peppermint oil or low-dose SSRI for persistent visceral pain.
   - **Step 3 — Cross-Sectional Re-Imaging:** If LLQ pain remains localized, persistent, or progressive despite adequate stool clearance, obtain **repeat CT abdomen/pelvis** (noting prior non-allergic contrast reaction; consider pre-medication or non-contrast CT / MRI abdomen-pelvis as clinically appropriate) to exclude interval structural pathology (e.g., diverticulitis, epiploic appendagitis, adnexal lesion, obstructing stone, or myeloma-related process).
   - **Step 4 — Earlier Repeat Colonoscopy / Motility Testing:** If alarm features develop or pain remains unexplained, consider **earlier repeat colonoscopy** (prior to the 3-year interval) using an **extended, aggressive split-dose bowel preparation** (e.g., 2-day prep with PEG 3350 + 4 L PEG-electrolyte) given the prior fair prep (BBPS 4). If dyssynergic defecation is excluded and severe constipation persists, consider a **colonic transit study** (radiopaque markers / Sitzmarks).
4. **Urgent / Red-Flag Return Precautions:**
   - Instruct patient to seek **immediate medical evaluation (ED or urgent clinic)** for:
     - Fever (>100.4°F / 38.0°C) or chills
     - Severe, worsening, or rigid abdominal pain / rebound tenderness
     - Persistent nausea, vomiting, or inability to pass stool or gas (bowel obstruction)
     - Overt GI bleeding (bright red blood per rectum or black/tarry stools) or symptomatic worsening of anemia (dizziness, syncope, dyspnea)
     - Unintentional weight loss or nocturnal pain awakening her from sleep