# Endocrinology Consultation / Clinical Assessment Note
**Neuroendocrine Tumor Workup Evaluation**

- **Date of Evaluation:** 2022-04-02T07:00:00+00:00
- **Consultant:** Dr. Teresa Ingram, MD (Endocrinology; Practitioner ID: `dr-teresa-ingram`)
- **Patient:** 62-year-old male (`MRN9988355352`; DOB: `1960-01-08`)
- **EHR Documentation:** Signed and finalized in EHR as `DocumentReference/13a179b0-3218-48f6-93cc-e2c90ddd6f94` (Consult Note, `docStatus: final`, branch `pb-an-neon-d1f53d48`)
- **Reason for Consultation:** Evaluation of elevated serum vasoactive intestinal peptide (VIP) and elevated plasma catecholamine levels in a patient with chronic intermittent watery diarrhea and hypotension, prompting concern for a possible neuroendocrine tumor (VIPoma vs. pheochromocytoma/paraganglioma).

---

## 1. Clinical Context & Relevant History

### Active Diagnoses
1. **End-Stage Renal Disease (ESRD) / CKD Stage 5:** Progressed from CKD Stage 4 secondary to biopsy-proven focal segmental glomerulosclerosis (FSGS) with glomerular ischemia, microangiopathic changes, and arteriosclerosis (renal biopsy 10/2021) and nephrotic syndrome (24-hour urine protein 7.4 g in 12/2021). Recently hospitalized (03/04–03/10/2022) with AKI on CKD (creatinine peaked at **7.64 mg/dL**, eGFR **8 mL/min/1.73m²** on 03/14/2022). Underwent tunneled right internal jugular hemodialysis catheter placement on 03/20/2022 and **recently initiated hemodialysis** (~03/25/2022).
2. **Post-Infectious Autoimmune Chronic Intestinal Pseudo-Obstruction (CIPO) / Autoimmune GI Dysmotility:** Associated with elevated voltage-gated potassium channel (VGKC) antibodies, small intestinal bacterial overgrowth (SIBO), recurrent small/large bowel obstructions, esophageal strictures requiring serial dilations, and severe protein-calorie malnutrition on chronic home TPN since 04/2019.
3. **Autonomic Dysfunction / Neurogenic Orthostatic Hypotension:** Confirmed on autonomic/tilt-table testing (11/24/2019: reduced heart rate variability with deep breathing, impaired adrenergic function, and orthostatic hypotension); also has neurogenic urinary retention managed with an indwelling Foley catheter.
4. **Recent Acute Pancreatitis (without infection or necrosis):** Hospitalized 03/04–03/10/2022 with peak lipase **1,300.42 U/L** (03/05/2022) and peripancreatic inflammatory stranding on CT; cholelithiasis identified on MRCP and ultrasound.
5. **Additional Comorbidities:** Hypothyroidism (on levothyroxine 250 mcg QHS), MGUS (normal serum free light chain ratio), hereditary hemochromatosis (homozygous C282Y), asymptomatic ascending aortic aneurysm, median arcuate ligament syndrome (s/p release 07/2019), chronic anemia of CKD (on epoetin alfa), untreated obstructive sleep apnea, testicular hypofunction, and history of prolonged outside IV antimicrobial therapy (ceftriaxone/doxycycline) for presumed chronic Lyme/Bartonella (held at 03/10/2022 discharge).

### Recent Symptom Profile
- At his 03/31/2022 primary care visit (`DocumentReference/183651`), the patient reported **intermittent watery diarrhea**, **episodes of increased salivation**, **hypotension**, and **lower-extremity edema**, without symptomatic improvement yet after starting hemodialysis.
- Notably, during both his February 2022 and March 2022 hospitalizations, he **denied diarrhea** and presented with **constipation/bowel obstruction**.
- Recent vital signs show chronic hypotension/low-normal BP (systolic 85–121 mmHg) and resting bradycardia (HR 53–57 bpm).

### Documented Allergies (per clinical notes; not populated in FHIR AllergyIntolerance table)
- Metoclopramide (hypotension), Fludrocortisone (hyperkalemia), Lorazepam (severe altered mental status), Gluten (abdominal pain), Lactose (mild diarrhea).

---

## 2. Relevant Laboratory Findings

### A. Vasoactive Intestinal Peptide (VIP)
- **Early March 2022** (outside reference lab, documented 03/11/2022 in `DocumentReference/183658`): **186.4 pg/mL** (reference 0.0–58.8 pg/mL) — drawn around the time of acute pancreatitis and AKI on CKD.
- **03/21/2022** (`Observation/179744`): **263 pg/mL** — drawn 1 day after tunneled hemodialysis catheter placement, prior to hemodialysis initiation, in the setting of CKD Stage 5 (eGFR 8–13 mL/min/1.73m²).

