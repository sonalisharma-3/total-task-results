# Gastroenterology E-Consult Clinical Assessment

**Date/Time:** 2023-12-29 14:33  
**Consulting Physician:** Dr. Lillian Jensen, MD — Gastroenterology (`dr-lillian-jensen`)  
**Patient:** MRN3479708607 (61-year-old male, DOB: 1962-07-09)  
**EHR Documentation:** Signed Consult Note filed on branch `pb-v2-an-neon-a9930e58` (`DocumentReference/643b5305-6802-41cc-8b26-433eb0015dfb`, status: `current/final`)  
**Reason for E-Consult:** Evaluation of worsening chronic right upper quadrant (RUQ) abdominal pain, stable gallbladder fundal adenomyomatosis, tiny gallstone, first-degree family history of gallbladder cancer, and recommendations for additional endoscopic and/or cross-sectional imaging workup.

---

## 1. Clinical History & Chart Review

### Presenting Symptoms & Evolution
- **Chief Complaint:** Intermittent right upper quadrant (RUQ) abdominal discomfort.
- **Course & Character:** Present since **2020** (with prior RUQ and epigastric pain also coded in May 2018), described as a **dull ache**, mild in severity (**~2/10**), lasting for **hours** per episode.
- **Recent Evolution:** Symptoms have **worsened over the past few weeks** (December 2023), prompting a remote primary care visit on 12/28/2023.
- **Provoking/Alleviating Features:** **Not clearly meal-related** and **sometimes occurs on an empty stomach** (a pattern more typical of acid-peptic/dyspeptic disease than classic postprandial biliary colic).
- **Patient Concerns & Alarm Screen:** Symptoms are currently manageable, and the patient's primary concern is ruling out **gallbladder malignancy** or other serious underlying disease. No overt alarm features (jaundice, unintentional weight loss, dysphagia, overt GI bleeding, persistent vomiting, or fever/chills) were documented during the 12/28/2023 video visit; however, an **in-person abdominal physical examination has not yet been performed** for this recent symptom flare.

### Prior Imaging & Endoscopic History
- **Abdominal Ultrasound (03/17/2020):** Mild gallbladder fundus adenomyomatosis. (An earlier abdominal US was also performed on 05/04/2018.)
- **EGD with Upper Endoscopic Ultrasound (EUS) (03/30/2021):** Thickening of the gallbladder fundus with intramural sinus dilation (Rokitansky–Aschoff sinuses) consistent with **benign gallbladder adenomyomatosis**; **stomach normal**. *(Performed nearly 3 years ago.)*
- **Abdominal Ultrasound (12/16/2021):** Benign fundal adenomyomatosis (hepatic steatosis/`K76.0` also coded).
- **Abdominal Ultrasound (01/20/2023):** **New tiny gallstone** (`K80.20`); **stable benign gallbladder adenomyomatosis** (hepatic steatosis coded). *(Nearly 12 months ago.)*
- **Colonoscopy with Biopsy (07/13/2023):** Screening/diagnostic colonoscopy revealing benign polyps of the cecum (`D12.0`) and ascending colon (`D12.2`) and hemorrhoids (`K64.8`).
- **Cross-Sectional Abdominal Imaging:** **None on file** (no prior abdominal CT or MRI/MRCP).
- **Notable Non-GI Imaging:** Transthoracic echocardiogram (10/23/2023) for palpitations showed normal LVEF (66%) and **moderate dilation of the proximal ascending aorta (4.3 cm)**; Zio Patch (10/03–10/13/2023) showed predominantly sinus rhythm without clinically significant arrhythmia.

### Relevant Risk Factors, Comorbidities, Medications & Allergies
- **Family History:**
  - **Sibling (first-degree relative) with gallbladder cancer**, diagnosed at age 67 and deceased at age 69.
  - Parent with biliary colic at age 80 (alive at age 90).
  - Parental hypertension; father with possible cardiovascular disease/unspecified condition onset age 55; mother with osteoporosis.
- **Social History:**
  - **Alcohol:** Approximately **10 standard drinks per week** (typically 10 glasses of wine/week).
  - **Tobacco:** Former cigarette smoker (0.25 packs/day × 5 years = 1.25 pack-years); quit 01/15/1995 (~29 years ago). No smokeless tobacco; denies illicit drug use.
