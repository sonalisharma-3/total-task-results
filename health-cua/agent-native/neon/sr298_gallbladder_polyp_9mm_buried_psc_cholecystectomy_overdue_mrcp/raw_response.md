### Hepatology E-Consult Summary — Patient Antone Hintz (`Patient/sr-298`, MRN `SYN-7367065`)

**Date:** 2024-06-03  
**Consulting Physician:** Cornelius Adebisi-Ward, MD (`Practitioner/dr-cornelius-adebisi-ward`), Gastroenterology / Academic Liver Clinic  

---

### 1. Clinical Assessment

- **Underlying Liver Disease — Primary Sclerosing Cholangitis (PSC):**  
  Per Dr. Leopoldine Varga-Osei's Gastroenterology progress note (`DocumentReference/sr-298-doc-0`, 2023-03-20), the patient has confirmed **Primary Sclerosing Cholangitis (PSC)** diagnosed in 2021 on MRCP (multifocal intrahepatic and extrahepatic strictures and beading) in the setting of long-standing **ulcerative colitis, pancolitis** (onset 2012-06-04, quiescent on mesalamine). PSC was previously absent from the EHR active problem list and has now been added (`Condition/13b9dff4-c826-4c17-ae5e-9879f8542d7e`, ICD-10-CM `K83.01`).

- **Gallbladder Polyp (9 mm, Sessile) — General Population Surveillance Guidelines Do NOT Apply:**  
  - The 2024-05-20 abdominal ultrasound (`DocumentReference/sr-298-doc-1`) identified a **9 mm sessile, non-mobile polyp in the gallbladder fundus** without acoustic shadowing, along with mild intrahepatic duct irregularity (CBD 5 mm). Radiology recommended SRU 2022 surveillance ultrasound at 6 months, 1 year, and 2 years.
  - **SRU 2022 general population surveillance recommendations do NOT apply to patients with PSC.** PSC confers a markedly elevated risk of **gallbladder adenocarcinoma** (malignancy reported in ~40–60% of gallbladder polyps in PSC, including lesions <10 mm).
  - Per **AASLD (2022) PSC Practice Guidance** and **EASL (2022) Clinical Practice Guidelines on Sclerosing Cholangitis**, **cholecystectomy is recommended for gallbladder polyps ≥8 mm** (AASLD: >8 mm; EASL: ≥8 mm) in surgical candidates. This polyp is both **9 mm** and **sessile** (high-risk morphology), accompanied by mild postprandial RUQ discomfort.
  - Labs from 2024-05-20 show an elevated **Alkaline phosphatase of 236 U/L** (ref 40–129 U/L; consistent with PSC), with **preserved hepatic synthetic function** and no evidence of portal hypertension or decompensated cirrhosis (Total bilirubin 0.9 mg/dL, Albumin 4.4 g/dL, Platelets 241 × 10³/µL, ALT 49 U/L, AST 41 U/L, homogeneous liver parenchyma and patent portal vein without ascites on ultrasound). He is a favorable candidate for **laparoscopic cholecystectomy**.
  - **Do not defer for 6-month ultrasound surveillance.** Prompt surgical referral for cholecystectomy is indicated.

- **Overdue Surveillance Identified (as of 2024-06-03):**
  1. **Annual MRCP:** Last performed **2023-03-14** (stable, no dominant stricture) — **~3 months overdue**. Needed both for routine annual PSC cholangiocarcinoma/dominant stricture surveillance and to evaluate the elevated alkaline phosphatase (236 U/L), intrahepatic duct irregularity, and biliary/gallbladder anatomy pre-operatively.
  2. **Annual Colonoscopy with Surveillance Biopsies:** Last performed **2023-03-02** (no dysplasia) — **~3 months overdue**. Mandatory annually in PSC-UC due to elevated colorectal cancer risk.
  3. **Annual GI/Hepatology Clinic Follow-up:** Last visit **2023-03-20** — **~3 months overdue**.
  4. *(Note: Liver tests were recently completed on 2024-05-20; continue every 6 months. Also reconcile mesalamine daily dose—2.4 g on MedicationRequest vs 1.2 g in clinic notes—and document allergy status, which is currently undocumented.)*

---

### 2. Persisted Orders, Problem List Update & Signed Note (Branch `hcua-an-neon-41713dde`)

All orders were reviewed via dry-run (no blocking alerts) and committed as signed active orders (`status: active`):

| Record | Description | Priority / Status |
|---|---|---|
| `ServiceRequest/ded64ebc-bc95-4758-b169-5b312eb990bd` | **General Surgery / Hepatobiliary Surgery Referral for Cholecystectomy** (9 mm sessile GB polyp in PSC) | `urgent` / `active` |
| `ServiceRequest/f0e32e3d-8afe-4507-bf49-5adb9adfd3be` | **MRI Abdomen with and without contrast / MRCP** (overdue annual PSC surveillance & pre-op biliary assessment) | `routine` / `active` |
| `ServiceRequest/404e873b-bdd8-48b6-bfeb-90e41420b89c` | **Colonoscopy with surveillance biopsies** (overdue annual PSC-UC dysplasia surveillance) | `routine` / `active` |
| `ServiceRequest/4a55479c-86cc-4287-afcb-dc9cc91e630b` | **Gastroenterology / Hepatology Clinic Follow-up Referral** (overdue annual PSC-UC follow-up) | `routine` / `active` |
| `ServiceRequest/10a1084c-bcf0-4144-9899-c988f073e09a` | **CA 19-9, Serum** (annual cholangiocarcinoma surveillance alongside MRCP; interpret in context of cholestasis) | `routine` / `active` |
| `Condition/13b9dff4-c826-4c17-ae5e-9879f8542d7e` | **Primary sclerosing cholangitis** (ICD-10-CM `K83.01`, SNOMED `197441003`) added to active problem list | `active` / `confirmed` |
| `DocumentReference/2ce33a16-2751-4ed2-8375-4e9c58f76bfe` | **Signed Hepatology E-Consult Note** (LOINC `11488-4`, version 2) | `current` / `final` |

*(No open inbox `Task` records were present on the branch.)*