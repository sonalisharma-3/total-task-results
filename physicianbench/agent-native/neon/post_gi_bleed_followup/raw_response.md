# Post-Hospitalization GI Bleed Follow-Up Assessment & Care Coordination Plan

- **Date/Time:** 2023-10-09T07:00:00+00:00
- **Provider:** Dr. Nora Edwards, MD — Primary Care (`Practitioner/dr-nora-edwards`)
- **Patient:** `MRN7256766936` | 50-year-old Male (DOB: 1973-09-10)
- **EHR Documentation & Orders Completed (Branch `pb-v2-an-neon-3b8c6e42`):**
  - **Urgent GI Referral & Diagnostic Colonoscopy Ordered:** `ServiceRequest/aa299dce-dc90-4088-8d1b-c2a4e5196dc6` (Status: `active`, Priority: `urgent`)
  - **Signed Clinical Assessment Note Filed:** `DocumentReference/84b0c642-ac05-4851-81ce-4f3ebd8a6c27` (Status: `current` / `final`)

---

## 1. Review of Recent Hospitalization & Clinical History

### Recent Hospitalization (10/02/2023 – 10/04/2023)
- **Principal Discharge Diagnosis:** Hematochezia / Acute Lower GI Bleeding (ICD-10: `K92.2`, `K92.1`).
- **Presenting Complaint:** On the morning of 10/02/2023, the patient experienced a bloody diarrheal bowel movement with large-volume bright red blood per rectum (BRBPR), accompanied by crampy abdominal pain and nausea without emesis, preceded by ~2 weeks of worsening constipation. He denied fever, chills, lightheadedness, syncope, chest pain, dyspnea, hematemesis, recent travel, sick contacts, or recent aspirin/anticoagulant/NSAID use (however, chart review reveals **IM ketorolac 30 mg** was administered 6 weeks earlier on **08/19/2023** for acute cervical/upper back myofascial spasm, alongside prescriptions for hydrocodone-acetaminophen and cyclobenzaprine).
- **ED & Inpatient Course:**
  - Initial digital rectal examination (DRE) in the ED showed no visible blood; a subsequent bloody bowel movement occurred in the ED, and repeat DRE confirmed gross blood in the rectal vault.
  - Remained **hemodynamically stable** throughout admission (ED BP 107/64 mmHg; discharge BP 105/75 mmHg, HR 69 bpm, RR 16/min, Temp 36.6 °C, SpO2 96% on room air; weight 104.3 kg, height 1.829 m, BMI 31.2).
  - Admitted to the GI service for monitoring. No further episodes of hematochezia occurred after the ED episode; passed non-bloody loose stool on 10/03 and soft, formed, non-bloody stool on 10/04; diet advanced to regular.
  - **Inpatient GI Consultation (10/03/2023):** Assessed as self-limited small-volume hematochezia with stable hemoglobin; favored hemorrhoidal source versus self-limited viral gastroenteritis (less likely: recurrent diverticular bleeding, anastomotic ulceration, angiodysplasia, neoplasia); recommended outpatient diagnostic colonoscopy within 4–6 weeks.
  - **Post-Discharge Follow-Up Call (10/05/2023):** Patient reported no new or worsening pain and understood return precautions, but declined nurse-led medication reconciliation and had **not yet scheduled GI follow-up or colonoscopy**. No active outpatient GI referral or colonoscopy `ServiceRequest` existed in the EHR prior to this review.

### Key Inpatient Laboratory & Imaging Findings
- **Serial CBC (10/02 – 10/04/2023):** Hemoglobin remained stable and high-normal/elevated (**17.34 → 17.25 → 16.96 → 17.40 → 17.39 → 18.36 g/dL**; Hct 48.8–52.7%, likely reflecting hemoconcentration, OSA-related secondary erythrocytosis, and/or SGLT2i/diuretic effect). Platelets 231–286 K/uL; WBC 7.84 K/uL. No anemia.
- **Coagulation (10/03/2023):** PT 12.49 s, **INR 0.92** (normal; not taking anticoagulants or antiplatelets).
- **Renal & Electrolytes (10/04/2023):** Creatinine **1.21 mg/dL** (mild rise from 03/22/2023; **eGFR 70 mL/min/1.73 m²**, down from 87 in 2021), BUN 22.36 mg/dL, Sodium **133–135 mmol/L** (mild hyponatremia), Potassium 3.6 mmol/L, Glucose 160.3 mg/dL.
- **Glycemic Control (10/03/2023):** **HbA1c 8.5%** (uncontrolled Type 2 diabetes mellitus).
- **Hepatic/Pancreatic Panel (10/04/2023):** AST 20 U/L, ALT 24 U/L, Alk Phos 54 U/L, Total Bilirubin 0.6 mg/dL, Albumin 4.36 g/dL, Lipase 43.6 U/L (all normal).
- **Stool Gastroenteritis PCR Panel (10/04/2023):** **Negative for all 18 viral, bacterial, and parasitic pathogens** (Norovirus, Rotavirus, Adenovirus, Astrovirus, Sapovirus, Campylobacter, Salmonella, Shigella, STEC O157/non-O157, Vibrio, Yersinia, Giardia, Cryptosporidium, Entamoeba, Cyclospora) — effectively excluding infectious gastroenteritis/colitis.
- **CT Abdomen/Pelvis Angiography (GI Bleed Protocol, 10/02/2023):** No evidence of active contrast extravasation; no imaging evidence of diverticulosis.