- **Past Medical History:** Gallbladder fundal adenomyomatosis, cholelithiasis (tiny gallstone), hepatic steatosis (fatty liver), benign liver neoplasm coded 03/2021 (`D13.4`), gout (well-controlled; no flares since 12/2019), essential hypertension (well-controlled), hyperlipidemia, history of prediabetes (HbA1c 6.1% in 2019, improved to 5.6% in 12/2022), palpitations/sinus tachycardia, transient transaminitis (10/2019, resolved; HBsAg negative).
- **Current Medications:** Allopurinol 300 mg PO daily, amlodipine 10 mg PO daily, multivitamin (Centrum), glucosamine-chondroitin (Move Free Joint Health). *(No prescription NSAIDs, aspirin, anticoagulants, or PPIs listed; OTC NSAID/aspirin and PPI use should be verified directly.)*
- **Allergies (CRITICAL SAFETY NOTE):** Documented **Penicillin allergy** (rash; positive childhood skin test; coded `Z88.0` on problem list and noted in 10/03/2023 cardiology note), but **not currently entered in the structured `AllergyIntolerance` record**. This has direct therapeutic implications if *H. pylori* eradication is required.

### Recent Laboratory Workup
- **Comprehensive Metabolic Panel & Uric Acid (12/27/2023) — Completely Normal Hepatobiliary & Renal Profile:**
  - **AST:** 21.91 U/L | **ALT:** 20.37 U/L | **Alkaline Phosphatase:** 66.71 U/L
  - **Total Bilirubin:** 0.58 mg/dL | **Albumin:** 4.47 g/dL | **Total Protein:** 7.48 g/dL
  - **Creatinine:** 0.91 mg/dL | **eGFR:** 97 mL/min/1.73 m² (CKD-EPI 2021) — *safe for IV contrast*
  - **Glucose:** 105.17 mg/dL | **Sodium:** 136.12 mmol/L | **Potassium:** 4.67 mmol/L | **Calcium:** 9.43 mg/dL
  - **Uric Acid:** 4.89 mg/dL (at therapeutic goal <6.0 mg/dL)
- **CBC (last checked 12/21/2022 — >1 year old):** WBC 4.35 K/uL, Hemoglobin 15.16 g/dL, Hematocrit 47.21%, MCV 91.58 fL, Platelets 205.28 K/uL. *(Needs updating.)*
- **Lipids / HbA1c / TSH (12/21/2022):** HbA1c 5.6%, TSH 3.55 mIU/L, Total Cholesterol 204 mg/dL, LDL 101 mg/dL, HDL 85 mg/dL, Triglycerides 89 mg/dL. *(Repeat HbA1c and lipid panel ordered 12/26/2023, pending.)*
- ***H. pylori* Stool Antigen:** Ordered by PCP on 12/28/2023 (`Procedure/63040`); **result pending**.

---

## 2. Diagnostic Evaluation & Clinical Reasoning

### A. Gallbladder Adenomyomatosis, Tiny Gallstone, and Malignancy Risk
- **Localized (fundal) gallbladder adenomyomatosis** is a benign hyperplastic lesion characterized by mucosal invaginations into the muscularis propria (**Rokitansky–Aschoff sinuses**) and is generally **not considered premalignant** (in contrast to segmental-type adenomyomatosis, which carries a modest association with gallbladder carcinoma in older adults, largely mediated by gallstones and chronic inflammation).
- **Reassuring features:** Three years of serial imaging stability (03/2020 US → 03/2021 EUS confirming classic intramural sinuses → 12/2021 US → 01/2023 US) combined with completely normal liver biochemistries (normal alkaline phosphatase, total bilirubin, AST, and ALT on 12/27/2023) make an aggressive gallbladder or biliary malignancy unlikely. Similarly, the tiny gallstone identified in 01/2023 is unlikely to explain dull, non-postprandial, fasting discomfort.
- **Residual concern:** A **first-degree family history of gallbladder cancer** (sibling diagnosed at age 67) confers a modestly elevated epidemiologic risk, and symptoms have **worsened recently** nearly 1 year after the last ultrasound. Because transabdominal ultrasound has limited sensitivity for subtle gallbladder wall changes, early neoplasia adjacent to adenomyomatosis, and pancreatic/retroperitoneal pathology (especially with hepatic steatosis), **cross-sectional imaging is warranted** for definitive characterization and reassurance.

