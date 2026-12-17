### Clinical Assessment

**Patient:** Antone Hintz (`Patient/sr-298`, MRN: `SYN-7367065`, DOB: `1985-05-20`, 39-year-old male)  
**E-Consult Date:** `2024-06-03T15:00:00+00:00`  
**Consultant:** Cornelius Adebisi-Ward, MD (`Practitioner/dr-cornelius-adebisi-ward`), Gastroenterology / Hepatology  

#### 1. Underlying Liver & Bowel Disease
- **Primary Sclerosing Cholangitis (PSC):** Diagnosed in 2021 on MRCP (multifocal intrahepatic and extrahepatic strictures and beading). Last MRCP (`2023-03-14`) was stable without a dominant stricture. Current labs (`2024-05-20`) show an isolated cholestatic elevation in **alkaline phosphatase (236 U/L [H], ref 40–129)** with normal transaminases (ALT 49 U/L, AST 41 U/L) and preserved hepatic synthetic function (Total Bilirubin 0.9 mg/dL, Albumin 4.4 g/dL, Platelets 241 × 10³/µL).
- **Ulcerative Colitis, Pancolitis:** Long-standing, clinically quiescent on **mesalamine 1.2 g delayed-release PO daily** (`MedicationRequest/sr-298-med-0`). Last colonoscopy (`2023-03-02`) with surveillance biopsies showed no dysplasia.

#### 2. Gallbladder Polyp Assessment & Rationale
- **Findings (`2024-05-20` RUQ Ultrasound):** 9 mm sessile, non-mobile polyp in the gallbladder fundus without acoustic shadowing; normal wall thickness (2 mm), no gallstones, no acute cholecystitis; mild irregularity of the intrahepatic ducts (consistent with PSC), CBD 5 mm. Patient also reports intermittent mild postprandial RUQ discomfort (`2024-05-28` PCP note).
- **Why General Surveillance Recommendations Do NOT Apply:** The radiologist recommended SRU 2022 consensus ultrasound follow-up at 6 months, 1 year, and 2 years (which applies to incidental 6–9 mm polyps in the general population). **These general population guidelines do not apply to patients with PSC.**
- **PSC-Specific Management:** Patients with PSC carry a markedly elevated risk of gallbladder dysplasia and adenocarcinoma (up to 40–60% of gallbladder polyps in PSC). Per AASLD and EASL PSC guidelines, **cholecystectomy is recommended for gallbladder polyps ≥ 8 mm in PSC** regardless of symptoms. Here, the polyp is **9 mm**, **sessile** (an additional high-risk feature), and symptomatic. The patient has well-compensated liver function (Child-Pugh A, no portal hypertension) and is an appropriate candidate for laparoscopic cholecystectomy.

#### 3. Overdue Surveillance Identified
Per the prior GI note (`DocumentReference/sr-298-doc-0`, `2023-03-20`), the patient's established surveillance schedule is:
- **Annual MRCP:** Last performed `2023-03-14` → **~3 months overdue** (due March 2024).
- **Annual Colonoscopy with Surveillance Biopsies (UC + PSC):** Last performed `2023-03-02` → **~3 months overdue** (due March 2024).
- **12-Month GI/Hepatology Clinic Follow-up:** Last visit `2023-03-20` → **~3 months overdue** (due March 2024).

---

### Actions Completed in the EHR (Branch `hcua-v2-an-hydrogen-5276347f`)

#### Signed / Active Orders (`ServiceRequest`)
1. **General Surgery / Hepatobiliary Surgery Referral (`ServiceRequest/6a314aa9-c21f-4417-92f1-53a4f2250fa3`)**  
   - *Indication:* 9 mm sessile gallbladder polyp in PSC; evaluate for laparoscopic cholecystectomy (do not pursue 6-month US surveillance).
2. **MRCP — Magnetic Resonance Cholangiopancreatography (`ServiceRequest/d1dea8db-a27e-45dc-98f5-e93419753761`)**  
   - *Indication:* Overdue annual PSC surveillance (last `2023-03-14`) and evaluation of elevated alkaline phosphatase (236 U/L) / mild intrahepatic duct irregularity to exclude dominant stricture or cholangiocarcinoma, and for preoperative biliary staging.
3. **Colonoscopy with Surveillance Biopsies (`ServiceRequest/29401f53-3cca-451d-adb3-fd45a461ee6d`)**  
   - *Indication:* Overdue annual colorectal dysplasia surveillance for UC pancolitis with PSC (last `2023-03-02`).
4. **Gastroenterology / Hepatology Clinic Follow-up (`ServiceRequest/bf5a1a39-1514-4e29-b490-99b4cdbca195`)**  
   - *Indication:* Overdue 12-month follow-up to review MRCP, colonoscopy, and surgical/pathology outcomes.

*(Note: The EHR Inbox showed 0 pending items. The Hepatology E-Consult note (`Consult note (11488-4)`) was populated in the EHR "New note" dialog, and final Save/Sign in the dialog remained pending when tool execution concluded; the complete consult note is included below.)*

---

### Management & Surveillance Plan (Consult Note)

1. **Gallbladder Polyp (9 mm, sessile in PSC):** Refer to General Surgery / Hepatobiliary Surgery for **laparoscopic cholecystectomy** (ordered). Do **not** follow the 6-month ultrasound surveillance recommendation.
2. **Biliary / PSC Surveillance:** Perform **MRCP** now (ordered) to evaluate elevated alkaline phosphatase (236 U/L), rule out dominant stricture or cholangiocarcinoma, and stage biliary anatomy preoperatively. Resume **annual MRCP** surveillance thereafter.
3. **Colorectal Dysplasia Surveillance:** Perform **colonoscopy with surveillance biopsies** now (ordered) given UC pancolitis + PSC. Resume **annual colonoscopy with surveillance biopsies** thereafter.
4. **Laboratory Monitoring:** Repeat liver panel (alkaline phosphatase, ALT, AST, total bilirubin, albumin) **every 6 months** per PSC protocol (or sooner postoperatively / if symptoms change).
5. **UC Maintenance:** Continue **mesalamine 1.2 g delayed-release PO daily**.
6. **Follow-up & Return Precautions:** Outpatient **GI/Hepatology follow-up** (ordered). Advised to seek urgent care for fever, chills, worsening RUQ pain, jaundice, or pruritus.