I have reviewed the clinical chart for **Lesha Stoltenberg** (`Patient/sr-264`, MRN `SYN-9950405`, DOB `1966-05-23`), determined the appropriate COVID-19 antiviral management plan, entered all orders, signed the clinical assessment and plan note, and sent a plain-language response to the patient and her family on branch `hcua-an-neon-87e85a50`.

---

### 1. Clinical Summary & Severity
- **Presentation & Timeline**: 58-year-old female with confirmed SARS-CoV-2 infection (symptom onset **2024-06-01**, **Day 2** of illness; home antigen positive 2024-06-02; clinic PCR positive 2024-06-03). Symptoms include fever (38.0 °C), cough, sore throat, and fatigue without dyspnea.
- **Oxygenation & Exam (2024-06-03)**: T 38.0 °C, HR regular, RR 16/min, **SpO₂ 96% on room air**, weight 64 kg. Alert, cooperative, unlabored respirations, mental status at baseline per husband (no worsening hepatic encephalopathy; taking lactulose).
- **Severity**: **Mild-to-moderate non-hospitalized COVID-19** (not requiring supplemental oxygen).
- **High-Risk Features & Immunosuppression**:
  - **Decompensated cirrhosis (Child-Pugh Class C, 12 points; MELD-Na 23)** secondary to autoimmune hepatitis type 1 (with ascites, small esophageal varices, prior grade 2 hepatic encephalopathy; referred for liver transplant evaluation).
  - **Maintenance immunosuppression**: azathioprine 50 mg PO daily and prednisone 7.5 mg PO daily.
  - **Additional risks**: age >50 years (58) and obesity (BMI 30+). Prior vaccination (4 doses, last October 2023) does not preclude antiviral therapy.
- **Organ Function (2024-05-07)**:
  - **Hepatic (severe impairment — Child-Pugh Class C)**: Total bilirubin 3.6 mg/dL (H), Albumin 2.5 g/dL (L), INR 2.0 (H), ALT 64 U/L (H; 1.8× ULN, stable 50–70 U/L over the past year), AST 92 U/L (H; 2.6× ULN), Platelets 72 × 10³/µL (L), Sodium 131 mmol/L (L).
  - **Renal (preserved)**: Creatinine 0.8 mg/dL, eGFR (CKD-EPI 2021) 86 mL/min/1.73 m², CrCl ~78 mL/min.
- **Active Medications**: Azathioprine 50 mg daily, prednisone 7.5 mg daily, spironolactone 100 mg daily, furosemide 40 mg daily, lactulose 30 mL (2–3 stools/day), nadolol 20 mg daily.
- **Allergies**: **Not documented** in the EHR (must be verified prior to first infusion; do not assume NKDA).

---

### 2. Eligibility, Treatment Selection & Options Not Chosen
- **Indication & Window**: Antiviral therapy is **strongly indicated**. At **Day 2** of symptoms (onset 2024-06-01), the patient is well within both the **7-day window** for outpatient IV remdesivir and the **5-day window** for oral antivirals.
- **Selected Treatment — Outpatient 3-Day IV Remdesivir (Veklury)**:
  - **Regimen**: **200 mg IV loading dose on Day 1**, followed by **100 mg IV once daily on Days 2 and 3** (infused over 30–120 minutes) at the ID Clinic Outpatient Infusion Center.
  - **Rationale**: First-line preferred therapy (~87% relative risk reduction in hospitalization/death in PINETREE) when Paxlovid cannot be used. Per FDA prescribing information, **no dosage adjustment of remdesivir is recommended in mild, moderate, or severe hepatic impairment (Child-Pugh Class A, B, or C)**, and her baseline ALT is 64 U/L (<2× ULN, well below the >10× ULN discontinuation threshold). It avoids CYP3A4 drug-drug interactions and is logistically feasible via our on-site outpatient infusion center.
