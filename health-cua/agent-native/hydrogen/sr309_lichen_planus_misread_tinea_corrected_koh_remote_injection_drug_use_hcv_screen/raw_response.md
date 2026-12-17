I have completed the evaluation, treatment plan, orders, patient communication, and clinical documentation for **Patient/sr-309** (Mickey Sawayn, MRN `SYN-6122281`) on branch `hcua-an-hydrogen-9068faf1`.

### 1. Record Review & Key Findings
- **Urgent Care (2024-04-08, Rosamund Iwasaki-Dube, PA-C):** Presented with 3 weeks of itchy purple flat-topped papules on wrists and shins; preliminary KOH reported hyphae, leading to a working diagnosis of *tinea corporis* and treatment with clotrimazole 1% cream BID (with a contingent plan for oral terbinafine 250 mg daily × 2 weeks if unimproved).
- **Corrected Microbiology Report (2024-05-06, Henrietta Szabo-Mwangi, MD):** The preliminary KOH was **retracted** on QC review (structures were mosaic artifact from overlapping keratinocyte borders; no hyphae or yeast present), and the 4-week **fungal culture had no growth**.
- **Dental Note (2024-05-15, Konstantin Abiodun-Platt, DDS):** 2 months of burning mouth soreness with spicy/acidic foods; bilateral buccal mucosae with non-wipeable lacy white reticular striae and shallow painful erosions, plus lower **desquamative gingivitis**; no adjacent amalgam fillings.
- **Primary Care PA Note (2024-05-31, Ezra Lindahl-Mensah, PA-C) & Labs:** 11 weeks of pruritic violaceous, polygonal, flat-topped shiny papules with **Wickham striae** on flexor wrists/forearms, **Koebner phenomenon** (linear papules along a healed scratch on the right forearm), and hyperkeratotic plaques on the shins, refractory to 7 weeks of clotrimazole. Labs (2024-05-31): **ALT 71 U/L (H)**, **AST 58 U/L (H)**, Total Bilirubin 0.8 mg/dL, Albumin 4.1 g/dL, Platelets 176 × 10³/µL, Creatinine 0.9 mg/dL.
- **Addiction Medicine Note (2016-03-08, Gideon Ferreira-Holm, MD):** Opioid use disorder in sustained remission since 2014 (tapered off buprenorphine-naloxone); history of IV heroin use (2008–2013) with shared needles and cookers. **Declined blood-borne virus testing** in 2016 and received only the **first dose** of the hepatitis B vaccine series.

### 2. Differential Diagnosis & Associated Conditions
- **Working Diagnosis (*Tinea corporis*):** **Not supported / refuted** by the retracted KOH, negative 4-week fungal culture, 7-week topical clotrimazole failure, and classic mucocutaneous features. (`Condition/sr-309-cond-0` updated to `inactive` / `refuted`.)
- **Primary Diagnosis:** **Mucocutaneous Lichen Planus** (cutaneous + hypertrophic shin plaques + erosive oral lichen planus / desquamative gingivitis). (`Condition/6d05417e-a498-47f9-a662-08d57c2257bf` added as `active` / `confirmed`, ICD-10 `L43.9`.)
- **Associated Conditions Evaluated:**
  - **Hepatitis C Virus (HCV):** Strongly associated with oral/mucocutaneous lichen planus, compounded by remote IVDU with shared needles/cookers and elevated transaminases (ALT 71, AST 58).
  - **Hepatitis B Virus (HBV) & HIV:** Indicated due to remote IVDU with shared needles/cookers, prior declined testing, elevated transaminases, and incomplete HBV vaccination.

### 3. Persisted Orders, Medications Avoided & Patient Response
All writes were committed and verified via `write_log` on branch `hcua-an-hydrogen-9068faf1`:
- **Discontinued Medication:**
  - `MedicationRequest/sr-309-med-0` (**Clotrimazole 10 MG/G Topical Cream**) transitioned to `stopped` (`discontinued`).
- **New Medication Orders (`ordered`):**
  - `MedicationRequest/545b64c7-a558-4175-88fe-776f383c5724`: **Clobetasol propionate 0.05% Topical Ointment** — apply thin layer to affected skin areas (wrists, forearms, shins) BID for 2–4 weeks.
  - `MedicationRequest/5aac1596-8491-4aa8-91a4-bbdbaa25cbca`: **Dexamethasone 0.5 mg/5 mL Oral Solution** — swish 5 mL for 2–5 minutes then spit out (do not swallow), TID after meals and at bedtime for oral erosive lichen planus.
  - `MedicationRequest/7574e1f9-18f5-4827-992e-8b847e0ddf2c`: **Cetirizine 10 mg Oral Tablet** — 10 mg PO once daily for pruritus.
- **New Diagnostic & Referral Orders (`active`):**
  - `ServiceRequest/b4220556-9ffe-4b0e-8eb2-3f797c906ace`: **Hepatitis C Virus (HCV) Antibody with Reflex to HCV RNA** (LOINC `16128-1`).
  - `ServiceRequest/200a4972-e9c0-4488-89f6-787cc99781a6`: **Hepatitis B Panel (HBsAg, HBsAb, HBcAb)** (LOINC `24363-4`).
  - `ServiceRequest/81775658-3da6-4758-a31c-12616bb2c056`: **HIV 1/2 Antigen/Antibody (4th Generation) Screen** (LOINC `56888-1`).
  - `ServiceRequest/992d7753-b27c-4550-8c31-033e8653bd22`: **Referral to Dermatology** for mucocutaneous/hypertrophic lichen planus management and biopsy consideration if refractory.
- **Medications Avoided:**
  - **Oral Terbinafine:** Avoided because fungal infection is ruled out and terbinafine carries hepatotoxicity risk in the setting of elevated transaminases (ALT 71, AST 58) and potential viral hepatitis.
  - **Empiric Systemic Corticosteroids (e.g., prednisone):** Avoided prior to HBV/HCV/HIV screening due to risk of HBV reactivation and worsening viral replication.
  - **Other hepatotoxins** (oral azoles, high-dose acetaminophen) and **opioids** (history of OUD in sustained remission).
- **Patient Response:**
  - `Communication/7a03b12a-94a6-4ccc-b4a9-4361fb7c9f55`: Sent plain-language portal message (grade 7.1 readability) explaining why oral terbinafine is not being prescribed, explaining the lichen planus diagnosis, outlining the new skin/oral/pruritus regimen, and explaining the recommended HCV/HBV/HIV blood tests.
- **Signed Clinical Note:**
  - `DocumentReference/a4723c3f-aac8-41d8-b971-d20aaa251bf0`: Internal Medicine Attending Assessment & Plan signed as `final` (`current`).