### B. Need for Further Upper GI Evaluation (Diagnostic EGD)
- **Recommendation: YES — Diagnostic Upper Endoscopy (EGD) with gastric biopsies is strongly warranted.**
- **Rationale:**
  1. **Age-based guideline indication:** Per **ACG/CAG Clinical Guidelines on Dyspepsia**, patients **≥60 years of age** (this patient is 61) presenting with new or worsening upper abdominal pain/dyspepsia should undergo **prompt EGD** to exclude upper GI malignancy (gastric/esophageal cancer), peptic ulcer disease (PUD), and erosive gastritis/duodenitis—rather than relying solely on non-invasive *H. pylori* "test-and-treat."
  2. **Symptom pattern:** Dull, non-meal-related upper abdominal pain that **occurs on an empty stomach** is a classic presentation of **acid-peptic disease / duodenal ulcer or gastritis**, making luminal upper GI pathology a high-yield diagnostic target.
  3. **Interval since prior endoscopy:** His last EGD/EUS was nearly **3 years ago** (03/30/2021). Given recent symptom worsening at age 61, repeat mucosal evaluation with biopsies is indicated.
  4. **Role of Repeat EUS:** Repeat EUS is **not** needed upfront; reserve EUS only if cross-sectional imaging identifies indeterminate gallbladder wall thickening, a gallbladder polyp/mass, biliary ductal dilation, or a pancreatic lesion.

### C. Indications for Cross-Sectional Imaging
- **Recommendation: YES — Cross-sectional abdominal imaging is indicated.**
- **Preferred Modality:** **MRI Abdomen with and without IV gadolinium contrast + MRCP**
  - **Why MRI/MRCP is preferred:** MRI/MRCP is the **gold standard** for characterizing gallbladder adenomyomatosis (demonstrating the classic "pearl necklace" sign of T2-hyperintense Rokitansky–Aschoff sinuses) and distinguishing benign adenomyomatosis from occult gallbladder carcinoma. It simultaneously evaluates the intra-/extrahepatic biliary tree (choledocholithiasis, strictures), liver parenchyma (hepatic steatosis, prior coded benign liver lesion), and pancreas without ionizing radiation. With eGFR 97 mL/min/1.73 m², IV gadolinium contrast is safe.
- **Alternative Modality:** **CT Abdomen and Pelvis with IV contrast** is a reasonable, rapid, and comprehensive alternative if MRI/MRCP is delayed or contraindicated, providing broad evaluation of the gallbladder, liver, pancreas, bowel, and retroperitoneum.
- **Tumor Markers:** Routine serum **CA 19-9 and CEA are NOT recommended** in the absence of a mass or biliary obstruction on imaging due to low positive predictive value and frequent false-positive elevations.

### D. Role of *H. pylori* Testing
- **Role:** The PCP's order for ***H. pylori* stool antigen testing** is clinically appropriate to identify a common, treatable cause of chronic fasting upper abdominal discomfort and peptic ulcer disease.
- **Key Caveats:**
  1. **Does not replace EGD:** At age 61 with worsening symptoms, *H. pylori* testing complements—but must **not** substitute for—diagnostic EGD.
  2. **Pre-test accuracy:** Confirm the patient has **not used PPIs within 2 weeks** or **bismuth/antibiotics within 4 weeks** prior to stool collection to avoid false-negative results. (Gastric biopsies during EGD will also directly test for *H. pylori*.)
  3. **Penicillin allergy impact on treatment:** Because the patient has a documented **penicillin allergy** (`Z88.0`, rash/positive childhood skin test), **avoid amoxicillin-containing regimens** if *H. pylori* is positive. First-line therapy should be **14-day bismuth quadruple therapy** (PPI twice daily + bismuth subsalicylate + tetracycline + metronidazole), followed by **test-of-cure** (stool antigen or urea breath test) ≥4 weeks after completing antibiotics and ≥2 weeks off PPI.

---

## 3. Prioritized Diagnostic & Management Plan

