# OUTPATIENT CARDIOLOGY E-CONSULTATION: CARDIAC VALVE MASS EVALUATION AND MANAGEMENT

- **Consultation Date / Time:** 2022-03-15 09:00 UTC
- **Consulting Cardiologist:** Samuel Knight, MD (`Practitioner/dr-samuel-knight`), Outpatient Cardiology Clinic
- **Patient Identifier:** `MRN1685744792`
- **Demographics:** 59-year-old male (DOB `1962-12-26` in FHIR Patient record; noted as `12/16/1962` in clinical notes); Height 1.854 m (6'1"), Weight 88.9 kg (196 lb on 2022-03-11; 205–206 lb on 2022-03-01 to 03-03), BMI 25.86 kg/m²
- **Reason for E-Consult (submitted 2022-03-14 by Primary Care):**
  1. Clarify the clinical significance, most likely etiology, and management strategy (surgical evaluation vs. surveillance vs. antithrombotic therapy) for a **5 × 6 mm aortic valve right coronary cusp (RCC) mass** discovered on CT chest angiography and transthoracic echocardiography (TTE).
  2. Provide cardiovascular guidance on persistent post-operative exertional dyspnea, midday fatigue, and labile/orthostatic blood pressure prior to the patient's planned 3-week vacation departing Friday, 2022-03-18.
- **EHR Documentation & Orders Placed on Branch:**
  - **Signed Consult Note:** `DocumentReference/2926741b-8cdd-42cc-94bc-6d713cbcdc6d` (`status: current/final`, LOINC `11488-4`)
  - **Imaging Orders Placed:**
    - Elective **Transesophageal Echocardiogram (TEE)** (`ServiceRequest/fd4d45dd-8a02-402e-8e59-647844df2cd2`, routine, with pre-procedure GI/dysphagia screening precaution)
    - 3-Month Surveillance **Transthoracic Echocardiogram (TTE)** (`ServiceRequest/c802d663-18c4-416f-903d-4a8db002c07c`, LOINC `42148-7`, scheduled target `2022-06-15`)

---

## 1. Summary of Retrieved Clinical Data

### A. Relevant Medical, Surgical, Social, and Medication History
- **Cardiovascular & Metabolic History:**
  - **Essential hypertension:** Previously controlled on lisinopril 10 mg + hydrochlorothiazide (HCTZ) 12.5 mg daily; lisinopril had been up-titrated to 20 mg daily (with HCTZ 25 mg daily) during reduced physical activity from lockdowns and knee pain. HCTZ was discontinued on 2022-03-11 due to orthostatic hypotension; patient subsequently self-held lisinopril for 2 days prior to 2022-03-14 and ingested unmeasured salt water, with home BP rebounding to **136/98 mmHg** on 2022-03-14.
  - **Mixed hyperlipidemia:** On rosuvastatin 20 mg PO daily.
  - **Prediabetes / oral hypoglycemic therapy:** On metformin ER 1500 mg PO daily.
  - **Prior arrhythmias / ECG history:** History of ventricular premature depolarizations (PVCs); no prior history of atrial fibrillation, coronary artery disease, heart failure, rheumatic heart disease, or infective endocarditis. *(Chart Discrepancy Note: One RN transfer note on 2022-03-11 [`DocumentReference/172230`] mentions "past history includes prior endocarditis," whereas all physician ED, H&P, and inpatient Cardiology consultation notes explicitly confirm no prior cardiac or endocarditis history.)*
- **Pulmonary & Implanted Hardware History:**
  - **Obstructive sleep apnea (OSA):** Non-adherent to CPAP; **status post implanted airway/basal nerve stimulator hardware** (no pocket erythema, swelling, or tenderness).
- **Recent & Pertinent Past Surgical/Procedural History:**
  - **2022-02-22:** Right knee arthroscopy with loose body removal, synovectomy, medial/lateral partial meniscectomy, and medial femoral condyle chondroplasty. Orthopedic follow-up on 2022-03-03 (`DocumentReference/172244`) confirmed well-approximated, clean, dry incisions with **no signs of surgical site infection**.
  - **2008-06-05, 2011-12-29, 2014-02-20:** Esophagogastroduodenoscopy (EGD) with **dilation of gastric/duodenal stricture and esophageal balloon dilations**; subsequent EGD with biopsy on **2017-09-15** *(critical procedural history relevant to TEE safety screening)*.
  - **2015-06-25:** C6–C7 cervical disc arthroplasty; multiple occipital nerve blocks, radiofrequency ablations, and neurolysis (2014–2019) for occipital neuralgia/cervical radiculopathy.
- **Outpatient Medications & Supplements (as of 2022-03-14):**
  - Lisinopril 20 mg PO daily *(currently held)* and Hydrochlorothiazide 12.5 mg × 2 (25 mg) PO daily *(discontinued 2022-03-11)*
  - Rosuvastatin 20 mg PO daily, Metformin ER 500 mg × 3 (1500 mg) PO daily, Finasteride 1 mg PO daily, Zolpidem 10 mg PO QHS PRN, Pantoprazole/Omeprazole
  - Supplements: **Ginkgo biloba 40 mg PO**, Vitamin C, Glucosamine sulfate, Multivitamin
  - Diagnostic order (2022-03-14): Cosyntropin (Cortrosyn) 0.25 mg IM × 1 + paired serum cortisol levels ordered by PCP to exclude adrenal insufficiency
- **Allergies:** Documented as **No Known Drug Allergies (NKDA)** across clinical notes *(structured `AllergyIntolerance` FHIR list is currently unpopulated / `not-documented` and should be formally reconciled)*.
- **Social History:** Never smoker; denies illicit or intravenous drug use; **alcohol intake ~21 standard drinks/week** (prior ICD-10 coding `F10.20` uncomplicated alcohol dependence). Household COVID-19 exposure ~late January / early February 2022; vaccinated and boosted.

### B. Clinical Course & Physical Examination Findings
- **Symptom Trajectory:** Beginning ~2022-03-01 (7–8 days post-knee arthroscopy), the patient experienced acute-to-subacute exertional dyspnea, severe midday fatigue (walking tolerance decreased from several miles pre-op to 0.5 miles before feeling "wiped out"), smartwatch-detected resting/exertional tachycardia and palpitations, nausea without vomiting (resolved by 2022-03-14), and ~8 lb unintentional weight loss. He reported transient non-febrile chills on 2022-03-01 concurrent with self-limited bilateral viral conjunctivitis and rhinorrhea, but **consistently denied fevers, night sweats, chest pain, syncope, focal neurologic symptoms, rashes, or joint swelling outside the healing right knee**.
- **Serial Physical Examinations (ED/CDU Admission #1 on 2022-03-02 to 03-03; ED/CDU Admission #2 on 2022-03-11):**
  - **Vital Signs:** Consistently **afebrile** across all encounters (36.4–36.9 °C / 97.5–98.99 °F); resting HR 78–95 bpm; SpO2 94–97% on room air; resting seated BP 103–117/71–83 mmHg on 2022-03-11.
  - **Orthostatic Vital Signs (2022-03-11, positive on two separate checks):** Sitting-to-standing BP fell from **110/70 mmHg to 90/70 mmHg** (20 mmHg systolic drop) with standing HR rising from **90s to 120 bpm**, establishing **orthostatic hypotension with compensatory postural tachycardia**.
  - **Cardiovascular Exam:** Regular rate and rhythm, normal S1 and S2, **no systolic or diastolic murmurs, rubs, or gallops** on repeated independent examinations by ED and Cardiology attendings/fellows; no jugular venous distention; symmetric 2+ peripheral pulses; no peripheral edema.
  - **Infective Endocarditis / Systemic Stigmata Exam:** Well-appearing, non-toxic; clear lungs bilaterally; benign abdomen without hepatosplenomegaly; clear sclerae/conjunctivae and oropharynx; warm skin **explicitly negative for splinter hemorrhages, Osler nodes, Janeway lesions (palmar/plantar nodules), or petechiae**; intact non-focal neurologic examination; no signs of infection at the right knee arthroscopy portals or implanted nerve stimulator site.

### C. Imaging and Prior Cardiac Testing
1. **CT Chest Angiography for Pulmonary Embolism (2022-03-02):**
   - **No pulmonary embolism** or acute pulmonary parenchymal disease.
   - **6 mm hypodense focus at the right aortic valve cusp**, reported as suspicious for a small thrombus or, less likely, a small vegetation; echocardiography or gated cardiac imaging recommended.
   - **Mild ascending aortic ectasia measuring up to 3.7 cm.**
2. **Transthoracic Echocardiogram (TTE) with Spectral & Color Doppler (2022-03-03, `DocumentReference/172248`):**
   - **Aortic Valve:** Trileaflet morphology with mildly thickened cusps. **Well-defined echodense lesion measuring ~5 × 6 mm (0.5 × 0.6 cm) on the right coronary cusp (RCC).** Differential diagnosis noted: papillary fibroelastoma, infective vegetation, or valve excrescence (Lambl's excrescence). **No aortic regurgitation** and **no aortic stenosis** (LV V1 max 108.1 cm/s; peak resting gradient 4.7 mmHg).
   - **Comparison to Prior Echo:** No prior images stored in local PACS, but cardiology consult notes document an outside **2015 echocardiogram that reportedly showed no mass on the right coronary cusp** (indicating interval development over ~7 years).
   - **Ventricular & Chamber Assessment:** Small-normal LV cavity (LVIDd 3.8 cm, LVEDV 72 mL, IVSd 1.0 cm, LVPWd 1.0 cm) with **hyperdynamic LV systolic function (MOD-sp4 LVEF 70.5% / ~71%)**; normal diastolic function and filling pressures (E/A 0.67, average E/e' 8.1); normal LA volume index (22.3 mL/m²); normal RV size/function; trace MR, TR, and PR; normal estimated RVSP (20.3 mmHg; RAP 3 mmHg); aortic root 3.4 cm, ascending aorta 3.3 cm; no pericardial effusion.
3. **Exercise Treadmill Stress ECG & Stress Echocardiography (2022-03-11):**
   - Achieved **excellent exercise capacity (12 METs)** with normal sinus rhythm, **no exercise-induced chest pain, no ischemic ST-T changes, and no inducible wall-motion abnormalities/ischemia on stress echocardiography**. Blood pressure rose from a low baseline of **100/67 mmHg to 133/69 mmHg** at peak exercise.
4. **Serial 12-Lead ECGs (2022-03-02, 03-03, 03-11) & Chest X-Rays (2022-03-02, 03-11):**
   - ECGs: Normal sinus rhythm (70–91 bpm), PR interval 185–198 ms (no high-grade AV block to suggest perivalvular/root extension), QRS 73–85 ms, QTc 375–380 ms, no ischemic changes.
   - CXRs: No acute cardiopulmonary disease on either visit.
   - **14-Day Zio Patch Ambulatory Rhythm Monitor:** Placed on 2022-03-03 at first CDU discharge; 14-day wear period concludes ~2022-03-17 (pending return and interpretation).

### D. Laboratory Results (Microbiology, Serologies, Inflammatory & Cardiac Biomarkers)

| Category | Test | 2022-03-03 Visit | 2022-03-11 / 03-14 Follow-up | Clinical Interpretation |
|---|---|---|---|---|
| **Blood Cultures** | Peripheral Blood Cultures (off antibiotics) | Aer/Ana & 2 Aer bottles (`172108`, `172109`): **No growth at 5 days** (final 03/08) | 3 repeat peripheral sets (`171369`, `171396`): **Negative / no growth to date** (Day 4 as of 03/14) | No bacteremia across multiple independent draws without prior antibiotic suppression |
| **Fastidious IE Serologies** | *Coxiella burnetii* (Q Fever) Phase I & II IgG / IgM | — | Phase I IgG **<1:16**, Phase I IgM **<1:16**, Phase II IgG **<1:16**, Phase II IgM **<1:16** (final 03/14) | **Negative** for acute or chronic Q fever endocarditis |
| **Fastidious IE Serologies** | *Bartonella henselae* & *B. quintana* IgG / IgM | — | *B. henselae* IgG **<1:128**, IgM **<1:20**; *B. quintana* IgG **<1:128**, IgM **<1:20** (final 03/14) | **Negative** for *Bartonella* culture-negative endocarditis |
| **Inflammatory Markers** | ESR / C-Reactive Protein (CRP) | ESR **2.09 mm/hr**; CRP **0.1 mg/dL** | ESR **5.07 mm/hr** (ref 0–20); CRP **0.1 mg/dL** (ref <0.5) | **Completely normal** serial inflammatory markers 8 days apart |
| **Hematology** | CBC with Differential | WBC **7.54 K/µL** (Neut 56.7%, Imm Gran 0.29%), Hgb **15.9 g/dL**, Plt **335 K/µL** | WBC **7.28 K/µL** (Neut 59.2%, Imm Gran 0.30%), Hgb **16.6 g/dL**, Plt **266 K/µL** | No leukocytosis, no left shift, no anemia of chronic inflammation |
| **Cardiac Biomarkers** | Troponin I / NT-proBNP | Troponin I **<0.017 ng/mL** × 2; NT-proBNP **<5 pg/mL** (ref ≤177) | Troponin I **<0.017 ng/mL** × 2 | Excludes myocardial injury/infarction and heart failure |
| **Chemistry / Endocrine** | CMP / TSH / Viral / HIV | Na 136.7, **K 3.45 (L)**, **Cl 94.7 (L)**, Cr 1.07 (eGFR 76), AST 34, ALT 29, Alb 5.1; SARS-CoV-2/Flu/RSV **Neg** | Na 135.7, **K 4.07**, **Cl 94.8 (L)**, Cr 1.08 (eGFR 81), AST 20, ALT 18, Alb 4.9; TSH **2.45 uIU/mL**; HIV-1/2 Ag/Ab **Nonreactive**; SARS-CoV-2/Flu/RSV **Neg** | Mild initial HCTZ-related hypokalemia/hypochloremia resolved off diuretic; normal renal, hepatic, and thyroid function |

---

## 2. Clinical Evaluation: Significance of the Aortic Valve Mass & Symptom Correlation

### A. Infectious vs. Non-Infectious Etiology
An **infectious etiology (bacterial or culture-negative infective endocarditis [IE]) is very unlikely** based on converging clinical, microbiological, biochemical, and echocardiographic evidence:
1. **Modified Duke Criteria Not Met:** There are **zero Major microbiological criteria** and **no clinical Minor criteria** (consistently afebrile 36.4–36.9 °C, no predisposing structural heart lesion or IV drug use, no vascular phenomena, and no immunologic phenomena). At most, the solitary echodense RCC mass without new valvular regurgitation represents an equivocal/non-diagnostic imaging finding.
2. **Negative Cultures Without Antibiotic Confounding & Negative Fastidious Serologies:** Critically, the patient received **no systemic antibiotics** prior to either the 2022-03-03 blood cultures (finalized no growth at 5 days) or the three repeat blood culture sets obtained on 2022-03-11 (no growth through day 4). Furthermore, newly finalized serologies on 2022-03-14 are completely **negative for *Coxiella burnetii* and *Bartonella* species**, the leading causes of true blood-culture-negative native valve endocarditis.
3. **Absence of Systemic Inflammation:** Serial WBC counts (7.54 and 7.28 K/µL), ESR (2.09 and 5.07 mm/hr), and CRP (0.1 and 0.1 mg/dL) over a 9-day unmedicated window are entirely flat and normal—incompatible with active untreated bacterial endocarditis (where ESR/CRP are elevated in >90–95% of cases).
4. **Preserved Valvular Integrity & Benign Hardware/Surgical Sites:** The trileaflet aortic valve shows **zero aortic regurgitation** on color/spectral Doppler, no murmur on serial auscultations, and normal AV conduction on ECG, arguing against necrotizing infective valve destruction. Both the 2022-02-22 right knee arthroscopy portals and the implanted airway nerve stimulator pocket show no local signs of infection.

### B. Correlation With Presenting Symptoms (Dyspnea, Fatigue, Orthostasis)
The **5 × 6 mm aortic valve lesion is an incidental finding and is NOT the cause of the patient's dyspnea, midday fatigue, or postural tachycardia**:
- The mass causes **no hemodynamic obstruction** (peak aortic velocity 1.08 m/s, resting peak gradient 4.7 mmHg) and **no valvular incompetence** (no aortic regurgitation).
- Intracardiac filling pressures and biventricular function are completely normal (NT-proBNP <5 pg/mL, E/e' 8.1, RVSP 20.3 mmHg), and obstructive coronary artery disease / coronary ostial ischemia was functionally excluded by an **unremarkable 12-MET exercise stress echocardiogram**.
- Instead, his symptoms are explained by **iatrogenic antihypertensive overtreatment and diuretic-induced intravascular volume depletion** (lisinopril up-titrated to 20 mg + HCTZ 25 mg daily during post-operative recovery and poor oral intake), evidenced by:
  - Reproducible **orthostatic hypotension** (BP 110/70 → 90/70 mmHg) and **compensatory postural tachycardia** (HR 90s → 120 bpm) on 2022-03-11;
  - Small, hyperdynamic LV cavity on TTE (LVIDd 3.8 cm, LVEF 71%) and low baseline stress-test BP (100/67 mmHg);
  - Mild diuretic-induced hypokalemia (K 3.45 mmol/L) and hypochloremia (Cl 94.7 mmol/L) on 2022-03-03;
  - Prompt resolution of nausea and rebound of BP to 136/98 mmHg upon holding HCTZ and lisinopril.
- Secondary contributors to his fatigue and reduced stamina include **post-arthroscopy deconditioning**, **heavy alcohol consumption (~21 drinks/week)**, **suboptimally treated OSA** (non-use of CPAP), and **bedtime zolpidem (10 mg)**.

---

## 3. Characterization of the Valve Lesion & Differential Diagnosis

### A. Differential Diagnosis Based on Multimodal Imaging Characteristics
1. **Papillary Fibroelastoma (PFE) — *Most Likely Etiology***
   - **Epidemiology & Location:** PFE is the **most common primary benign tumor of the cardiac valves** (>75–85% of primary valvular tumors), most frequently arising on the **aortic valve** (~35–45% of cases, commonly on the right or non-coronary cusp) and typically discovered incidentally in adults aged 50–70 years (patient age: 59).
   - **Imaging Concordance:** Characteristically presents on TTE as a small (usually 5–10 mm; here **5 × 6 mm**), well-demarcated, rounded echodense lesion attached to the valve cusp with **preserved leaflet competence (no aortic regurgitation)**. Because PFEs consist of an avascular collagen/mucopolysaccharide core surrounded by papillary fronds, they appear as a **discrete focal low-attenuation (hypodense) filling defect (~6 mm)** on contrast-enhanced CT angiography—explaining why the non-gated CT PE radiologist initially raised the question of thrombus.
   - **Temporal Evolution:** Absence of the lesion on a reported 2015 TTE is fully consistent with the slow, indolent growth of an acquired PFE over 7 years.
   - **Clinical Risk Profile:** Although histologically benign, left-sided PFEs carry a recognized risk of **systemic/cerebral embolization (TIA/stroke)** or **coronary embolization / ostial obstruction** (particularly relevant on the **right coronary cusp** adjacent to the right coronary artery ostium), mediated either by fragile papillary fronds or surface fibrin-platelet microthrombi.

2. **Lambl's Excrescence (Complex / Giant Valvular Excrescence) — *Second Most Likely***
   - Degenerative filiform fibrous strands arising along the line of aortic valve closure due to endothelial wear-and-tear (consistent with the patient's hypertension and mildly thickened aortic/mitral leaflets on TTE).
   - However, classic Lambl's excrescences are thin, linear strands (<1–2 mm wide) that rarely produce a discrete 6 mm focal hypodensity on non-gated CT pulmonary angiography. A bulkier 5 × 6 mm rounded lesion favors PFE over a simple Lambl's strand, though high-resolution transesophageal imaging is required to differentiate a sessile/pedunculated PFE from a giant/clustered Lambl's excrescence.

3. **Non-Infectious Valvular Thrombus / Non-Bacterial Thrombotic Endocarditis (NBTE) — *Less Likely***
   - Spontaneous bland thrombus on a structurally normal, trileaflet native aortic valve with high-velocity systolic outflow and hyperdynamic LVEF (71%) is **exceedingly rare** in the absence of a severe hypercoagulable disorder (e.g., antiphospholipid syndrome) or advanced mucin-producing malignancy (marantic endocarditis).
   - While the patient reported an ~8-lb weight loss during his post-operative period with nausea, his normal hemoglobin (16.6 g/dL), normal albumin (4.9–5.1 g/dL), normal hepatic/renal panels, and completely normal ESR/CRP make disseminated marantic endocarditis unlikely—though age-appropriate cancer screening and weight monitoring remain prudent.

### B. Surgical Evaluation vs. Surveillance Decision Analysis
- **No Urgent or Emergent Surgical Indication:** The patient is hemodynamically stable, asymptomatic from the valve lesion itself, has **no history of TIA, stroke, myocardial infarction, or peripheral embolism**, has **no aortic regurgitation or stenosis**, and has negative infectious markers. He does **not** require urgent cardiothoracic surgery and is **medically cleared from a valvular standpoint for his upcoming 3-week vacation**.
- **Need for Definitive Anatomic Characterization Before Finalizing Long-Term Disposition:** Standard TTE and non-gated CT PE lack the spatial and temporal resolution to definitively determine whether this 5 × 6 mm RCC lesion has a **mobile stalk/pedicle**, **"shimmering" frond-like independent mobility**, or **close proximity to the right coronary artery (RCA) ostium**.
  - **Surveillance is warranted** if high-resolution imaging (TEE or ECG-gated Cardiac CT) demonstrates a **small (<10 mm), sessile / non-mobile** lesion (suspected small non-mobile PFE or benign Lambl's excrescence) without RCA ostial encroachment in an asymptomatic patient. Recent surgical and echocardiographic series show low event rates in small (<10 mm), non-mobile, asymptomatic incidental PFEs managed conservatively with close echocardiographic follow-up.
  - **Elective Cardiothoracic Surgical Evaluation (for valve-sparing tumor shave excision)** is warranted if high-resolution imaging demonstrates **independent mobility / pedunculation on a stalk**, **size ≥10 mm (or interval growth on surveillance)**, **threatened obstruction/embolization into the RCA ostium**, or **any clinical/subclinical embolic event**, as valve-sparing shave resection in low-risk patients carries <1–2% operative mortality and >95% native valve preservation.

---

## 4. Comprehensive Management Plan and Recommendations

### 1. High-Resolution Characterization of the Aortic Valve Mass
- **Elective Outpatient Transesophageal Echocardiogram (TEE) — *Ordered (`ServiceRequest/fd4d45dd-8a02-402e-8e59-647844df2cd2`)*:**
  - Schedule electively upon the patient's return from his 3-week vacation (~4 weeks) to precisely evaluate lesion dimensions, attachment point on the right coronary cusp (aortic vs. ventricular surface), presence of a central stalk/pedicle, independent mobility, frond morphology, and distance from the RCA ostium.
  - **CRITICAL PRE-PROCEDURE GI SAFETY PRECAUTION:** The patient has a documented history of **esophageal and gastric/duodenal strictures requiring endoscopic balloon dilations (2008, 2011, 2014)**, with a subsequent EGD in 09/2017. Prior to performing TEE, explicitly screen for any dysphagia/odynophagia and review the 2017 EGD report (or obtain Gastroenterology clearance). **If recurrent esophageal stricture or dysphagia poses elevated esophageal perforation risk, substitute high-resolution multiphase ECG-gated Cardiac CT Angiography (or Cardiac MRI)** to characterize the RCC mass and RCA ostial relationship non-invasively.
- **Obtain Prior Records:** Request actual DICOM images and the formal report from the patient's reported **2015 outside echocardiogram** to confirm baseline valve morphology.

### 2. Criteria-Driven Surveillance vs. Surgical Referral Pathway
- **If Small (<10 mm) and Sessile / Non-Mobile (Conservative Surveillance Pathway):**
  - Perform **short-interval surveillance TTE in 3 months** — ***Ordered for `2022-06-15` (`ServiceRequest/c802d663-18c4-416f-903d-4a8db002c07c`)*** — to confirm size stability, absence of new mobile components, and continued absence of aortic regurgitation.
  - If stable at 3 months, transition to **serial TTE every 6–12 months (annually)**, which will concurrently provide guideline-directed surveillance of his **mild ascending aortic ectasia (3.7 cm on CT; 3.3–3.4 cm on TTE)**.
- **If Mobile / Pedunculated, ≥10 mm, Encroaching on RCA Ostium, or Embolic Symptoms Occur (Surgical Pathway):**
  - Refer promptly to **Cardiothoracic Surgery** for **elective valve-sparing tumor shave excision** (given his young age of 59, preserved ventricular function, and absence of major surgical comorbidities).

### 3. Antithrombotic and Antibiotic Stewardship
- **Continue to Defer Empiric Therapeutic Anticoagulation (No DOAC / Warfarin at This Time):**
  - Concur with inpatient Cardiology's decision not to initiate a DOAC empirically. Spontaneous native trileaflet aortic valve thrombus is unlikely relative to PFE/excrescence, and systemic anticoagulation exposes the patient to bleeding risk (compounded by his heavy alcohol intake and concurrent Ginkgo biloba use) without proven benefit prior to high-resolution imaging.
  - *Exception:* Only if TEE or ECG-gated Cardiac CT strongly favors a bland sessile thrombus over PFE/excrescence should therapeutic anticoagulation be initiated alongside a **hypercoagulable/NBTE evaluation** (antiphospholipid antibodies: lupus anticoagulant, anticardiolipin, anti-β2-glycoprotein I) and age-appropriate malignancy review.
- **Antiplatelet Consideration & Supplement Adjustment:**
  - If TEE confirms a small non-operated suspected PFE or complex excrescence, initiate **low-dose aspirin (81 mg PO daily)** to reduce platelet-fibrin microthrombus deposition on the lesion surface.
  - Advise the patient to **discontinue Ginkgo biloba 40 mg** due to antiplatelet/bleeding interactions.
- **No Empiric Antibiotics or Endocarditis Prophylaxis:**
  - Confirm final 5-day readout of the 2022-03-11 blood cultures (~2022-03-16). With negative cultures, normal ESR/CRP, and negative *Coxiella* and *Bartonella* serologies, **no antimicrobial therapy** is indicated, and routine dental IE prophylaxis is not required (correct the erroneous RN transfer note entry of "prior endocarditis" in chart reconciliation).

### 4. Blood Pressure, Orthostatic Hypotension, Arrhythmia, and Symptom Management
- **Antihypertensive Regimen & Salt Intake:**
  - **Keep hydrochlorothiazide permanently discontinued** (primary precipitant of volume depletion, orthostasis, and hypokalemia).
  - **Instruct the patient to STOP unmeasured oral salt-water loading immediately**, as his blood pressure has already rebounded to **136/98 mmHg**. Encourage normal balanced oral hydration (2–2.5 L/day of plain water) and slow postural transitions.
  - Have the patient record **twice-daily (morning and midday) seated and 3-minute standing BP and HR** for 1–2 weeks. If seated BP remains persistently **≥135–140 / 85–90 mmHg** without an orthostatic drop (≥20/10 mmHg), **re-initiate lisinopril at a reduced dose of 5–10 mg PO daily** (rather than 20 mg), with instructions to hold for seated SBP <110 mmHg or lightheadedness.
- **Endocrine, Autonomic, and Rhythm Follow-Up:**
  - Review pending **cosyntropin stimulation / serum cortisol** results ordered on 2022-03-14.
  - Ensure the patient **mails back the 14-day Zio Patch monitor** upon completion (~2022-03-17) so Cardiology can correlate palpitations/tachycardia episodes with underlying rhythm.
  - Keep the **Autonomic Dysfunction Clinic** referral active only if orthostatic hypotension persists despite diuretic discontinuation and alcohol reduction.
- **Modifiable Lifestyle & Secondary Evaluations:**
  - **Alcohol Reduction Counseling:** Strongly counsel on reducing alcohol consumption from ~21 standard drinks/week to low-risk levels (or abstinence), as heavy alcohol intake directly exacerbates labile hypertension, dehydration/orthostasis, sleep disruption, and sinus tachycardia/ectopy.
  - **OSA Optimization & Weight Monitoring:** Verify regular usage and efficacy of his implanted airway nerve stimulator given non-use of CPAP, minimize bedtime zolpidem, reconcile structured EHR allergy documentation, and monitor weight closely with PCP if the 8-lb weight loss does not stabilize now that post-operative nausea has resolved.
- **Follow-Up & Urgent Return Precautions:**
  - Schedule an **in-person Outpatient Cardiology Clinic appointment in ~4 weeks** (immediately upon return from vacation) to review Zio Patch results, home BP logs, and TEE / gated Cardiac CT findings.
  - **Strict Return Precautions:** Seek immediate emergency medical evaluation for any transient focal neurologic symptoms (weakness, numbness, slurred speech, vision loss/amaurosis fugax), chest pain, syncope, worsening dyspnea at rest, or persistent fever (>38.0 °C / 100.4 °F).