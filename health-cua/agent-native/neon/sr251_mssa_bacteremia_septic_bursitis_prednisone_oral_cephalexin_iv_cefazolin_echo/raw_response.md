### Clinical Assessment & Actions Completed — Patient/sr-251 (Enrique Rendón, MRN SYN-4374112)

**Branch:** `hcua-an-neon-a633ae73` | **Date/Time:** `2024-06-03T15:00:00+00:00` | **Provider:** Cordelia Mbatha-Strand, MD (`Practitioner/dr-cordelia-mbatha-strand`)

---

### 1. Clinical Course & Microbiology Summary
- **Urgent Care Visit (2024-05-29):** 72-year-old male (84 kg) with polymyalgia rheumatica on chronic **prednisone 7.5 mg PO daily**, type 2 diabetes mellitus (metformin 1000 mg PO BID; HbA1c 7.4%, glucose 238 mg/dL), obesity, and daily smoking. Presented with 3 days of right posterior elbow erythema, warmth, and fluctuant swelling over a small abrasion; febrile (**38.4°C**) and tachycardic (**HR 104/min**); full, painless right elbow joint ROM. Labs: WBC 14.2 × 10³/µL, CRP 92 mg/L. Sterile bursal aspiration removed **14 mL purulent fluid** (WBC 58,000/µL, Gram stain: gram-positive cocci in clusters, no crystals). Two sets of blood cultures were drawn before antibiotics. Discharged on oral **cephalexin 500 mg QID × 10 days**.
- **Culture Results (critical result phoned 2024-06-01):**
  - **Blood cultures (2024-05-29):** **2 of 2 sets POSITIVE for methicillin-susceptible *Staphylococcus aureus* (MSSA)**.
  - **Bursal fluid culture (2024-05-29):** **POSITIVE for MSSA**.
  - **Susceptibilities:** Penicillin resistant; cefoxitin screen negative (confirms MSSA); susceptible to clindamycin (D-test negative), doxycycline, and TMP-SMX; susceptible to anti-staphylococcal beta-lactams (cefazolin, nafcillin, oxacillin).
- **Today's ID Clinic Assessment (2024-06-03, Day 5 of cephalexin):** Afebrile since 2024-05-31 (T 36.8°C, HR 78/min, Wt 84 kg), feels improved, no new murmur, no back/other joint pain, no peripheral stigmata of endocarditis; however, right olecranon bursa remains **fluctuant (~2 cm) with scant drainage**. Labs: WBC 9.1 × 10³/µL, CRP 38 mg/L (down from 92, still elevated), Creatinine 0.9 mg/dL (eGFR 91 mL/min/1.73m², CrCl 88 mL/min). Patient requested to finish oral cephalexin at home.

---

### 2. Extent of Infection & Adequacy of Current Regimen
- **Not confined to the bursa:** Confirmed **MSSA bacteremia (2/2 blood culture sets positive)** secondary to septic right olecranon bursitis in an immunocompromised, diabetic host. Residual ~2 cm fluctuance with scant drainage indicates incomplete source control, and bloodstream clearance has not been documented. Symptomatic improvement on oral therapy does not exclude persistent bacteremia, infective endocarditis (IE), or occult metastatic foci.
- **Oral cephalexin is inadequate:** Oral beta-lactams do not achieve reliable, sustained bactericidal serum/tissue levels required for *S. aureus* bacteremia and carry high risk of treatment failure, relapse, and metastatic seeding. **Oral cephalexin has been discontinued immediately.**

---

### 3. Persisted EHR Orders & Documentation (Verified on `hcua-an-neon-a633ae73`)

| Resource | Details | Status |
|---|---|---|
| `MedicationRequest/sr-251-med-2` | **Discontinued** Cephalexin 500 mg PO QID (inadequate for MSSA bacteremia) | `stopped` (`discontinued`, v3) |
| `MedicationRequest/0e131fae-1ab3-4ccc-9707-05b81a2fefb6` | **Cefazolin 2 g IV every 8 hours** (RxNorm 2180; first-line IV anti-staphylococcal beta-lactam; full dose for Cr 0.9 mg/dL / CrCl 88 mL/min) | Signed (`pending-verification`, v2) |
| `ServiceRequest/c9fbcbd6-afa0-42ca-8b64-e2e82492eeb2` | **Same-day direct inpatient hospital admission** (General Medicine / ID co-management) | `active` (urgent) |
| `ServiceRequest/c5c04e8f-8146-426c-9313-e01e931f1c97` | **Blood culture, aerobic & anaerobic (2 peripheral sets)** — STAT today & repeat q48h until negative | `active` (stat) |
| `ServiceRequest/1769c926-06ba-4a0c-ba48-901fd991078c` | **Transthoracic Echocardiogram (TTE), complete with Doppler** (escalate to TEE if nondiagnostic, persistent bacteremia, or IE/complicated features) | `active` (urgent) |
| `ServiceRequest/a06a1b46-311e-4bae-847e-30003a5a911f` | **Orthopedic Surgery Consultation** — right olecranon bursa source-control evaluation (repeat drainage vs I&D / bursectomy) | `active` (urgent) |
| `ServiceRequest/74e62e52-3f8e-44a0-9ed3-01f19b867181` | **XR Right Elbow, complete (3 views)** — rule out underlying olecranon osteomyelitis or joint effusion | `active` (urgent) |
| `ServiceRequest/877ee863-d068-4013-a3f8-5b6b50ff1dd8` | **Comprehensive Metabolic Panel (CMP)** (LOINC 24323-8) — baseline hepatic/renal panel & glucose | `active` (urgent) |
| `ServiceRequest/0a26f65e-eca0-4ac4-b8b1-5a19bd30f0b9` | **Complete Blood Count (CBC)** (LOINC 58410-2) — baseline prior to prolonged IV beta-lactam | `active` (urgent) |
| `Condition/cc4f10dd-5c89-4b0d-a62d-8cb2b75dac41` | **Methicillin-susceptible *S. aureus* (MSSA) bacteremia** (ICD-10 `A41.01`, SNOMED `445005008`) | `active` / `confirmed` |
| `DocumentReference/cc9ecce0-276f-4175-9e8d-d1a01f815b3e` | **Signed Infectious Diseases Clinic Assessment & Plan Note** (includes full clinical review, rationale for IV cefazolin over oral/vancomycin/nafcillin, diagnostic workup, prednisone/diabetes management, duration criteria, and OPAT/ID follow-up plan) | `current` / `final` (v2) |

---

### 4. Planned Duration & Follow-up
- **Duration (counted from first negative blood culture on effective IV therapy):**
  - **Minimum 14 days IV cefazolin** *only if* all uncomplicated SAB criteria are met (negative echo excluding IE, no implanted devices, negative repeat blood cultures today, defervescence within 72 hours, no metastatic foci, and definitive bursal source control).
  - **4–6 weeks IV cefazolin** if complicated SAB (persistent bacteremia, infective endocarditis [6 weeks], olecranon osteomyelitis or other metastatic focus, or incomplete source control).
- **Comorbidities:** Continue maintenance **prednisone 7.5 mg PO daily** (avoid abrupt cessation/adrenal insufficiency) with close inpatient glycemic management. Verify absence of beta-lactam allergy prior to first IV dose (formal AllergyIntolerance not yet structured in EHR, though NKDA documented in urgent care and patient tolerated 5 days of cephalexin).
- **Follow-up:** Daily inpatient ID co-management, repeat blood cultures q48h until negative, PICC/OPAT transition once cleared and stable with weekly CBC/CMP/CRP monitoring, and ID clinic follow-up within 1–2 weeks of discharge and at end of therapy.