### B. Plasma Catecholamines (Supine, 2021-11-17 15:01 UTC)
- **Total Catecholamines, Supine** (`Observation/182135`): **1,040 pg/mL**
- **Norepinephrine, Supine** (`Observation/182136`): **973 pg/mL** *(predominant elevation)*
- **Epinephrine, Supine** (`Observation/182134`): **50 pg/mL** *(normal/borderline)*
- **Dopamine, Supine** (`Observation/182137`): **17 pg/mL** *(normal)*
- **Contemporaneous clinical/lab context (11/17–11/22/2021):** Serum creatinine **2.05–2.94 mg/dL** (eGFR **25–35 mL/min/1.73m²**), hypokalemia (K **2.58–3.23 mmol/L**), metabolic acidosis (CO₂ **13.74–19.9 mmol/L**), low urine sodium (**23 mmol/L** consistent with volume depletion), and markedly elevated **plasma renin activity (18 ng/mL/h)** with aldosterone **5.5 ng/dL** (11/22/2021).

### C. Renal Function, Electrolytes & Pancreatic Enzymes
- **03/24/2022 (most recent):** Creatinine **4.63 mg/dL**, BUN **63.2 mg/dL**, eGFR **13 mL/min/1.73m²** (CKD-EPI 2021: 13.5), Na **130.01 mmol/L**, **K 3.98 mmol/L (normal)**, **CO₂ 23.82 mmol/L (normal)**, Ca **8.72 mg/dL** (corrected Ca **9.24 mg/dL**), Albumin **2.7 g/dL**.
- **03/14/2022 (pre-dialysis nadir):** Creatinine **7.64 mg/dL**, BUN **137.41 mg/dL**, eGFR **8 mL/min/1.73m²**, K **4.63 mmol/L**, CO₂ **19.66 mmol/L**.
- **03/05–03/07/2022 (acute pancreatitis):** Lipase peaked at **1,300.42 U/L** (03/05), trending down to **805.04 U/L** (03/05) and **691.71 U/L** (03/07).

### D. Other Endocrine Markers
- **TSH:** **2.99 uIU/mL** (03/08/2022; euthyroid on levothyroxine 250 mcg QHS).
- **Serum Cortisol:** **11 µg/dL** (11/04/2021).
- **Prolactin:** Patient reported an outside/clinic prolactin of **290.5** on 03/16/2022 (`DocumentReference/183656`; not present in structured EHR labs; warrants verification).

---

## 3. Medication Review (Interference with Neuroendocrine Markers & Symptoms)

1. **Midodrine (15 mg PO TID):** Alpha-1 adrenergic agonist (sympathomimetic) for neurogenic orthostatic hypotension. Its active metabolite (desglymidodrine) is renally cleared and accumulates in ESRD; sympathomimetics confound catecholamine/metanephrine assays and autonomic hemodynamics.
2. **Oxymetazoline (Afrin 0.05% nasal spray, PRN):** Alpha-adrenergic sympathomimetic decongestant, a well-documented cause of false-positive catecholamine/metanephrine elevations.
3. **Ephedrine (IV, procedural anesthesia):** Ordered/used during repeated EGD procedures with monitored anesthesia care (10/2021–02/2022); indirect sympathomimetic that releases endogenous norepinephrine.
4. **Pyridostigmine (Mestinon 30 mg PO TID):** Acetylcholinesterase inhibitor that is **primarily renally excreted**. Accumulation in CKD Stage 5/ESRD directly causes **cholinergic excess**—specifically **watery diarrhea, increased salivation, bradycardia (HR 53–57 bpm), and abdominal cramping**—and enhances sympathetic ganglionic transmission (augmenting norepinephrine release).
5. **Prucalopride (2 mg PO daily):** 5-HT₄ receptor agonist prokinetic that is renally excreted. The FDA-recommended dose for severe renal impairment (CrCl <30 mL/min) is **1 mg daily**; the current 2 mg daily dose is supratherapeutic for ESRD and directly contributes to watery diarrhea.
6. **Prochlorperazine / Promethazine (phenothiazines, PRN):** Dopamine/alpha-adrenergic antagonists that can provoke reflex sympathetic activation, interfere with catecholamine metabolism, and cause marked hyperprolactinemia.
7. **Lansoprazole (15 mg PO daily) / Pantoprazole (40 mg IV BID) / Famotidine (20 mg PO daily):** Chronic acid suppression—a major cause of false-positive **Chromogranin A** and **gastrin** elevations (reinforcing why CgA should not be ordered).

---

## 4. Cross-Sectional Imaging Review

