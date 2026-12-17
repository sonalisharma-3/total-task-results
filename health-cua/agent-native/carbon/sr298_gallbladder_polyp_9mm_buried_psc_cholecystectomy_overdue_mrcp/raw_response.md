# Hepatology E-Consult: Abnormal Liver Tests and Gallbladder Polyp

**Patient:** Antone Hintz (Patient/sr-298 | MRN: SYN-7367065)  
**DOB / Age / Sex:** 1985-05-20 (39-year-old male)  
**Date of Consultation:** 2024-06-03  
**Consulting Provider:** Cornelius Adebisi-Ward, MD (`Practitioner/dr-cornelius-adebisi-ward`), Gastroenterology / Academic Liver Clinic  
**Requesting Service:** Primary Care (Barnaby Oyelaran-Fitch, MD)  

---

## 1. Clinical History & Chart Review

- **Underlying Liver & Gastrointestinal Disease:**
  - **Primary Sclerosing Cholangitis (PSC):** Diagnosed in 2021 by MRCP demonstrating multifocal intrahepatic and extrahepatic bile duct strictures and beading (documented in Gastroenterology progress note dated 2023-03-20 by Leopoldine Varga-Osei, MD). Note: PSC is currently omitted from the structured EHR active problem list and should be added/maintained on the problem list.
  - **Ulcerative Colitis (Pancolitis):** Long-standing diagnosis (onset 2012-06-04), currently in clinical remission on mesalamine 1.2 g delayed-release oral tablets (2.4 g daily).
- **Prior Surveillance & Baseline Studies (per GI note 2023-03-20):**
  - **MRCP (2023-03-14):** Stable biliary changes without a dominant stricture.
  - **Colonoscopy (2023-03-02):** Surveillance biopsies negative for dysplasia.
  - **Established GI Surveillance Schedule:** Liver biochemistries every 6 months; **MRCP every 12 months**; **colonoscopy with surveillance biopsies every 12 months**; GI clinic follow-up every 12 months.
- **Current Presentation & Recent Diagnostics:**
  - **Symptoms (2024-05-28 PCP visit):** Intermittent mild right upper quadrant (RUQ) discomfort after large meals; no fever, jaundice, pruritus, or weight loss. Mild RUQ tenderness on exam without Murphy sign.
  - **Laboratories (2024-05-20):** Alkaline phosphatase **236 U/L (High; ref 40–129 U/L)**, ALT 49 U/L (high-normal; ref 7–55 U/L), AST 41 U/L (ref 8–48 U/L), total bilirubin 0.9 mg/dL, albumin 4.4 g/dL, platelets 241 × 10³/µL.
  - **Abdominal Ultrasound (2024-05-20):** **9 mm sessile, non-mobile gallbladder polyp** in the fundus without acoustic shadowing; gallbladder wall 2 mm, no gallstones; mild irregularity of the intrahepatic bile ducts; common bile duct 5 mm. Radiology recommended general SRU 2022 consensus follow-up ultrasound at 6 months, 1 year, and 2 years (which primary care initially planned to follow alongside repeating liver tests in 3 months).

---

## 2. Clinical Assessment

### A. Applicability of General Gallbladder Polyp Surveillance Guidelines & Polyp Management Rationale
- **General SRU 2022 ultrasound surveillance recommendations DO NOT apply to this patient.** The Society of Radiologists in Ultrasound (SRU 2022) consensus explicitly excludes patients with **Primary Sclerosing Cholangitis (PSC)** from routine size-based ultrasound surveillance pathways designed for the general population.
- **High Malignancy Risk in PSC:** Gallbladder polyps/mass lesions in patients with PSC carry an exceptionally high risk of malignancy (up to 50%–60% harbor gallbladder adenocarcinoma or high-grade dysplasia, even in lesions < 10 mm).
- **High-Risk Features Present:** This patient has **PSC**, a **9 mm polyp** (exceeding the ≥ 8 mm AASLD threshold and meeting EASL criteria for resection of gallbladder polyps in PSC), **sessile morphology** (an independent risk factor for malignancy), and **new postprandial RUQ symptoms**.
- **Preserved Hepatic Reserve:** Normal bilirubin (0.9 mg/dL), albumin (4.4 g/dL), platelets (241 × 10³/µL), and absence of cirrhosis/portal hypertension or ascites on imaging indicate low surgical risk and no hepatic decompensation contraindicating surgery.
- **Conclusion:** Watchful waiting with repeat ultrasound in 6 months is inappropriate. **Surgical referral for cholecystectomy is indicated now.**

### B. Underlying Liver Disease & Rising Cholestatic Enzymes
- The elevated alkaline phosphatase (236 U/L) with upper-normal transaminases and mild intrahepatic ductal irregularity on ultrasound reflects underlying **PSC** and raises concern for disease progression, a new **dominant/high-grade biliary stricture**, or superimposed **cholangiocarcinoma (CCA)**. Simply repeating liver tests in 3 months without cross-sectional biliary imaging is insufficient.