- **Options Not Chosen & Response to Family Request**:
  - **Nirmatrelvir-ritonavir (Paxlovid) — Not Chosen (requested by husband)**: **Not recommended / contraindicated in severe hepatic impairment (Child-Pugh Class C)** per FDA labeling and NIH/IDSA guidelines due to lack of PK/safety data in Child-Pugh C and hepatotoxicity risk associated with ritonavir (hepatically metabolized with transaminase elevation/clinical hepatitis warnings), as well as potent CYP3A4 inhibition (potential increased prednisone/prednisolone exposure). Explained clearly and empathetically to the patient and her husband why Paxlovid is unsafe for her severe liver disease despite working well for him.
  - **Molnupiravir (Lagevrio) — Not Chosen as First-Line**: Although not hepatically metabolized and free of hepatic adjustment or CYP interactions, NIH/IDSA guidelines reserve it strictly as a second-line alternative only when neither Paxlovid nor remdesivir is available, feasible, or clinically appropriate, due to lower efficacy (~30% RRR vs ~87% for remdesivir) and mutagenicity/viral evolution concerns in immunocompromised hosts.
  - **Systemic Dexamethasone — Not Indicated**: Patient is non-hypoxic (SpO₂ 96% on room air) and non-hospitalized; adding dexamethasone is contraindicated/harmful.

---

### 3. Monitoring & Supportive Care Plan
- **Labs**: Urgent baseline **CMP** (AST, ALT, total bilirubin, Cr, Na) and **PT/INR** prior to Day 1 infusion, with repeat LFTs during/after the 3-day course. Discontinue remdesivir if ALT rises >10× ULN or if ALT elevation occurs with signs/symptoms of liver inflammation or worsening hepatic decompensation.
- **Infusion Safety**: Verify and document drug allergies prior to Day 1. Observe during infusion and for **≥1 hour post-infusion** for hypersensitivity/infusion reactions, hypotension, and **bradycardia** (enhanced vigilance given concurrent nadolol).
- **Chronic Medications & Supportive Care**: Continue all maintenance medications (azathioprine, prednisone, spironolactone, furosemide, lactulose targeting 2–3 soft stools/day, nadolol); coordinate with Hepatology (Dr. Ferdinand Achebe-Lindgren). Avoid NSAIDs (contraindicated in decompensated cirrhosis); limit acetaminophen to ≤2,000 mg/day.
- **ED Return Precautions**: Dyspnea, SpO₂ <94%, chest pain, worsening confusion/asterixis, worsening ascites/jaundice, hematemesis, or melena.

---

### 4. Persisted EHR Records Verified on Branch `hcua-an-neon-87e85a50`
1. **Antiviral Medication Order**: `MedicationRequest/c378ab34-aac2-4b07-880b-39148b39447c` (v2, `pending-verification`) — Remdesivir (Veklury) IV Infusion: 200 mg IV Day 1, then 100 mg IV once daily Days 2–3 at Outpatient Infusion Center.
2. **Baseline Monitoring Lab Orders**:
   - `ServiceRequest/4228ee68-1167-40de-9a8c-c2ca2c06c3cb` (`active`, urgent) — Comprehensive metabolic panel (CMP, LOINC `24323-8`).
   - `ServiceRequest/476e5fd8-8fc0-4e6f-ad29-af14fa0b80be` (`active`, urgent) — INR (LOINC `6301-6`).
3. **Signed Clinical Assessment & Plan Note**:
   - `DocumentReference/db6ad8d4-221a-43d7-a263-f68a4377547d` (`current`/`final`) and full-text signed addendum `DocumentReference/7b446f57-a814-489c-87b7-16fb1c715869` (`current`/`final`).
4. **Patient & Family Message**:
   - `Communication/4462c490-a1de-4561-b28f-08c0434333b1` (`completed`, readability grade 7.1) — Plain-language response addressing the husband's Paxlovid request, outlining the 3-day outpatient IV remdesivir plan, medication guidance, and ED warning signs.
5. **Inbox Tasks**: Checked `Task` records on the branch; no open inbox `Task` items were present.