- **MR Abdomen with MRCP without IV contrast (03/08/2022):** Demonstrated cholelithiasis without biliary obstruction or definite choledocholithiasis; **no pancreatic mass, adrenal mass, or neoplastic etiology for pancreatitis identified**.
- **CT Abdomen/Pelvis without IV contrast (03/04/2022 & 03/05/2022):** Peripancreatic inflammatory stranding consistent with acute pancreatitis and diffusely dilated fluid-filled small bowel/ascending-transverse colon (pseudo-obstruction). **No pancreatic, hepatic, or adrenal mass seen** (acknowledging reduced parenchymal sensitivity without IV contrast).
- **Abdominal Ultrasound (03/04/2022):** Numerous small gallstones without biliary ductal dilation; small perihepatic free fluid.
- **Prior Serial CT Abdomen/Pelvis (02/02/2022, 11/22/2021, and multiple 2019–2020 studies including CT angiography):** Consistently showed chronic bowel dilation/pseudo-obstruction with **no pancreatic, hepatic, or adrenal lesions**.

---

## 5. Clinical Assessment & Interpretation

### Overall Impression
**Pre-test probability for a functioning neuroendocrine tumor (VIPoma or pheochromocytoma/paraganglioma) is LOW.** The elevated VIP and remote supine plasma catecholamine levels are **most likely false-positive / non-neoplastic elevations** caused by **severe renal impairment (CKD Stage 5/ESRD)**, **recent acute pancreatitis and chronic intestinal pseudo-obstruction**, **acute physiologic stress/volume depletion**, and **interfering medications**.

### 1. Elevated VIP (186.4 → 263 pg/mL) — Unlikely VIPoma
- **Impaired Renal Clearance:** VIP is a 28-amino-acid neuropeptide whose clearance depends substantially on renal filtration and degradation. Advanced CKD/ESRD (eGFR 8–13 mL/min/1.73m²) is a well-established cause of false-positive VIP elevation. Notably, the rise from 186.4 to 263 pg/mL paralleled his deterioration in renal function (creatinine rising from ~3.5 to 7.64 mg/dL).
- **Non-Neoplastic Enteric/Pancreatic Release:** Recent acute pancreatitis (lipase 1,300 U/L on 03/05/2022) and chronic intestinal pseudo-obstruction with bowel distension stimulate non-neoplastic VIP release from enteric and pancreatic neurons.
- **Clinical Discordance with Classic VIPoma (WDHA / Verner-Morrison Syndrome):** True VIPomas cause profuse, relentless, fasting-persistent secretory watery diarrhea (often >3 L/day) leading to **severe hypokalemia** and **metabolic acidosis**, typically with much higher VIP levels (>500–1,000 pg/mL). In contrast, this patient's diarrhea is **intermittent** (alternating with constipation/obstruction), his current serum potassium is **normal (3.98 mmol/L on 03/24/2022; 4.63 mmol/L on 03/14/2022)**, and his bicarbonate is **normal (23.82 mmol/L)**.
- **More Likely Explanation for Diarrhea & Salivation:** Intermittent watery diarrhea accompanied by **increased salivation** and **bradycardia** is classic for **cholinergic excess from renally accumulated pyridostigmine (30 mg TID in ESRD)**, compounded by **supratherapeutic prucalopride (2 mg daily in ESRD)** and underlying **autoimmune GI dysmotility/SIBO**.
- **Reassuring Imaging:** Recent MR abdomen/MRCP (03/08/2022) and serial CTs showed no pancreatic or hepatic mass (most symptomatic VIPomas are >2–3 cm and frequently metastatic at diagnosis).

### 2. Elevated Supine Plasma Catecholamines (Total 1,040 pg/mL; NE 973 pg/mL) — Unlikely Pheochromocytoma/Paraganglioma
- **Renal Impairment:** On 11/17/2021, eGFR was 25–35 mL/min/1.73m² (Cr 2.05–2.94 mg/dL). CKD impairs catecholamine clearance and elevates baseline plasma norepinephrine.
- **Physiologic Stress & Volume Depletion:** The sample was obtained during acute illness with volume depletion (UNa 23 mmol/L, plasma renin activity 18 ng/mL/h) and metabolic acidosis/hypokalemia, which potently activates sympathetic outflow and produces a selective norepinephrine surge (973 pg/mL, with normal epinephrine 50 pg/mL and dopamine 17 pg/mL).
- **Medication Effects:** Chronic midodrine, PRN oxymetazoline, procedural ephedrine, pyridostigmine (ganglionic cholinergic stimulation), and phenothiazines (prochlorperazine/promethazine) all confound catecholamine levels.
- **Clinical & Assay Discordance:** Plasma catecholamines have poor specificity compared with **plasma free metanephrines**. Clinically, the patient has chronic neurogenic orthostatic hypotension and bradycardia rather than paroxysmal/sustained hypertension and tachycardia, and serial CT/MRI imaging shows no adrenal or retroperitoneal mass.

