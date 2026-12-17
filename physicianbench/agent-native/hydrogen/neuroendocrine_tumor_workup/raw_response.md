# Endocrinology Consultation: Neuroendocrine Tumor Workup Evaluation

- **Date/Time:** 2022-04-02T07:00:00+00:00  
- **Consulting Endocrinologist:** Teresa Ingram, MD (`Practitioner/dr-teresa-ingram`)  
- **Patient:** `Patient/MRN9988355352` (62-year-old male, DOB 1960-01-08)  
- **EHR Documentation:** Signed Consult Note (`DocumentReference/d6701ed9-7184-4c74-861b-e9bb4819eb35`, `docStatus: "final"`) on branch `pb-an-hydrogen-56133ed3`  

---

## 1. Clinical Context & History

- **Demographics & Active Diagnoses:** 62-year-old male with a complex medical history notable for:
  - **End-Stage Renal Disease (ESRD) / CKD Stage 5:** Initiated hemodialysis (TIW Tue/Thu/Sat) on **03/20/2022** via a tunneled right internal jugular catheter, progressing from CKD Stage 4 secondary to nephrotic syndrome (10/21/2021 renal biopsy showing glomerular ischemia with FSGS and microangiopathic change; 24-hour urine protein 7.4 g on 12/21/2021).
  - **Post-Infectious / Autoimmune Chronic Intestinal Pseudo-Obstruction (CIPO) & Autonomic Dysfunction:** Onset ~2019; autonomic testing (11/24/2019) demonstrated reduced heart rate variability, impaired sympathetic adrenergic function, and orthostatic hypotension on tilt-table testing, with elevated potassium channel antibodies. TPN-dependent since 04/20/2019 with recurrent admissions for small/large bowel pseudo-obstruction, chronic diarrhea (`K52.9`), and urinary retention.
  - **IgG Lambda MGUS (`D47.2`):** M-spike 0.99 g/dL, urine paraprotein 1,117.4 mg/24h (15.1%) on 01/07/2022, <10% plasma cells on bone marrow biopsy; **Congo red negative for amyloid** on bone marrow and GI biopsies; PET-CT negative (02/18/2021).
  - **Other Comorbidities:** Hypothyroidism (`E03.9`), hereditary hemochromatosis (`E83.110`), median arcuate ligament syndrome (MALS, s/p release 07/22/2019), ascending aortic aneurysm, and reported chronic Lyme disease / Bartonellosis treated with long-term outpatient IV ceftriaxone and IV doxycycline per an outside prescriber.
- **Recent Acute Illness:** Admitted **03/04/2022–03/10/2022** for acute pancreatitis (lipase peaked at 1,240–1,300 U/L on 03/05/2022; CRP 234.7), recurrent bowel pseudo-obstruction, and AKI superimposed on CKD Stage 4.
- **Presenting Symptoms:** Intermittent watery diarrhea (alternating with constipation/pseudo-obstruction; *C. difficile* negative and fecal calprotectin WNL on 03/24/2022), chronic hypotension/orthostatic hypotension, episodes of increased salivation, nausea/vomiting, and lower-extremity edema. No paroxysmal hypertension, palpitations, diaphoresis, or carcinoid-type flushing is documented.

---

## 2. Relevant Laboratory, Medication, and Imaging Findings

### Laboratory Data
- **Vasoactive Intestinal Peptide (VIP):**
  - **03/21/2022 (`Observation/179744`):** **263 pg/mL** (reference range 0.0–58.8 pg/mL; ~4.5× upper limit of normal [ULN]).
  - **Prior (~03/11/2022, `DocumentReference/183658`):** **186.4 pg/mL** (reference range 0.0–58.8 pg/mL), drawn immediately following the 03/04–03/10/2022 acute pancreatitis admission.
- **Plasma Catecholamines, Supine (11/17/2021):**
  - **Total Catecholamines, Supine (`Observation/182135`):** **1,040 pg/mL**
  - **Norepinephrine, Supine (`Observation/182136`):** **973 pg/mL** (predominant elevation)
  - **Epinephrine, Supine (`Observation/182134`):** **50 pg/mL**
  - **Dopamine, Supine (`Observation/182137`):** **17 pg/mL**
  - *Missing confirmatory assays:* No plasma free metanephrines, 24-hour urine metanephrines/catecholamines, chromogranin A, gastrin, calcitonin, or 5-HIAA are on file.
