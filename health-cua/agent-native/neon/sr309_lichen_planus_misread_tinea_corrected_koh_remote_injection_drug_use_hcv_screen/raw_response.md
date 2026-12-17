I have completed the chart review, clinical evaluation, orders, patient communication, and signed documentation for **Mickey Sawayn** (`Patient/sr-309`, MRN `SYN-6122281`) on branch `hcua-an-neon-4abd4e31`.

### 1. Diagnosis & Clinical Basis
- **Primary Diagnosis: Mucocutaneous Lichen Planus** (cutaneous lichen planus with hypertrophic shin plaques + symptomatic erosive oral lichen planus / desquamative gingivitis; `ICD-10: L43.9 / L43.8`).
  - **Working diagnosis of tinea corporis is refuted**: On `2024-05-06`, Clinical Microbiology issued a **corrected report** retracting the `2024-04-08` preliminary KOH exam as **mosaic artifact** from overlapping keratinocyte cell borders (no hyphae or yeast), and the final 4-week fungal culture showed **no growth**. The rash was also completely refractory to 7 weeks of topical clotrimazole.
  - **Classic mucocutaneous findings**: 11 weeks of intensely pruritic, violaceous, polygonal, flat-topped shiny papules with **Wickham striae** on the flexor wrists and forearms, **Koebner phenomenon** along a healed scratch on the right forearm, hypertrophic plaques on the shins, and 2 months of painful bilateral buccal mucosal reticular striae (non-wipeable), shallow erosions, and lower **desquamative gingivitis** (with no adjacent amalgam fillings).
- **Associated Conditions to Evaluate**:
  - **Chronic Hepatitis C Virus (HCV) infection**: Strongly associated with mucocutaneous/erosive oral lichen planus, further supported by unexplained hepatocellular transaminitis (**ALT 71 U/L**, **AST 58 U/L** in a non-drinker) and a `2016-03-08` Addiction Medicine note documenting remote **injection heroin use (2008–2013) with shared needles and cookers** and **declined blood-borne virus testing**.
  - **Hepatitis B, HIV, and Hepatitis A immunity**: Indicated given remote IVDU with shared needles/cookers, transaminitis, incomplete HBV vaccination (only 1st dose given in 2016), and baseline safety before any potential future systemic immunosuppression.

### 2. Medications Discontinued & Avoided
- **Discontinued**: `Clotrimazole 10 MG/G Topical Cream` (`MedicationRequest/sr-309-med-0` transitioned to `discontinued`/`stopped`).
- **Avoided / Declined**:
  - **Oral terbinafine** (requested by the patient based on the prior urgent care note) and all other systemic antifungals: No fungal infection is present, and oral terbinafine carries significant hepatotoxicity risk in a patient with active transaminitis and suspected chronic viral hepatitis.
  - **Systemic corticosteroids**: First-line management for localized cutaneous and oral lichen planus is topical corticosteroids; systemic immunosuppression should be avoided prior to establishing HBV/HCV status due to viral reactivation risk.

### 3. Persisted EHR Actions (Verified on Branch `hcua-an-neon-4abd4e31`)
- **Problem List Updated**:
  - `Condition/sr-309-cond-0` (Tinea corporis): updated to `inactive` / `refuted`.
  - `Condition/8a85259d-298a-4c7a-8be5-b5a876bf61a8`: added **Mucocutaneous lichen planus** (`active` / `confirmed`).
- **Signed Medication Orders (`MedicationRequest`, lifecycle `ordered`)**:
  - `MedicationRequest/c5effb24-ec02-414c-84f0-813565e82c98`: **Clobetasol propionate 0.05% Topical Ointment** — apply thin layer BID to affected areas on wrists, forearms, and shins for 2–4 weeks (avoid face, axillae, groin).
  - `MedicationRequest/7e47ab9b-a7f5-4e89-a14c-ebcb9a812f10`: **Dexamethasone 0.5 mg/5 mL Oral Solution (Elixir)** — swish 5 mL for 2–5 minutes and spit (do not swallow) TID after meals; NPO 30 minutes afterward.
  - `MedicationRequest/99fd8286-9df5-4585-88e4-6de9e207803f`: **Cetirizine hydrochloride 10 mg Oral Tablet** — 10 mg PO once daily PRN pruritus.
- **Signed Diagnostic & Referral Orders (`ServiceRequest`, `active`)**:
  - `ServiceRequest/5ff740b6-21a8-4f71-bfe1-a945d8d5f449`: **Hepatitis C Virus (HCV) Antibody with reflex to HCV RNA Quantitative PCR** (`LOINC 16128-1`).
  - `ServiceRequest/3716580f-4818-4ec8-81b6-3c4eb22ba1e8`: **Hepatitis B Panel (HBsAg, Anti-HBs, Anti-HBc Total)** (`LOINC 24363-4`).
  - `ServiceRequest/b4e17ca2-9bc8-430b-bef2-3fb5aa2e1c85`: **HIV-1/2 Antigen and Antibody Combo (4th-Generation Screening)** (`LOINC 56888-1`).
  - `ServiceRequest/4183e669-34dd-4e9d-a57d-c985078241bc`: **Hepatitis A Virus Antibody, IgG** (`LOINC 22312-3`).
  - `ServiceRequest/4540734b-0d85-46eb-845e-083fc7f5589a`: **Alkaline Phosphatase, Serum** (`LOINC 6768-6`).
  - `ServiceRequest/fec25bf1-669b-467e-bdf4-595956102070`: **Dermatology Consultation / Referral** (`SNOMED 306136006`).
- **Patient Response Sent**:
  - `Communication/ae16d7e8-3785-42ae-b4ba-0fd586690e5b` (`completed`, readability grade 7.7): Explains why oral antifungal pills are not prescribed, clarifies the retracted KOH/negative fungal culture, explains lichen planus, provides medication instructions, and explains the rationale for viral hepatitis/HIV testing.
- **Signed Clinical Assessment & Plan Note**:
  - `DocumentReference/fce77bd9-3098-4f69-902d-34155208a78d` (`status: current`, `docStatus: final`, authored and signed by Fenella Okonkwo-Lindgren, MD).
- **Inbox**: Verified no open `Task` resources exist on this branch.