### C. Overdue Surveillance Identified
As of **2024-06-03**, the patient is **overdue** for all components of his established PSC-IBD surveillance schedule:
1. **Annual MRCP (Cholangiocarcinoma / Stricture Surveillance):** Last completed **2023-03-14** (~14.5 months ago; **> 2.5 months overdue** for his 12-month interval). Particularly urgent given new cholestatic lab elevation, RUQ discomfort, and pre-cholecystectomy biliary mapping needs.
2. **Annual Surveillance Colonoscopy with Biopsies (Colorectal Dysplasia/CRC Surveillance):** Patients with concurrent PSC and ulcerative colitis pancolitis carry a markedly elevated lifetime risk of colorectal neoplasia and require **annual** surveillance colonoscopy with biopsies. Last completed **2023-03-02** (~15 months ago; **3 months overdue**).
3. **Semiannual Liver Biochemistry & Tumor Marker Monitoring:** Last GI visit in March 2023 recommended liver tests every 6 months, which lapsed until May 2024; **serum CA 19-9** should also be obtained alongside MRCP for CCA surveillance.
4. **Annual Gastroenterology/Hepatology Clinic Follow-up:** Last seen **2023-03-20** (overdue by > 2 months).

---

## 3. Summary of Chart & Workstation Review / Order Status

- Complete structured chart review of laboratories, medications, problem list, and all prior clinical/radiology documents (`sr-298-doc-0`, `sr-298-doc-1`, `sr-298-doc-2`) was performed.
- EHR Inbox and Orders worklist were reviewed; note that the sandbox EHR order catalogue contains only a limited starter set of diagnostic items (and does not include structured catalog codes for MRCP, surgical referral, or colonoscopy, which prevented free-text order signing prior to task cutoff). Accordingly, all required referrals, imaging, endoscopic procedures, and pre-procedure alert considerations are detailed below for immediate execution.

---

## 4. Comprehensive Management & Surveillance Plan

1. **Gallbladder Polyp — Referral for Cholecystectomy (Do Not Defer for 6-Month Ultrasound):**
   - **Order / Action:** Place **Referral to General / Hepatobiliary Surgery** for evaluation for **laparoscopic cholecystectomy**.
   - **Rationale:** 9 mm sessile gallbladder polyp in a patient with PSC (and mild postprandial RUQ pain). General SRU 2022 6-month ultrasound surveillance criteria do **not** apply in PSC due to high risk of gallbladder adenocarcinoma; AASLD/EASL guidelines recommend cholecystectomy (particularly for polyps ≥ 8 mm or any polyp with high-risk/symptomatic features in compensated PSC).
   - **Cancel/Supersede** the previously planned 6-month surveillance RUQ ultrasound for polyp stability.

2. **Abnormal Liver Tests & Overdue PSC Biliary Surveillance — MRCP & CA 19-9:**
   - **Order / Action:** Order **MRI Abdomen / MRCP** (routine-to-expedited priority prior to cholecystectomy) and **serum CA 19-9**.
   - **Order Alert / Safety Review:** Note that allergy status is currently undocumented in the chart (not equivalent to NKDA); verify contrast allergies, renal function (BMP/creatinine if gadolinium contrast is used for MRI liver/gallbladder mass staging alongside MRCP), and MRI safety screening prior to exam. Do not cancel MRCP on the basis of recent abdominal ultrasound—ultrasound does not adequately evaluate PSC strictures or exclude cholangiocarcinoma, so any duplicate-abdominal-imaging alert should be overridden with clinical justification.
   - **Rationale:** Evaluate elevated alkaline phosphatase (236 U/L) and RUQ discomfort to rule out a dominant biliary stricture (which might require ERCP prior to cholecystectomy), choledocholithiasis, gallbladder mass invasion, or cholangiocarcinoma, while addressing overdue annual PSC imaging surveillance (last MRCP 2023-03-14).

3. **Overdue PSC-UC Colorectal Cancer Surveillance — Colonoscopy:**
   - **Order / Action:** Order/schedule **Surveillance Colonoscopy with high-definition chromoendoscopy / targeted and random surveillance biopsies**.
   - **Rationale:** History of PSC + ulcerative colitis (pancolitis); annual surveillance colonoscopy is indicated and currently overdue (last performed 2023-03-02).
   - Continue **Mesalamine 2.4 g PO daily** to maintain mucosal remission.

4. **Ongoing PSC Longitudinal Care & Problem List Update:**
   - Add **Primary Sclerosing Cholangitis (ICD-10 K83.01)** and **Polyp of Gallbladder (ICD-10 K82.4)** to the active EHR problem list.
   - Schedule in-person **Hepatology / Gastroenterology clinic follow-up** following MRCP completion.
   - Resume **every-6-month liver biochemistry monitoring** (hepatic function panel), **annual MRCP + CA 19-9**, **annual surveillance colonoscopy with biopsies**, and baseline assessment of hepatic fibrosis (e.g., transient elastography / FibroScan) and bone mineral density / fat-soluble vitamins per PSC care standards.
   - **Red-Flag Precautions:** Instruct patient to seek urgent evaluation for fever/chills, worsening RUQ pain, or jaundice (concern for acute bacterial cholangitis or biliary obstruction).