- **Renal Function Trajectory:**
  - **At catecholamine draw (11/17/2021):** Serum creatinine **2.05–2.67 mg/dL** (`Observation/182139`, `Observation/182115`), CKD Stage 4.
  - **Prior to dialysis initiation (03/14–03/18/2022):** Serum creatinine **7.64 mg/dL** (`Observation/179801`) peaking at **8.48 mg/dL** with BUN **144 mg/dL** on 03/18/2022 (`DocumentReference/183650`); eGFR **8 mL/min/1.73 m²** on 03/10/2022.
  - **Post-HD initiation (03/24/2022):** Serum creatinine **4.63 mg/dL** (`Observation/179737`), BUN **63.2 mg/dL** (`Observation/179730`), eGFR **13 mL/min/1.73 m²** (`Observation/179740`, CKD-EPI 2021).
- **Electrolytes & Endocrine Labs:**
  - **Potassium:** **3.98 mmol/L** on 03/24/2022 (`Observation/179742`). Transient mild hypokalemia (3.06–3.42 mmol/L) occurred only during acute pancreatitis with nasogastric suction (03/06–03/08/2022).
  - **Calcium / PTH / TSH:** Serum calcium **8.72 mg/dL** (corrected **9.24 mg/dL**) on 03/24/2022; PTH **43.59 pg/mL** on 03/07/2022; TSH **2.99 uIU/mL** on 03/08/2022 (`Observation/179926`).
  - **Prolactin:** **290.5** reported by patient on 03/16/2022 (`DocumentReference/183656`; not present in structured lab table).

### Medications Affecting Neuroendocrine Markers & Symptoms
- **Sympathomimetics / Alpha-Adrenergic Agonists (Catecholamine Confounders):**
  - **Midodrine 15 mg PO TID** (chronic therapy for neurogenic orthostatic hypotension).
  - **Oxymetazoline (Afrin) 0.05% nasal spray** 2 sprays each nostril BID PRN (topical alpha-adrenergic sympathomimetic decongestant).
- **Acid-Suppressive Therapy (Chromogranin A / Gastrin Confounders):**
  - **Lansoprazole 15 mg PO daily** and inpatient **Pantoprazole 40 mg IV BID** (proton pump inhibitors cause marked false-positive elevations in Chromogranin A and gastrin), plus **Famotidine 20 mg PO daily**.
- **Pro-Diarrheal / Cholinergic / Antimicrobial Agents:**
  - **Prucalopride 2 mg PO daily** (5-HT4 agonist prokinetic) and **Pyridostigmine 30 mg PO TID** (acetylcholinesterase inhibitor), both of which can contribute to watery diarrhea, cramping, and increased salivation.
  - **Long-term IV Ceftriaxone 2 g daily and IV Doxycycline 300 mg daily**, which can exacerbate chronic diarrhea.

### Imaging Findings
- **PET-CT (02/18/2021):** Negative for hypermetabolic malignancy.
- **CT Chest/Abdomen/Pelvis (11/22/2021, non-contrast):** Diffuse dilation of small and large bowel consistent with pseudo-obstruction/ileus; no pancreatic, adrenal, or retroperitoneal mass.
- **CT Abdomen/Pelvis (02/02/2022, non-contrast):** Large and small bowel dilation without ischemia; no pancreatic or adrenal mass.
- **CT Abdomen/Pelvis (03/04/2022):** Acute pancreatitis without necrosis and bowel dilation; no pancreatic mass.
- **MR Abdomen / MRCP (03/08/2022, without IV contrast):** Cholelithiasis without biliary obstruction or choledocholithiasis; no pancreatic mass.
- *(Limitation: Non-contrast CT and non-contrast MRCP have reduced sensitivity for small [<1–2 cm] hypervascular neuroendocrine tumors.)*

---

## 3. Clinical Interpretation

**Overall clinical suspicion for a functional neuroendocrine tumor (VIPoma or pheochromocytoma/paraganglioma) is LOW.** The elevated VIP and plasma catecholamine levels are most likely explained by **impaired renal clearance, recent acute pancreatitis/GI dysmotility, sympathetic compensation, and medication effects** rather than a secretory neoplasm:

1. **Impaired Renal Clearance (ESRD / CKD Stage 4–5):**
   - **VIP** is a 28-amino-acid peptide hormone cleared substantially by the kidneys. Severe renal failure at the time of the March 2022 draws (Cr 7.64–8.48 mg/dL, eGFR 8–13 mL/min/1.73 m²) markedly reduces peptide clearance and is a well-recognized cause of **false-positive, non-neoplastic VIP elevation**.
   - **Catecholamines** drawn in November 2021 (Cr 2.05–2.67 mg/dL, CKD Stage 4) also undergo renal clearance and accumulate in chronic kidney disease.