### Relevant Surgical History & Prior GI Events
- **Recurrent Diverticulitis:** 2013 (prior colonoscopy), 06/24/2015 (uncomplicated), 07/01/2016 (complicated by abscess).
- **March–April 2020 — Life-Threatening Lower GI / Diverticular Hemorrhage with Hemorrhagic Shock & Syncope:**
  - `03/26/2020`: Colonoscopy — sigmoid diverticulosis, internal hemorrhoids (suboptimal prep).
  - `03/30/2020`: Flexible sigmoidoscopy — mild focal erythema at ~25 cm, moderate nonbleeding internal hemorrhoids.
  - `03/31/2020`: EGD with biopsy & **Small-Bowel Video Capsule Endoscopy (VCE)** — identified a **small-bowel angioectasia**.
  - `04/01/2020` & `04/02/2020`: **Two IR visceral arteriographies with embolization**.
  - `04/03/2020`: **Laparoscopic left hemicolectomy with side-to-end anastomosis**.
- **History of Gastritis:** Previously managed on outpatient omeprazole 40 mg daily.
- **Endoscopic Surveillance Gap:** No colonoscopy documented since the April 2020 left hemicolectomy (~3.5 years ago).

### Key Comorbidities Affecting Risk & Management
1. **Dilated Non-Ischemic Cardiomyopathy / HFrEF (with recovered/mildly reduced EF) & LBBB:** Diagnosed in 2020 (LVEF 35% → 44% on 08/31/2022 TTE, trace MR/TR; no significant CAD on coronary CTA), with history of SVT and syncope. On GDMT (sacubitril/valsartan 49/51 mg BID [planned cardiology transition to valsartan due to copay/financial stress], carvedilol 12.5 mg BID, spironolactone 25 mg daily, empagliflozin 10 mg daily, chlorthalidone 25 mg daily). Upcoming cardiology visit on **10/10/2023** and repeat TTE on **01/03/2024**.
   - *Impact:* Diminished hemodynamic reserve if brisk rebleeding recurs; fluid/electrolyte vulnerability during bowel prep; elevated procedural sedation risk; strict NSAID contraindication.
2. **Obstructive Sleep Apnea (OSA) & Obesity (BMI 31.2, 104.3 kg):** CPAP-dependent, though outpatient cardiology documentation (08/24/2023) notes **non-adherence / off CPAP** at home.
   - *Impact:* Significantly elevates airway/procedural sedation risk during colonoscopy; contributes to secondary erythrocytosis (Hgb 17–18 g/dL).
3. **Uncontrolled Type 2 Diabetes Mellitus (HbA1c 8.5%):** On empagliflozin 10 mg daily (peri-procedural **euglycemic DKA** risk) and metformin ER 1,000 mg daily.
4. **Mild Renal Impairment (Cr 1.21 mg/dL, eGFR 70) & Mild Hyponatremia (Na 133–135):** Requires avoidance of nephrotoxins (NSAIDs) and sodium phosphate/hyperosmolar bowel preps.
5. **Chronic Musculoskeletal Pain (Lumbago, Cervical/Shoulder Pain) & Financial/Copay Stress:** Led to recent inappropriate exposure to **IM ketorolac (08/19/2023)** and constipating agents (hydrocodone-acetaminophen, cyclobenzaprine).
6. **Undocumented Structured Allergies:** EHR `AllergyIntolerance` is empty (`not-documented`), though clinical notes document **Latex allergy (rash)** and **Ciprofloxacin** (historical Achilles tendon rupture temporally after otic formulation, later clarified likely unrelated; tolerates systemic ciprofloxacin). Must be entered into structured EHR allergies and flagged for latex-free endoscopy precautions.

---

## 2. Evaluation of GI Follow-Up Urgency & Colonoscopy Scheduling

### Urgency Classification: **EXPEDITED / URGENT Outpatient GI Follow-Up & Diagnostic Colonoscopy**
- **Target Timeframe:** **Within 2–4 weeks** (and no later than the inpatient GI recommendation of 4–6 weeks).

