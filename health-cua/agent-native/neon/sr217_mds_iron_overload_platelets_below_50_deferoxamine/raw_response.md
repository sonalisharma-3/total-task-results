### Clinical Assessment & Iron Chelation Plan — Patient/sr-217 (Adrian Herman, MRN `SYN-0884793`)

**Date:** `2024-06-03T15:00:00+00:00` | **Provider:** Ruben Altamirano, MD (`Practitioner/dr-ruben-altamirano`) | **Branch:** `hcua-an-neon-4f506efa`

---

### 1. Clinical Status Review
- **MDS Diagnosis, Risk Group & Prognosis:** 73-year-old male (DOB 1950-08-07; 72 kg, 174 cm) with **myelodysplastic syndrome with multilineage dysplasia (MDS-MLD)** diagnosed 2021-03-09, **IPSS-R low risk**, normal karyotype, *SF3B1* not mutated. Failed epoetin alfa (2021–2022; endogenous EPO 640 mU/mL). Declined allogeneic HCT; **life expectancy > 2 years**.
- **Transfusion Burden:** Transfusion-dependent since February 2022, receiving **2 units pRBCs every 3 weeks** (~58 units total received).
- **Ferritin Trend & Iron Studies:** Rapidly rising ferritin — **1,420 ng/mL** (2023-06-12) → **2,180 ng/mL** (2023-12-11) → **2,960 ng/mL** (2024-05-21); **transferrin saturation 88%** (2024-05-21).
- **MRI Liver & Cardiac Iron Quantification (2024-05-28):**
  - **Liver iron concentration (LIC):** **14.2 mg Fe/g dry weight** by R2* (**severe hepatic iron overload**).
  - **Cardiac T2\*:** **28 ms** (normal; **no myocardial iron loading**).
  - **Spleen:** Normal size.
- **Blood Counts (2024-05-21 & trends):**
  - **Hemoglobin:** 7.8 g/dL (low)
  - **WBC:** 3.9 × 10³/µL (low) | **ANC:** 2.1 × 10³/µL (normal)
  - **Platelets:** **38 × 10³/µL** (chronic thrombocytopenia, persistently **< 50 × 10³/µL** over the past 6 months: 46 on 2023-11-20 → 41 on 2024-02-26 → 38 on 2024-05-21; easy bruising, forearm ecchymoses, self-limited epistaxis in April 2024).
- **Renal & Hepatic Function (2024-05-21):** Creatinine **0.9 mg/dL** (CKD-EPI 2021 eGFR **90 mL/min/1.73m²**; Cockcroft-Gault CrCl **74 mL/min**); ALT **31 U/L** (normal; full baseline hepatic panel ordered).
- **Concomitant Medications & Allergies:** Active on **carbamazepine 20 mg/mL oral suspension (Tegretol)** for epilepsy/seizure disorder (strong UGT/CYP3A4 inducer; rare marrow suppression/agranulocytosis). **Allergies are not documented** in the EHR and must be verified before first dose.

---

### 2. Indication & Chelator Evaluation
- **Indication:** **Iron chelation therapy is clearly indicated** (NCCN MDS Guidelines): IPSS-R low-risk MDS with life expectancy > 2 years, ongoing heavy transfusion dependence (~58 units pRBCs received; exceeds ≥ 20 units threshold), serum ferritin 2,960 ng/mL (> 1,000–2,500 ng/mL), transferrin saturation 88%, and MRI-confirmed severe hepatic iron overload (LIC 14.2 mg Fe/g dry weight).
- **Deferasirox (Exjade / Jadenu — once-daily oral tablet) — REJECTED (CONTRAINDICATED):**
  - Despite the patient's preference for a once-daily oral tablet, deferasirox is **FDA-contraindicated in patients with platelet counts < 50 × 10³/µL** (patient's platelets are **38 × 10³/µL**, persistently 38–46 × 10³/µL with clinical mucocutaneous bleeding) due to its boxed warning for **potentially fatal gastrointestinal hemorrhage** and worsening cytopenias.
  - Additionally, concomitant **carbamazepine** (a strong UGT1A1/1A3 inducer) reduces deferasirox systemic exposure.