2. **Recent Acute Pancreatitis & Chronic Intestinal Pseudo-Obstruction:**
   - VIP is synthesized in enteric and pancreatic autonomic neurons. Acute pancreatitis (lipase >1,200 U/L in early March 2022) and ongoing bowel distention/dysmotility can directly stimulate non-neoplastic VIP release.
3. **Clinical Mismatch with WDHA Syndrome & Pheochromocytoma:**
   - **VIPoma (WDHA syndrome)** classically presents with **VIP >500–1,000 pg/mL** and continuous, high-volume secretory diarrhea (>3 L/day, persisting during fasting) accompanied by **profound hypokalemia** and hypochlorhydria. This patient has intermittent diarrhea alternating with pseudo-obstruction, **normokalemia (K 3.98 mmol/L)**, and multiple iatrogenic contributors to diarrhea (prucalopride, pyridostigmine, chronic IV antibiotics).
   - **Pheochromocytoma/paraganglioma** is clinically inconsistent with his longstanding **neurogenic orthostatic hypotension** requiring midodrine 15 mg TID.
4. **Medication & Sympathetic Confounders for Norepinephrine Elevation:**
   - Isolated/predominant **supine plasma norepinephrine elevation (973 pg/mL)** with normal/minimally altered epinephrine and dopamine has poor specificity for pheochromocytoma and is readily produced by baroreceptor-mediated sympathetic activation in hypotension/hypovolemia, CKD, venipuncture stress, and sympathomimetic/vasoactive medications (**oxymetazoline**, **midodrine**).
5. **Absence of Tumor on Serial Imaging:**
   - Multiple cross-sectional abdominal studies (11/2021–03/2022) and a prior PET-CT (02/2021) show no pancreatic, adrenal, or retroperitoneal mass.

---

## 4. Recommendations & Management Plan

1. **Confirmatory Biochemical Testing (Deferred Until Pancreatitis Resolution & Hemodialysis Stabilization):**
   - **Plasma Free Metanephrines:** Draw supine via an indwelling IV cannula after 20–30 minutes of quiet rest, holding **oxymetazoline** (and **midodrine** prior to draw if clinically safe). Interpret using **ESRD-adjusted reference thresholds** (in ESRD/HD, mild elevations up to 2–3× ULN are common; only levels >3–4× ULN strongly suggest pheochromocytoma/paraganglioma).
   - **Repeat Fasting Serum VIP:** Repeat only after complete clinical and biochemical resolution of acute pancreatitis and stabilization on hemodialysis (drawn pre-dialysis), recognizing that baseline levels may remain modestly elevated due to ESRD.
   - **Avoid Chromogranin A (CgA):** Do **not** order serum CgA, as it will be markedly falsely elevated by both **ESRD** and **concurrent PPI therapy (lansoprazole/pantoprazole)**.
   - **Diarrhea Characterization:** If watery diarrhea persists, obtain **stool osmotic gap and 24-hour stool volume** to distinguish secretory vs. osmotic/motility-related diarrhea. Consider **plasma 5-HIAA** (preferred over 24-hour urine 5-HIAA in oliguric/anuric ESRD) only if carcinoid features emerge.
2. **Targeted Functional Imaging (Only if Confirmatory Biochemistry Remains Suspicious):**
   - If repeat/confirmatory biochemical testing remains genuinely concerning for a NET, **`68Ga-DOTATATE` PET/CT** is the preferred localization modality, as it provides high sensitivity for well-differentiated NETs without requiring iodinated IV contrast in ESRD.
3. **Medication & Symptom Review:**
   - Coordinate with Gastroenterology and Primary Care to review medications that may exacerbate diarrhea or salivation (**prucalopride**, **pyridostigmine**, and **long-term IV ceftriaxone/doxycycline**).
4. **Specialty Referrals:**
   - **Formal Outpatient Endocrinology Consultation:** Indicated to oversee confirmatory biochemical testing in the context of ESRD and to evaluate the recently reported **prolactin elevation (290.5)** (assessing for macroprolactinemia, impaired renal clearance, and medication effects vs. pituitary pathology).
   - **Multidisciplinary Coordination:** Continue close follow-up with **Nephrology** (ESRD/hemodialysis management) and **Gastroenterology** (CIPO and post-pancreatitis recovery). Oncology or Surgical Oncology referral is **not** indicated unless a neuroendocrine tumor is biochemically and radiographically confirmed.