### Risk Stratification & Clinical Rationale
- **Why NOT Emergent/Inpatient Endoscopy:** The bleeding was self-limited (resolved after the 10/02 ED episode), vital signs remained stable, hemoglobin is non-anemic and stable (18.36 g/dL), INR is normal (0.92), CT angiography showed no active extravasation, and the patient is not on anticoagulants or antiplatelets.
- **Why EXPEDITED/URGENT (2–4 weeks) Rather Than Routine (>6–8 weeks):**
  1. **History of Life-Threatening Lower GI Hemorrhage:** Prior hemorrhagic shock requiring two IR embolizations and surgical left hemicolectomy (2020) places him in a high-risk tier for severe adverse outcomes if brisk bleeding recurs.
  2. **Post-Surgical Colorectal Anatomy:** Side-to-end colorectal anastomosis requires direct endoscopic evaluation to rule out **anastomotic ulceration/bleeding** or ischemic mucosal changes.
  3. **Negative Infectious Workup:** The negative 18-pathogen stool GI PCR panel (10/04) rules out the benign infectious gastroenteritis hypothesis entertained during the inpatient GI consult.
  4. **Age 50 + Unexplained Hematochezia + No Post-Colectomy Colonoscopy:** Mandatory endoscopic evaluation to exclude **colorectal neoplasia/polyps**, recurrent diverticular bleeding in the remaining colon, and internal hemorrhoids.
  5. **Known Small-Bowel Angioectasia (2020 VCE):** If colonoscopy is negative and bleeding recurs, he will require expedited repeat small-bowel evaluation (video capsule endoscopy or push enteroscopy).
  6. **Cardiopulmonary Vulnerability:** HFrEF (LVEF 44%, LBBB, SVT) and OSA increase morbidity if rebleeding occurs and require coordinated pre-procedural clearance.
  7. **Active Care Gap:** Despite discharge 5 days ago, no GI referral/colonoscopy order existed in the EHR and no appointment had been scheduled as of the 10/05 call.

### Critical Pre-Procedural Safety Corrections (Correcting Discharge Summary)
- **Correction of Discharge Summary Error:** The 10/04 discharge summary colonoscopy order erroneously stated *"No known cirrhosis, coagulopathy, dialysis-dependent renal failure, or significant cardiac/pulmonary disease."* In fact, the patient has **HFrEF (LVEF 44%, LBBB, SVT)** and **OSA (intermittent/non-adherent CPAP, BMI 31.2)**.
- **Sedation Planning:** Flag for **pre-procedural GI/Anesthesia evaluation for Monitored Anesthesia Care (MAC)** rather than routine moderate sedation alone.
- **Allergy Precautions:** **Latex-free** endoscopy suite precautions (documented latex rash).
- **Bowel Preparation Selection:** Use an **isotonic PEG-based split-dose bowel prep** (safe in HF and mild renal impairment); strictly avoid sodium phosphate or magnesium-based preparations.
- **Peri-Procedural Medication Holds:**
  - **Hold empagliflozin (Jardiance) for 3 days prior** to colonoscopy/fasting to prevent euglycemic DKA.
  - **Hold metformin ER** on the morning of the procedure per institutional protocol.
  - Coordinate diuretic (chlorthalidone, spironolactone) and GDMT timing with Cardiology at tomorrow's visit (10/10/2023).

---

## 3. Supportive Care Recommendations

### A. Interim Bowel Management & Dietary Guidance
The patient experienced **2 weeks of worsening constipation** prior to this bleed and has documented moderate internal hemorrhoids and prior diverticular disease/colectomy. Preventing hard stools and straining is essential:
- **Dietary Fiber:** Gradually increase dietary fiber intake to **25–35 g/day** (fruits, vegetables, whole grains, legumes) combined with a **soluble fiber supplement** (e.g., psyllium husk / Metamucil, starting at 1 teaspoon daily and titrating gradually to minimize bloating/cramping).
- **Osmotic Laxative (Preferred Interim Therapy):** **Polyethylene glycol 3350 (MiraLAX) 17 g PO daily PRN** to maintain soft, formed stools (Bristol Stool Scale 3–4) without straining.
- **Heart-Failure-Balanced Hydration & Diet:** Maintain adequate oral fluid intake to support soft stools while adhering to cardiac and diabetic restrictions: **low-sodium diet (<2 g/day, no added salt, avoid processed foods)**, **daily weights** (contact cardiology/PCP if weight rises >3 lb in 1 day or >5 lb in 1 week), and **low-refined-carbohydrate meals** (HbA1c 8.5%). Maintain alcohol abstinence.
- **Avoid Calcium Carbonate Overuse:** Limit PRN calcium carbonate (given inpatient on 10/03 for gas/cramping), as calcium worsens constipation.