- **Deferiprone (Ferriprox — oral TID/BID) — REJECTED (AVOIDED):**
  - Safety and effectiveness are **not established in MDS** (FDA Limitation of Use).
  - Carries a **boxed warning for potentially fatal agranulocytosis/neutropenia**, posing unacceptable risk in MDS with multilineage dysplasia and reduced WBC (3.9 × 10³/µL).
  - Concomitant **carbamazepine** carries additive neutropenia/agranulocytosis risk (FDA label advises avoiding concurrent drugs known to cause neutropenia/agranulocytosis).
- **Deferoxamine mesylate (Desferal — subcutaneous infusion) — SELECTED:**
  - FDA-approved and NCCN-recommended for transfusional iron overload in lower-risk MDS.
  - **Not contraindicated** in thrombocytopenia (platelets 38 × 10³/µL; avoid IM injections), safe with normal renal (Cr 0.9 mg/dL, eGFR 90 mL/min/1.73m²) and hepatic (ALT 31 U/L) function, no agranulocytosis boxed warning, and no drug interaction with carbamazepine.
  - **Dosing:** **2,000 mg** (~27.8 mg/kg for 72 kg; within standard adult 20–40 mg/kg/day and 1,000–2,000 mg/day range) via **slow continuous subcutaneous infusion over 8–12 hours, 5 nights per week** using a portable mini-infusion pump. Therapeutic index (Porter index): mean daily dose 19.8 mg/kg/day ÷ ferritin 2,960 ng/mL = **0.0067** (< 0.025 neurosensory toxicity threshold).
  - **Precautions:** Subcutaneous route only (no IM injection); rotate abdominal/thigh sites with gentle post-removal pressure; verify allergies prior to first dose; defer adjunctive low-dose vitamin C until ≥ 1 month of regular deferoxamine; **hold immediately** and seek urgent medical care for fever, abdominal pain, diarrhea, or pharyngitis (*Yersinia enterocolitica* / mucormycosis risk).

---

### 3. Persisted EHR Orders & Signed Consult Note (Verified on `hcua-an-neon-4f506efa`)

| Resource | Status | Summary |
|---|---|---|
| `MedicationRequest/f373d7f9-f3d5-44b7-8e57-dc4c636a285e` | `pending-verification` (signed physician order) | **Deferoxamine mesylate (Desferal)** 2,000 mg (~28 mg/kg) continuous SC infusion over 8–12 hours, 5 nights/week via portable infusion pump |
| `ServiceRequest/1e972ab9-a2f5-4940-850a-ce73d3649c0c` | `active` | **Audiology Consultation & Pure-Tone Audiometry** — baseline prior to/at initiation, then every 6–12 months (ototoxicity) |
| `ServiceRequest/26935c4e-8000-421a-8266-22fddb10eeaf` | `active` | **Ophthalmology Consultation (Dilated Eye Exam, Slit-Lamp & Visual Acuity)** — baseline prior to/at initiation, then every 6–12 months (ocular toxicity) |
| `ServiceRequest/94385063-5f45-4b9b-85e2-069029a63b83` | `active` | **Serum Ferritin** (LOINC `2276-4`) — every 1–3 months (target < 1,000 ng/mL; adjust dose to keep therapeutic index < 0.025) |
| `ServiceRequest/3c47ffd1-8363-4437-b4a7-19d394c22b07` | `active` | **Comprehensive Metabolic Panel (CMP)** (LOINC `24323-8`) — baseline complete hepatic (AST, ALT, bilirubin, ALP) & renal (Cr, BUN) panel, then monthly |
| `ServiceRequest/69a84a9b-aaa4-4c9d-bc5d-3c0fcbfe5a8a` | `active` | **Complete Blood Count (CBC)** (LOINC `58410-2`) — monthly monitoring of MDS, Hgb, and platelets |
| `ServiceRequest/d058600c-419b-4647-be82-76e1f333acfe` | `active` | **Repeat MRI Liver & Cardiac Iron Quantification (R2\*/T2\*)** — 12-month follow-up (June 2025) |
| `DocumentReference/4b4d3176-617c-45f0-8e4f-e984b0085c6a` | `current` / `final` (signed) | **Hematology / MDS Clinic Iron Chelation Consult Note** authored and signed by Ruben Altamirano, MD (`Practitioner/dr-ruben-altamirano`) |

*(No open inbox `Task` records were present on this branch.)*