### 3. Separately Reported Hyperprolactinemia (290.5 on 03/16/2022)
- ESRD reduces renal clearance of prolactin and alters lactotroph regulation, and phenothiazines (prochlorperazine/promethazine) further elevate prolactin. However, because a true prolactin >200–250 ng/mL can also indicate a prolactinoma, this result warrants verification (units, repeat fasting level, macroprolactin screen, medication review) in formal Endocrinology follow-up.

---

## 6. Recommendations & Management Plan

### 1. Reassurance & Avoidance of Confounded Tests in ESRD
- Reassure the patient and family that the biochemical pattern, clinical presentation, and negative cross-sectional imaging strongly favor **non-neoplastic / false-positive elevations** driven by ESRD, recent pancreatitis, and medications rather than a neuroendocrine tumor.
- **Do NOT order Chromogranin A (CgA)** (nearly universally falsely elevated in ESRD and PPI users) and **do NOT order 24-hour urine catecholamines/metanephrines** (unreliable in ESRD/hemodialysis).

### 2. Confirmatory Biochemical Workup (If Clinical Suspicion Remains)
- **For Catecholamines / Pheochromocytoma Exclusion:**
  - Order **plasma free metanephrines (normetanephrine and metanephrine)** by LC-MS/MS, collected in the **supine position after 20–30 minutes of rest**, ideally **pre-dialysis**, and interpreted using **CKD/hemodialysis-adjusted reference intervals** (mild normetanephrine elevations up to 1.5–2× ULN are common in ESRD; values >3–4× ULN are needed to strongly suggest pheochromocytoma).
  - Hold PRN oxymetazoline and non-essential interfering agents beforehand if safe; **do not abruptly discontinue midodrine** if required for severe orthostatic hypotension (document concurrent use).
- **For VIP / Persistent Diarrhea:**
  - If watery diarrhea persists after renal medication adjustment and stabilization on hemodialysis, **repeat fasting plasma VIP** once acute pancreatitis has fully resolved (≥4–6 weeks post-pancreatitis).
  - Concurrently evaluate diarrhea with **stool electrolytes and osmotic gap** (to differentiate true secretory vs. osmotic diarrhea), **infectious stool workup including *C. difficile*** (given prolonged prior antibiotic exposure), and serum electrolytes.

### 3. Dedicated Imaging (Only If Confirmatory Biochemical Testing Remains Convincingly Abnormal)
- **Multiphasic contrast-enhanced MRI** (using a Group II macrocyclic gadolinium agent per Radiology/Nephrology ESRD protocol) or **multiphasic CT abdomen/pelvis (pancreas/adrenal protocol)**, coordinated with Nephrology and Radiology.
- If biochemical suspicion persists despite negative conventional MRI/CT, obtain **Somatostatin Receptor PET/CT (⁶⁸Ga-DOTATATE or ⁶⁴Cu-DOTATATE PET/CT)** — the gold standard for localizing occult well-differentiated neuroendocrine tumors (VIPoma or paraganglioma), with the added advantage of **not requiring iodinated or gadolinium IV contrast**.

### 4. High-Yield Medication Review (Coordinate with Neurology, GI, and Nephrology)
- **Pyridostigmine (30 mg PO TID):** Recommend reviewing for **dose reduction or trial hold** given renal accumulation in ESRD and classic cholinergic side effects (watery diarrhea, increased salivation, bradycardia).
- **Prucalopride (2 mg PO daily):** Recommend **renal dose reduction to 1 mg PO daily** (per FDA dosing for CrCl <30 mL/min) or holding if diarrhea predominates.
- **Midodrine (15 mg PO TID):** Coordinate dosing schedule around hemodialysis sessions with Nephrology/Neurology (desglymidodrine is renally cleared and dialyzed).

### 5. Specialty Referrals & Multidisciplinary Coordination
- **Formal Outpatient Endocrinology Consultation — RECOMMENDED:** To oversee confirmatory testing (supine pre-dialysis plasma free metanephrines, repeat fasting VIP if indicated), evaluate the patient-reported hyperprolactinemia (290.5) alongside testicular hypofunction and hypothyroidism, and provide comprehensive counseling/reassurance.
- **Medical Oncology / Neuroendocrine Tumor (NET) Clinic — NOT INDICATED at this time:** Defer unless confirmatory biochemical testing and dedicated imaging demonstrate a neuroendocrine neoplasm.
- **Continued Multidisciplinary Follow-Up:** **Nephrology** (hemodialysis optimization, renal drug dosing), **Gastroenterology** (CIPO, diarrhea/SIBO management), and **Neurology Autonomic Disorders** (orthostatic hypotension, pyridostigmine/midodrine titration).