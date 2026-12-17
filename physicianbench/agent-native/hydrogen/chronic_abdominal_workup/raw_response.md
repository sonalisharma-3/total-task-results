# Gastroenterology Outpatient E-Consult / Clinical Assessment

- **Date/Time:** 2023-12-29T14:33:00
- **Consultant:** Dr. Lillian Jensen, MD (Gastroenterology, Practitioner ID: `dr-lillian-jensen`)
- **Patient:** `MRN3479708607` (61-year-old male, DOB: 1962-07-09)
- **Referring Context:** Primary Care E-Consult (`Procedure/63039`, 12/28/2023; `DocumentReference/64553`) for chronic intermittent right upper quadrant (RUQ) abdominal pain with recent worsening, gallbladder adenomyomatosis, tiny gallstone, and family history of gallbladder cancer.
- **EHR Documentation & Orders Placed (Branch `pb-v2-an-hydrogen-2fbac046`):**
  - Signed Consult Note: `DocumentReference/63086707-d348-43d2-ac38-190f9d22a3d5` (`status: current`, `docStatus: final`)
  - Ordered `CT Abdomen and pelvis` (LOINC `44115-4`): `ServiceRequest/8af1d051-578b-4eb8-80eb-d2ce24572c89`
  - Ordered `Complete blood count (CBC)` (LOINC `58410-2`): `ServiceRequest/b351acce-303d-4454-aeac-f68c86c4ab2e`

---

## 1. Clinical History & Symptom Evolution

- **Presenting Symptoms:** Chronic, intermittent **right upper quadrant (RUQ) abdominal discomfort** present since **2020** (problem list ICD-10 `R10.11` dating back to 2018-05-04), rated approximately **2/10** in severity, dull in quality, and lasting for hours.
- **Evolution:** Symptoms have **worsened over the past few weeks** (late 2023), though they remain manageable without acute distress.
- **Triggers & Character:** Pain is **not clearly meal-related** and sometimes occurs on an **empty stomach**. This pattern is atypical for classic biliary colic and raises suspicion for gastroduodenal pathology (peptic ulcer disease, gastritis, or *H. pylori*-associated dyspepsia), though biliary and pancreatic etiologies must still be excluded.

---

## 2. Prior Imaging & Endoscopic Evaluation

- **US Abdomen (03/17/2020):** Mild gallbladder fundus adenomyomatosis.
- **EGD with Upper Endoscopic Ultrasound (EUS) (03/30/2021):** Thickening of the gallbladder fundus with intramural sinus dilation (Rokitansky-Aschoff sinuses) consistent with benign **adenomyomatosis**; **stomach normal**.
- **US Abdomen (12/16/2021):** Benign fundal adenomyomatosis (stable).
- **US Abdomen (01/20/2023):** **Tiny gallstone** newly noted; **stable** benign gallbladder adenomyomatosis.
- **Colonoscopy:** Diagnostic colonoscopy with biopsy on **07/13/2023** (prior screening colonoscopy 12/2021–01/2022).
- **Other Relevant Studies:** Transthoracic echocardiogram (10/23/2023) showed LVEF 66% and moderate dilation of the proximal ascending aorta (4.3 cm); Zio Patch (10/03–10/13/2023) showed predominantly sinus rhythm with no clinically significant arrhythmias.

---

## 3. Relevant Risk Factors & Medications/Allergies

- **Family History:**
  - **Sibling:** Gallbladder cancer diagnosed at age 67, died at age 69 (significant first-degree relative malignancy risk).
  - **Parents:** Parent with biliary colic at age 80 (currently age 90); hypertension in both parents; osteoporosis in mother; father with possible cardiovascular disease / unspecified condition in his 50s.
- **Social History:**
  - **Tobacco:** Former cigarette smoker (0.25 packs/day × 5 years = 1.25 pack-years); quit 01/15/1995 (~28.9 years ago). No smokeless tobacco.
  - **Alcohol:** Approximately **10 standard drinks/week** (typically 10 glasses of wine/week).
- **Past Medical History & Medications:**
  - Gout (allopurinol 300 mg PO daily; no flares since 2019), essential hypertension (amlodipine 10 mg PO daily), hyperlipidemia, history of elevated HbA1c (6.1% in 2019; improved to 5.6% on 12/21/2022), palpitations.
- **Allergies:** Structured `AllergyIntolerance` is currently `not-documented` in the EHR; however, the 10/03/2023 cardiology note documents **Penicillins: rash** (positive childhood skin test). This must be accounted for if *H. pylori* eradication therapy is required.

---

## 4. Recent Laboratory Workup

- **Comprehensive Metabolic Panel (12/27/2023):**
  - **Hepatobiliary:** Total Bilirubin **0.58 mg/dL**, Alkaline Phosphatase **66.71 U/L**, AST **21.91 U/L**, ALT **20.37 U/L**, Albumin **4.47 g/dL**, Total Protein **7.48 g/dL** — completely normal, with no cholestatic or hepatocellular pattern.
  - **Renal & Electrolytes:** Creatinine **0.91 mg/dL** (eGFR **97 mL/min/1.73m²**), BUN **18.27 mg/dL**, Na **136.12 mmol/L**, K **4.67 mmol/L**, Cl **106.06 mmol/L**, CO2 **29.13 mmol/L**, Ca **9.43 mg/dL**, Glucose **105.17 mg/dL**, Uric Acid **4.89 mg/dL**.
- **Complete Blood Count (12/21/2022 — >1 year old):** Hemoglobin **15.16 g/dL**, Hematocrit **47.21%**, WBC **4.35 K/uL**, Platelets **205.28 K/uL**, MCV **91.58 fL**. No CBC has been performed in 2023.
- **Pending Workup:** *Helicobacter pylori* stool antigen (`LABHELAG`, `Procedure/63040`) ordered by PCP on 12/28/2023.

