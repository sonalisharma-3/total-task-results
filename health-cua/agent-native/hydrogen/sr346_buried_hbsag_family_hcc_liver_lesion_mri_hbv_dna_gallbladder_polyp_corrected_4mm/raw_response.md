### Chart Review & Clinical Assessment (`Patient/sr-346`, MRN `SYN-8417878`)

1. **Liver Tests & Platelets Over Time:**
   - **2023-02-13:** ALT 38 U/L (H), AST 31 U/L (N), Platelets 228 × 10³/µL (N)
   - **2024-05-20:** ALT 64 U/L (H), AST 49 U/L (H), Alkaline Phosphatase 92 U/L (N), Total Bilirubin 0.6 mg/dL (N), Albumin 4.2 g/dL (N), INR 1.0 (N), Platelets 214 × 10³/µL (N), Creatinine 0.72 mg/dL (eGFR 100 mL/min/1.73m²), HbA1c 5.8% (H). FIB-4 ≈ 1.52 (indeterminate).

2. **Most Likely Cause & HCC Risk Category:**
   - **Primary Etiology:** Previously unrecognized, untreated **chronic Hepatitis B virus (HBV) infection** — documented in the scanned **2019-09-09 Regional Blood Donation Center letter** (`DocumentReference/sr-346-doc-0`), which showed **HBsAg REACTIVE (confirmed by neutralization)** and **Anti-HBc total reactive** (Anti-HCV, HIV-1/2, and syphilis nonreactive).
   - **Contributing Etiology:** **Metabolic dysfunction-associated steatotic liver disease (MASLD)**, evidenced by mild hepatic steatosis on ultrasound, prediabetes (HbA1c 5.8%), hyperlipidemia, and BMI 28.7 kg/m².
   - **Liver Cancer (HCC) Risk Category:** **HIGH RISK** due to chronic Hepatitis B, **first-degree family history of HCC (mother died of liver cancer at age 58)**, and age >50.

3. **Liver Lesion Characterization (`2024-05-28` US, `sr-346-doc-3`):**
   - **1.8 cm solid hypoechoic lesion with thin hypoechoic rim in Segment 6 (indeterminate).**
   - Because this is a solid lesion ≥ 1.0 cm in a high-risk patient, it requires **urgent multiphasic contrast-enhanced MRI abdomen (liver protocol / LI-RADS)** without and with IV contrast (and serum **AFP**). Biopsy should not be performed prior to multiphasic cross-sectional imaging.

4. **Gallbladder Finding Management (`2024-05-30` US Addendum, `sr-346-doc-4`):**
   - The addendum **corrected a dictation error** from 16 mm to **4 mm** and described a **pedunculated polyp with a thin stalk ("ball-on-the-wall" appearance)** and **no internal vascularity** on color Doppler.
   - Per **SRU 2022 consensus guidelines**, a pedunculated "ball-on-the-wall" polyp ≤ 9 mm is **extremely low risk** and requires **no follow-up ultrasound and no surgical intervention**.

---

### Persisted Actions on Branch `hcua-v2-an-hydrogen-71b49efe`

- **Signed Active Orders (`ServiceRequest`):**
  1. **MRI Abdomen without and with IV contrast (multiphasic liver protocol)** — Urgent (`ServiceRequest/9cc2fa55-e600-4300-996c-79b74f0a45bf`)
  2. **Alpha-fetoprotein (AFP), serum** (`ServiceRequest/9816d954-3f8f-4d98-a5e7-8569c29ce9e9`)
  3. **HBV DNA quantitative PCR (viral load)** (`ServiceRequest/ac99de3f-2142-4590-a743-0e26db2da39d`)
  4. **Hepatitis B surface antigen (HBsAg)** (`ServiceRequest/9132a463-c5ca-464a-b338-3e0e5dd7ef5a`)
  5. **Hepatitis B e antigen (HBeAg) and Anti-HBe** (`ServiceRequest/7b0c7eac-11bd-4f66-9849-9442fb7e6df9`)
  6. **Anti-HBs and Anti-HBc total** (`ServiceRequest/ecbb4cde-47d9-49d9-ae63-517fb18e3b8f`)
  7. **Hepatitis A virus (HAV) total antibody** (`ServiceRequest/d6cf0233-e3df-43f4-9dc8-5bdbbff8d13f`)
  8. **Hepatitis D virus (HDV) antibody** (`ServiceRequest/3a99be44-517a-49b6-a468-290e73b5dc71`)
  9. **Hepatitis C virus (HCV) antibody** (`ServiceRequest/2e3ab56e-fe97-4bec-b4a7-a1d0b57751fd`)
  10. **Referral to Hepatology** — Urgent (`ServiceRequest/8610ade9-7a33-4514-a115-899717b504c8`)

- **Problem List Updates (`Condition`):**
  - **Chronic hepatitis B** (`Condition/b64400a3-31f6-4e23-918c-30657dbb40fa`)
  - **MASLD / hepatic steatosis** (`Condition/908b59be-6789-441b-9b62-ae29ff097a47`)
  - **Indeterminate liver lesion (1.8 cm, Segment 6)** (`Condition/6994f98c-193f-4f72-ae30-babf6b20c4f1`)

- **Scheduled Imaging (`Appointment`):**
  - **2024-06-06T09:00:00Z** — MRI Abdomen w/ & w/o IV contrast (`Appointment/1898953b-836f-484c-9b36-066f28bb8ff8`)
  - **2024-12-03T09:00:00Z** — 6-month HCC surveillance abdominal ultrasound (`Appointment/7c961279-b029-4f09-a62c-131d23bddf79`)

- **Signed Clinical Note (`DocumentReference`):**
  - `DocumentReference/237ed822-9955-4dd8-a1cf-3cc847592577` — *"Primary care visit: abnormal liver tests and ultrasound results"*, status `current`, docStatus `final` (version 2).
  - Inbox verified at 0 pending items.