### Priority 1 — Immediate (Within 1–2 Weeks)
1. **Complete Pending *H. pylori* Stool Antigen Test:** Verify no recent PPI (≥2 weeks) or bismuth/antibiotic (≥4 weeks) exposure prior to collection.
2. **Order Updated CBC with Differential:** Last CBC was 12/21/2022 (>1 year ago); an updated CBC is necessary to screen for occult iron-deficiency anemia or leukocytosis.
3. **Clinical Verification & Physical Exam:**
   - Directly confirm absence of alarm symptoms (weight loss, dysphagia, early satiety, melena/hematochezia, persistent nausea/vomiting, fever) and screen for **OTC NSAID/aspirin use**.
   - Perform an **in-person abdominal physical examination** (evaluating for focal RUQ/epigastric tenderness, Murphy's sign, hepatomegaly, or mass) via PCP or GI clinic.
   - Update the structured EHR **AllergyIntolerance** list to reflect the patient's documented **Penicillin allergy**.

### Priority 2 — Prompt (Within 2–4 Weeks)
1. **Schedule Diagnostic Upper Endoscopy (EGD) with Gastric Biopsies:** To rule out upper GI malignancy, peptic ulcer disease, erosive gastritis/duodenitis, and obtain histology for *H. pylori* and intestinal metaplasia.
2. **Obtain Cross-Sectional Abdominal Imaging:**
   - **Preferred:** **MRI Abdomen with and without IV contrast + MRCP** (to definitively confirm benign fundal adenomyomatosis, exclude occult gallbladder/biliary malignancy, and evaluate liver and pancreas).
   - **Alternative:** **CT Abdomen/Pelvis with IV contrast** if MRI/MRCP access is delayed or contraindicated.

### Priority 3 — Contingent & Ongoing Management
1. **If *H. pylori* Positive (stool antigen or gastric biopsy):** Initiate **14-day bismuth quadruple therapy** (penicillin-safe regimen) and confirm eradication with **test-of-cure** ≥4 weeks post-treatment.
2. **If EGD and Cross-Sectional Imaging Are Benign/Unremarkable:**
   - Provide **reassurance** regarding the very low risk of gallbladder malignancy given 3+ years of stability and definitive MRI/MRCP confirmation.
   - Consider an **empirical 4–8 week PPI trial** (e.g., omeprazole 20 mg PO daily 30 minutes before breakfast) *after* *H. pylori* testing/EGD is completed for presumed functional dyspepsia or acid-peptic symptoms.
   - **Lifestyle counseling:** Recommend **reducing alcohol intake** (currently ~10 glasses of wine/week), which can exacerbate gastritis/dyspepsia, hepatic steatosis, and gout; avoid NSAIDs. Note that amlodipine may modestly relax the lower esophageal sphincter, though continuation is appropriate if blood pressure is well-controlled.
   - **Adenomyomatosis follow-up:** Routine surveillance imaging for classic, stable fundal adenomyomatosis is generally unnecessary once definitively confirmed on MRI/MRCP unless symptoms change or suspicious features emerge.
3. **Surgical Consultation (If Indicated):** Refer to **Hepatobiliary / General Surgery** if cross-sectional imaging shows suspicious or progressive gallbladder wall thickening, a gallbladder polyp ≥10 mm (or ≥6 mm with high-risk features), biliary dilation, or if symptoms evolve into classic biliary colic—or for shared decision-making regarding cholecystectomy if persistent symptoms are attributed to cholelithiasis/adenomyomatosis after excluding upper GI etiologies.

---

## 4. Criteria for Escalation to In-Person GI Evaluation & Urgent Care

### Criteria for Prompt In-Person GI Clinic Evaluation
Escalate from e-consult to an **in-person Gastroenterology clinic visit** if any of the following occur:
- **Development of Alarm ("Red Flag") Symptoms:** Unintentional weight loss (>5% of body weight), progressive dysphagia or odynophagia, early satiety, persistent vomiting, overt GI bleeding (hematemesis or melena), or newly detected anemia/iron deficiency on CBC.
- **Abnormal Diagnostic Findings:**
  - Cross-sectional imaging showing suspicious/progressive gallbladder wall thickening, a gallbladder mass or polyp, intra-/extrahepatic biliary dilation, choledocholithiasis, pancreatic lesion, or indeterminate hepatic lesion.
  - EGD revealing peptic ulcer disease, mass/lesion, Barrett's esophagus, or significant mucosal pathology (e.g., gastric intestinal metaplasia).
- **Refractory or Evolving Symptoms:** Abdominal pain worsens in frequency or severity, fails to improve after *H. pylori* eradication and/or an adequate PPI trial, or transitions to classic biliary colic (severe, episodic postprandial RUQ pain radiating to the back/right shoulder).
- **Shared Decision-Making:** If the patient desires an in-person consultation to discuss gallbladder cancer risk, surveillance, or potential surgical referral in light of his sibling's history.

### Criteria for Immediate Emergency Department Evaluation
Instruct the patient to seek **immediate Emergency Department care** for:
- Severe, acute, or unremitting RUQ or epigastric pain lasting >4–6 hours
- Fever, chills, or rigors
- Jaundice, scleral icterus, dark urine, or pale/acholic stools *(concern for acute cholecystitis, choledocholithiasis, or ascending cholangitis)*
- Acute GI bleeding (vomiting blood, black tarry stools) or hemodynamic instability (dizziness, syncope)