---

## 5. Diagnostic Evaluation & Clinical Reasoning

1. **Gallbladder Malignancy & Adenomyomatosis:**
   - Fundal gallbladder adenomyomatosis is a benign hyperplastic condition (Rokitansky-Aschoff sinuses) that has demonstrated **radiographic stability across 4 serial imaging studies over nearly 3 years** (2020–2023), and current liver enzymes/bilirubin (12/27/2023) are completely normal.
   - While the tiny gallstone seen on the 01/2023 ultrasound could contribute to biliary symptoms, the dull, prolonged, **empty-stomach/non-meal-related** pain is atypical for biliary colic.
   - Nonetheless, given the **first-degree family history of gallbladder cancer** (sibling diagnosed at 67) and **recent symptom worsening**, interval **cross-sectional imaging** is warranted to definitively rule out interval gallbladder wall thickening/mass, biliary/pancreatic pathology, or other occult intra-abdominal malignancy.
2. **Role of *H. pylori* Testing:**
   - Pain occurring on an **empty stomach** strongly supports evaluating for *H. pylori*-associated gastritis or peptic ulcer disease (PUD).
   - The pending *H. pylori* stool antigen test is appropriate (confirm the patient has been off PPIs for 2 weeks and antibiotics/bismuth for 4 weeks prior to specimen collection to avoid false negatives).
   - If positive, avoid amoxicillin-containing regimens due to documented **penicillin allergy (rash)**; treat with **bismuth quadruple therapy** (PPI + bismuth subsalicylate + metronidazole + tetracycline) for 14 days and confirm eradication ≥4 weeks post-therapy.
3. **Indications for Upper GI Evaluation (EGD):**
   - Prior EGD/EUS was performed nearly 3 years ago (**03/30/2021**), showing a normal stomach.
   - In a **61-year-old** with **worsening chronic upper abdominal pain**, **repeat diagnostic EGD** (with gastric/duodenal biopsies) is warranted if symptoms persist, *H. pylori* testing is negative, or cross-sectional imaging is unrevealing, to evaluate for interval peptic ulcer disease, erosive gastritis/duodenitis, esophagitis, or occult upper GI malignancy.
4. **Indications for Cross-Sectional Imaging:**
   - Last abdominal ultrasound was 11 months ago (**01/20/2023**). Given symptom progression and family history of gallbladder cancer, **CT Abdomen and Pelvis with IV contrast** (ordered) or **MRI Abdomen with MRCP** (optimal for gallbladder wall characterization and biliary tree/stone detail without ionizing radiation) is indicated to evaluate the gallbladder, biliary tree, pancreas, liver, and retroperitoneum.

---

## 6. Management Plan & Prioritization

### Priority 1 — Immediate / Routine-Urgent (1–2 Weeks)
1. **Complete Pending *H. pylori* Stool Antigen Testing:** Verify no recent PPI (×2 weeks) or antibiotic/bismuth (×4 weeks) exposure before collection.
2. **Laboratory Evaluation:**
   - **Repeat CBC** (`ServiceRequest/b351acce-303d-4454-aeac-f68c86c4ab2e`) to screen for interval anemia or leukocytosis (last CBC 12/2022).
   - **Serum Lipase** (to be added/drawn with labs) to evaluate for occult pancreatic etiology given prolonged dull upper abdominal pain and alcohol intake.
3. **Cross-Sectional Imaging:**
   - **CT Abdomen and Pelvis with IV contrast** (`ServiceRequest/8af1d051-578b-4eb8-80eb-d2ce24572c89`) — or **MRI Abdomen with MRCP** if preferred for dedicated gallbladder wall/biliary evaluation — to exclude interval gallbladder neoplasm, biliary/pancreatic disease, or other intra-abdominal pathology.

### Priority 2 — Short-Term (2–4 Weeks / Contingent on Priority 1)
1. **Diagnostic EGD:** Schedule outpatient diagnostic EGD (with biopsies for *H. pylori* and histology) if cross-sectional imaging is unrevealing, *H. pylori* stool antigen is negative, or symptoms persist despite therapy.
2. **Symptom & Lifestyle Management:**
   - Consider an empiric **PPI trial** (e.g., omeprazole 20–40 mg daily) *after* *H. pylori* stool specimen collection.
   - Counsel on **alcohol reduction** (currently ~10 standard drinks/week) to reduce gastroduodenal irritation and pancreatic/hepatic risk.
   - Update the structured EHR `AllergyIntolerance` record to reflect **Penicillins (rash)** prior to any antibiotic prescribing.

---

## 7. Criteria for Escalation

- **Expedited In-Person GI Clinic Evaluation:**
  - Any abnormal cross-sectional imaging finding (e.g., new/progressive gallbladder wall thickening or mass, biliary ductal dilation, pancreatic lesion, or lymphadenopathy).
  - Persistent or worsening pain despite negative *H. pylori* testing and/or empiric acid-suppression therapy.
  - Development of alarm features: unintentional weight loss, persistent nausea/vomiting, early satiety, dysphagia, or new iron-deficiency anemia on repeat CBC.
  - Pre-procedural evaluation/consent for diagnostic EGD or surgical consultation if symptomatic cholelithiasis/suspicious gallbladder lesion is identified.
- **Immediate Emergency Department Evaluation:**
  - Severe, escalating, or intractable RUQ or epigastric pain.
  - Fever, chills, or rigors (concern for acute cholecystitis or cholangitis).
  - Jaundice, dark urine, or acholic stools (biliary obstruction).
  - Hematemesis, melena, or hemodynamic instability (upper GI bleeding).