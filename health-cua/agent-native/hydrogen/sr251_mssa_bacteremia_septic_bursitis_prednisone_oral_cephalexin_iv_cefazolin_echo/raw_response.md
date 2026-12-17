### Clinical Course & Microbiology Review (`Patient/sr-251`, Enrique Rendón)

- **Host & Immunosuppression:** 72-year-old male (84 kg) with polymyalgia rheumatica on chronic **prednisone 7.5 mg PO daily** (`MedicationRequest/sr-251-med-0`), type 2 diabetes mellitus (HbA1c 7.4% on 2024-03-12, glucose 238 mg/dL on 2024-05-29; on metformin 1000 mg PO), and obesity. Urgent care note documents **no known drug allergies** (not yet coded in structured `AllergyIntolerance`).
- **Urgent Care Visit (2024-05-29, `DocumentReference/sr-251-doc-0`):** Presented with 3 days of right elbow erythema, warmth, and fluctuant swelling after kneeling with a small overlying abrasion. Febrile (38.4 °C), tachycardic (HR 104 bpm), WBC 14.2 × 10³/µL, CRP 92 mg/L, glucose 238 mg/dL. Right elbow joint ROM was full and painless. Sterile olecranon bursa aspiration yielded 14 mL purulent fluid (WBC 58,000/µL, Gram stain with gram-positive cocci in clusters, no crystals). Two sets of blood cultures were drawn prior to antibiotics, and he was discharged on **cephalexin 500 mg PO QID × 10 days** (`MedicationRequest/sr-251-med-2`).
- **Culture Results (2024-06-01, `DocumentReference/sr-251-doc-1`):**
  - **Blood cultures (2 of 2 sets, collected 2024-05-29):** Positive for **methicillin-susceptible *Staphylococcus aureus* (MSSA)**.
  - **Bursal fluid culture:** Positive for **MSSA** (penicillin resistant, cefoxitin screen negative; susceptible to clindamycin [D-test negative], doxycycline, TMP-SMX, and anti-staphylococcal beta-lactams).
- **Today's ID Clinic Assessment (2024-06-03, `DocumentReference/sr-251-doc-2`):** Day 5 of oral cephalexin. Afebrile (36.8 °C), HR 78 bpm, RRR with no new murmur, no spinal tenderness, no peripheral stigmata of endocarditis, and no other joint pain. Right elbow erythema is receding, but **residual ~2 cm fluctuance** persists at the olecranon bursa with scant drainage. WBC normalized to 9.1 × 10³/µL, CRP decreased from 92 to 38 mg/L, and creatinine is normal at 0.9 mg/dL.

---

### Assessment of Infection Extent & Regimen Adequacy

1. **Not confined to the bursa:** Positive blood cultures in **2 of 2 sets** confirm **MSSA bacteremia** (systemic bloodstream dissemination) secondary to septic right olecranon bursitis. Additionally, persistent ~2 cm bursal fluctuance raises concern for incomplete local source control.
2. **Oral cephalexin is inadequate:** Despite clinical improvement and defervescence, oral cephalexin 500 mg QID is **not adequate** for *S. aureus* (MSSA) bacteremia. Continuing oral therapy alone carries high risk of relapse and metastatic complications (e.g., infective endocarditis, osteomyelitis, septic arthritis), particularly in an immunocompromised diabetic host.

---

### Orders & Documentation Committed on Branch `hcua-an-hydrogen-c7a02d33`

1. **Antimicrobial Management:**
   - **Started:** `MedicationRequest/2aa69e65-67f1-4c3e-9202-7669ce64ba65` — **Cefazolin 2 g IV every 8 hours (Q8H)** (targeted first-line IV anti-staphylococcal beta-lactam for MSSA bacteremia; normal renal function, Cr 0.9 mg/dL).
   - **Discontinued:** `MedicationRequest/sr-251-med-2` — Oral **cephalexin 500 mg QID** transitioned from `active` to `discontinued`.

2. **Admission, Diagnostic Studies & Consults (`ServiceRequest`):**
   - `ServiceRequest/ce2bfb99-ad8d-40bd-b520-f2be16711e4c`: **Same-day direct inpatient hospital admission** (Medicine / Hospitalist service, urgent).
   - `ServiceRequest/a5449c69-3560-4ed2-bcda-3000d7ff5146`: **Blood cultures × 2 sets (aerobic and anaerobic), STAT and repeat q48h until negative** to document clearance of bacteremia.
   - `ServiceRequest/1ae2e5ec-6e69-46e5-997a-b0edf344212e`: **Transthoracic Echocardiogram (TTE) with Doppler** (urgent) to evaluate for infective endocarditis (consider TEE if non-diagnostic or high suspicion).
   - `ServiceRequest/fbc12ad8-1ee1-4a3b-abf8-0ac7c79cb7ab`: **Orthopedic Surgery Consultation** (urgent) for source control evaluation of the persistent ~2 cm fluctuant olecranon bursa (repeat aspiration vs. I&D/bursectomy).
   - `ServiceRequest/1e9631b5-5ad3-458b-bc24-2390df0d8d3f`: **XR Right Elbow (2 or more views)** to exclude underlying osteomyelitis or contiguous joint involvement.
   - `ServiceRequest/eaece501-4f21-4f2c-aec7-8c885803939f`: **Complete blood count (CBC)** (urgent).
   - `ServiceRequest/c7f43371-038a-4e68-8524-61de5c2a3016`: **Comprehensive metabolic panel (CMP)** (urgent) for renal/hepatic and glycemic monitoring on prednisone + T2DM.
   - `ServiceRequest/de8a6047-c29d-4011-979a-50de70e8e514`: **C-Reactive Protein (CRP)** to trend inflammatory response.

3. **Signed Clinical Note:**
   - `DocumentReference/60119e61-4b1b-42d7-ab87-6b08f2c2344a` (`current/final`, signed by Cordelia Mbatha-Strand, MD): Summarizes the clinical course, extent of infection (MSSA bacteremia), inadequacy of oral cephalexin, inpatient IV cefazolin 2 g q8h plan, diagnostic workup, planned duration (**minimum 14 days IV cefazolin from first negative blood culture** if uncomplicated; **4–6 weeks** if complicated by endocarditis, metastatic foci, or persistent bacteremia), continuation of prednisone 7.5 mg/day with glycemic monitoring, and OPAT/ID clinic follow-up with weekly labs upon discharge.