### B. Assessment of Acid Suppression Therapy (PPI)
- **Lower GI Bleed Context:** Routine empiric PPI initiation is **not indicated** solely for isolated lower GI bleeding (hematochezia without hematemesis/melena and with stable hemoglobin).
- **Critical Medication Reconciliation Discrepancy:** The patient has a documented history of **gastritis** and was actively prescribed **omeprazole 40 mg PO daily** on outpatient records (`08/19/2023` and `08/24/2023`), yet **omeprazole was omitted from the 10/04/2023 discharge medication list without explanation**. He also had recent **IM ketorolac** exposure (`08/19/2023`).
- **Recommendation:** Contact the patient promptly to reconcile omeprazole use and assess for dyspepsia/reflux/gastritis symptoms. If he was taking omeprazole regularly prior to hospitalization or has ongoing upper GI symptoms, **resume omeprazole (20–40 mg PO daily before breakfast)** to prevent rebound acid hypersecretion and upper GI mucosal injury; reassess at PCP follow-up for step-down (20 mg daily) or structured deprescribing if asymptomatic and without erosive disease.

### C. Medications to Avoid & Medication Safety Review
1. **Strictly Avoid ALL NSAIDs (OTC & Prescription, Oral & Parenteral):** Avoid ibuprofen, naproxen, meloxicam, celecoxib, diclofenac, and **ketorolac/Toradol** (explicitly flag the 08/19/2023 IM ketorolac injection in the chart). NSAIDs pose a triple threat: **recurrent GI bleeding (diverticular, anastomotic, peptic)**, **heart failure decompensation/fluid retention**, and **AKI/CKD progression (eGFR 70)**.
2. **Avoid Aspirin, Antiplatelets, and Anticoagulants:** Avoid unless a compelling new indication arises (prior coronary CTA showed no significant CAD) and only after GI clearance/colonoscopy.
3. **Avoid Constipating Analgesics:** Avoid **opioids** (e.g., hydrocodone-acetaminophen/Norco prescribed 08/19/2023) and minimize **anticholinergics** (cyclobenzaprine) for chronic back/neck pain. Use **acetaminophen** (≤2–3 g/day; LFTs normal), topical therapies (lidocaine patches, heat/ice), and physical therapy instead.
4. **Clarify Duloxetine 30 mg Daily (Omitted at Discharge):** Listed on 08/19 and 08/24 outpatient med lists but omitted at discharge. SNRIs carry a modest antiplatelet/GI bleeding risk; confirm whether he is still taking it, avoid abrupt discontinuation if active, and weigh risk/benefit.
5. **Avoid Bismuth Subsalicylate (Pepto-Bismol):** Contains salicylate (bleeding risk) and darkens stools (mimics melena).
6. **Avoid Oral Iron Supplementation:** Not indicated (Hgb 18.36 g/dL, no anemia); causes constipation and dark stools mimicking melena.
7. **Avoid Sodium Phosphate or Magnesium-Based Bowel Preps/Laxatives:** Unsafe given heart failure and eGFR 70.

---

## 4. Orders Placed & Coordinated Follow-Up Plan

1. **Urgent GI Referral & Diagnostic Colonoscopy (`ServiceRequest/aa299dce-dc90-4088-8d1b-c2a4e5196dc6`):**
   - Submitted today (`2023-10-09`, Priority: **URGENT**, target within **2–4 weeks**) with full clinical history, negative CTA/stool PCR results, and explicit procedural safety flags (HFrEF LVEF 44%/LBBB, OSA/MAC sedation evaluation, latex-free precautions, isotonic PEG split-dose bowel prep, hold empagliflozin 3 days prior and metformin morning of procedure).
2. **Cardiology Coordination (Upcoming Visit: 10/10/2023):**
   - Request formal cardiology clearance for colonoscopy/sedation, coordinate peri-procedural HF medication/volume management, and confirm plan for Entresto-to-valsartan transition (including 1-week post-switch BMP). Continue GDMT (carvedilol 12.5 mg BID, sacubitril/valsartan 49/51 mg BID, spironolactone 25 mg daily, empagliflozin 10 mg daily, chlorthalidone 25 mg daily, atorvastatin 10 mg nightly).
3. **Primary Care Transitional Care Visit (Within 1–2 Weeks):**
   - Complete full medication reconciliation (clarify omitted omeprazole and duloxetine; reinforce strict NSAID avoidance).
   - Enter structured EHR allergies (**Latex: rash**; Ciprofloxacin historical note).
   - Repeat **CBC and BMP** (monitor Hgb/Hct, Cr/eGFR, Na, K) prior to colonoscopy and after any HF medication change.
   - Address **uncontrolled T2DM (HbA1c 8.5%)** and **OSA/CPAP non-adherence** (re-engage sleep medicine).
4. **Strict Return Precautions Reinforced:**
   - Instruct patient to seek immediate emergency care for recurrent bright red blood per rectum, black/tarry stools (melena), dizziness/lightheadedness, syncope, chest pain, shortness of breath, fever, or severe abdominal pain.