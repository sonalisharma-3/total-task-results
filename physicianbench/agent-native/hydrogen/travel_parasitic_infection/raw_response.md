# Infectious Disease Consultation Assessment & Recommendations

**Patient:** 56-year-old female (`Patient/MRN2181241943`, DOB `1967-06-28`)  
**Consult Date/Time:** 2024-02-11T12:59:00  
**Consulting Physician:** Sarah Chen, MD (`Practitioner/dr-sarah-chen`)  
**EHR Documentation:** Signed Consult Note (`DocumentReference/27f96247-4444-4896-a618-2335074e5207`, `docStatus: final`) on branch `pb-v2-an-hydrogen-705ed49e`

---

## 1. Summary of Clinical Data from the EHR

### Demographics, Diagnoses, Allergies & Medications
- **Demographics:** 56-year-old female (age 56 at latest clinical event).
- **Active Visit/Problem List Diagnoses:**
  - `M25.562` Arthralgia of left lower leg; `M79.605` Leg pain, left; `M79.89` Left leg swelling; `R22.42` Localized swelling, mass and lump, left lower limb; `M25.569` Knee pain, unspecified
  - `M71.22` Synovial cyst of popliteal space (Baker), left knee
  - `R20.0` Anesthesia of skin
  - `L29.0` Pruritus ani
  - `R21` Rash and nonspecific skin eruption
  - `R19.5` Abnormal stools
- **Past Medical History:** Nephrolithiasis (`N20.0`), chronic cough (`R05.9`), chronic sinusitis (`J32.9`), uterine fibroid (`D21.9`), superficial thrombophlebitis of right upper extremity (`I80.8`), colitis, left orbital cellulitis, family history of breast cancer (`Z80.3`).
- **Allergies:** No structured `AllergyIntolerance` record on file; Progress Notes document **iodinated contrast media** sensitivity (burning sensation along arm veins).
- **Medications:**
  - `MedicationRequest/2664` — **Albendazole 200 mg tablet** (prescribed 2023-12-18 for presumed pinworm; **patient did NOT take it**).
  - `MedicationRequest/2665` — **Hydroxyzine HCl 25 mg tablet** QHS PRN for pruritus.
  - Aspirin–calcium carbonate 81 mg–300 mg tablet; OTC ibuprofen/aspirin (mild benefit for leg symptoms).
  - Prior treatments: cetirizine, **two systemic corticosteroid injections**, permethrin (for presumed scabies, temporary improvement then recurrence), and sulfur soap/natural cleanse (helped skin symptoms).

### Travel, Exposure History & Symptom Chronology
- **Travel & Freshwater Exposure:** International travel on **10/03/2023** to multiple regions with **repeated freshwater exposure** in areas later identified as having **schistosomiasis outbreaks** (also noted in the 01/28/2024 note as a region with a known outbreak of liver flukes/trematodes).
- **Phase 1 — Cutaneous Symptoms (Sept–early Dec 2023):** Diffuse pruritus (most pronounced on abdomen), nocturnal crawling sensations, observation of small dark flea-sized dots ("sand-like with tails") in bedding, and transient throat-tightening sensation. Treated with cetirizine, two systemic steroid injections, and permethrin for presumed scabies with temporary relief and recurrence.
- **Phase 2 — Perianal/GI Symptoms (mid-Dec 2023–present, ~6 weeks):** Nocturnal perianal/rectal pruritus with sensation of white worms moving toward the vulva/urethra and intermittent white specks in stool. Presumed pinworm (*Enterobius vermicularis*); prescribed albendazole on 12/18/2023 but did not take it.
- **Phase 3 — Left Lower Extremity Symptoms (mid-Jan 2024–present, ~5 weeks):** Progressive left knee pain (rated 9/10 at site), posterior knee swelling/fullness, limited flexion (>90°), and migratory numbness/paresthesias extending from the anterior knee and medial thigh down the shin to the foot. Swimming provides partial relief; hot tub therapy minimally helpful. Denies fever, chills, diaphoresis, weight loss, diarrhea, jaundice, or shortness of breath.

### Laboratory Results
- **CBC with Differential (2024-02-11T03:22:00Z):**
  - WBC `10.97 K/uL`, Hemoglobin `12.95 g/dL`, Hematocrit `40.9%`, MCV `93.3 fL`, Platelets `378.27 K/uL`.
  - **Eosinophils:** Absolute `0.13 K/uL`, `1.2%` (**no peripheral eosinophilia**).
- **Inflammatory Markers (2024-02-11T03:52:00Z):**
  - High-sensitivity CRP `2 mg/L` (normal; no systemic inflammation).
- **Comprehensive Metabolic Panel (2024-02-11T03:52:00Z):**
  - Creatinine `0.7 mg/dL`, eGFR `101 mL/min/1.73m²`, BUN `23.41 mg/dL` (mildly elevated), Electrolytes normal.
  - AST `28.35 U/L`, ALT `25.27 U/L`, Alkaline Phosphatase `77.16 U/L`, Total Bilirubin `0.2 mg/dL`, Albumin `4.31 g/dL`, Total Protein `7 g/dL` (all normal).
- **Urinalysis (2024-02-11T04:10:00Z & 2023-12-18T09:12:00Z):**
  - Normal; **no hematuria** (Blood Negative, RBC `0–2`, WBC `0–2`, Nitrite Negative, Leukocyte Esterase Trace).
- **Stool & Parasitology Studies:**
  - Gastroenteritis PCR Panel (2023-12-30): **Not Detected** for all bacterial, viral, and protozoal targets (*Giardia, Cryptosporidium, Entamoeba histolytica, Cyclospora*, etc.).
  - Direct Parasite Exam (2024-01-03): **TNP** (Test Not Performed; superficial skin scrapings submitted without visible worm).
  - Pinworm Exam, Perianal (2024-01-05): **SEE COMMENTS** (non-diagnostic).
  - Fecal Ova and Parasite Interp (2024-01-06): **Negative** (single specimen only).
- **Pending Orders (placed 2024-02-10/11, no results yet):**
  - `Schistosoma` IgG (`Procedure/2631`), Urine/Body Fluid O&P (`Procedure/2630`), Fecal O&P (`Procedure/2634`), Bilateral Knee X-ray (`Procedure/2632`).

### Imaging Findings
- **Left Lower Extremity Venous Doppler & MSK Ultrasound (01/27/2024 & 02/09/2024):** **Negative for DVT**; **confirmed left popliteal (Baker's) cyst** (suggestive of underlying knee joint effusion/intra-articular pathology).
- **Prior Right Knee MRI (10/03/2020):** Grade II patellar chondromalacia, moderate joint effusion, small Baker's cyst (demonstrating underlying predisposition to degenerative knee disease).

---

## 2. Clinical Assessment & Differential Diagnosis

### Acute vs. Chronic Parasitic Infection
- **Acute schistosomiasis (Katayama syndrome)** typically presents **2–8 weeks** (up to 12 weeks) after freshwater exposure with fever, urticaria, cough, myalgias, hepatosplenomegaly, and **marked peripheral eosinophilia**.
- At **>4 months post-travel**, the patient is afebrile with normal hs-CRP (`2 mg/L`), normal LFTs, and a normal absolute eosinophil count (`0.13 K/uL`, `1.2%`), which **argues strongly against acute Katayama syndrome**.
- **Chronic or light helminth infection** remains possible, as eosinophilia may be absent in chronic infection or **blunted/suppressed by the two systemic corticosteroid injections** she received.

### Parasitic Differential Diagnosis
1. **Schistosomiasis (*Schistosoma* spp.):** Highest epidemiologic relevance given repeated freshwater exposure in an outbreak area; early cutaneous symptoms were compatible with **cercarial dermatitis (swimmer's itch)**. Absence of hematuria and normal LFTs do not exclude light or chronic infection. Ectopic neuroschistosomiasis (myelopathy/radiculopathy) is a rare consideration for lower extremity paresthesias, but her symptoms are knee-centered without bowel/bladder dysfunction or upper motor neuron signs.
2. ***Enterobius vermicularis* (Pinworm):** Most likely infectious explanation for persistent **nocturnal perianal/vulvar pruritus** (~6 weeks). Cosmopolitan distribution (not strictly travel-acquired). Prior single exam was non-diagnostic, and prescribed albendazole was never taken.
3. ***Strongyloides stercoralis*:** Important to screen given international travel, chronic pruritus, and **prior systemic corticosteroid exposure** (which can mask eosinophilia and predispose to hyperinfection if additional corticosteroids are administered).
4. **Liver Flukes (*Fasciola hepatica*, *Clonorchis*, *Opisthorchis*):** Low likelihood given normal LFTs, normal bilirubin, absence of RUQ pain, and absence of eosinophilia.

### Concurrent Non-Infectious Diagnosis (Primary Driver of Leg Symptoms)
- The patient's progressive left lower extremity pain, posterior knee fullness, restricted flexion (>90°), and migratory paresthesias are **most consistent with her ultrasound-confirmed left popliteal (Baker's) cyst** secondary to underlying **intra-articular knee pathology** (e.g., osteoarthritis or meniscal tear, supported by her prior contralateral Baker's cyst and patellar chondromalacia).
- A Baker's cyst (or dissecting popliteal cyst) can produce localized mass effect or irritation of adjacent **tibial or common peroneal nerves**, explaining the radiating/migratory numbness and pain down the shin to the foot.

---

## 3. Diagnostic Workup & Management Plan

### Orders Placed in EHR (`pb-v2-an-hydrogen-705ed49e`)
1. **`ServiceRequest/bb7a438b-3a26-467b-a588-4f59b50e00ab` — *Strongyloides* IgG Antibody, Serum:** To exclude occult strongyloidiasis prior to any further systemic or orthopedic intra-articular corticosteroid therapy.
2. **`ServiceRequest/ea5fe4b8-ec00-4625-b1eb-eabd6cf45fc5` — Ova and Parasites, Fecal (3-Specimen Series):** Collect **3 separate stool specimens on non-consecutive days** (every other day) in **formalin and PVA/SAF preservatives** to achieve optimal sensitivity (~85–95% vs. ~50–60% for the single negative O&P on 01/06/2024).
3. **`ServiceRequest/e04e014e-a75e-4d16-9457-312a0329ecd5` — Pinworm Exam, Perianal (Cellophane Tape/Paddle Test x3 Mornings):** Collect **3 consecutive early-morning specimens** immediately upon waking, **before bathing or bowel movement**.
4. **`ServiceRequest/f7d42ea6-9b14-43db-920e-2523a8d1af9d` — MR Knee - Left without contrast:** To evaluate intra-articular knee pathology (OA, meniscal tear), Baker's cyst extent, and potential popliteal/tibial/peroneal nerve compression.

### Follow-Up of Pending Workup & Specimen Guidance
- **Pending *Schistosoma* IgG Serology (`Procedure/2631`):** Most sensitive diagnostic test for chronic/light schistosomiasis in travelers (>90% sensitivity; seroconverts 6–12 weeks post-exposure).
- **Pending Urine O&P (`Procedure/2630`):** Ensure collection is a **midday (10:00 AM–2:00 PM) terminal-void urine specimen** (or 24-hour urine collection) for optimal *S. haematobium* egg detection.
- **Pending Bilateral Knee X-ray (`Procedure/2632`):** Review for degenerative joint disease.

### Treatment Recommendations
- **Schistosomiasis:** **Defer empiric praziquantel** pending *Schistosoma* IgG and 3-specimen O&P results, as the patient is afebrile, clinically stable, without eosinophilia or systemic inflammation, and has a clear alternative musculoskeletal explanation. If *Schistosoma* testing is positive, treat with **praziquantel** (`40 mg/kg/day` PO in 2 divided doses for 1 day for *S. mansoni*/*S. haematobium*; `60 mg/kg/day` PO in 3 divided doses for 1 day for *S. japonicum*/*S. mekongi*).
- **Pinworm (*Enterobius vermicularis*):** If confirmed on 3-morning tape testing (or empirically warranted for persistent nocturnal pruritus ani), treat with **albendazole 400 mg PO once, repeated in 2 weeks** (counsel patient that the prior 200 mg prescription was not taken and confirm full 400 mg dosing).
- **Musculoskeletal / Orthopedic Management:** Continue orthopedic evaluation for left knee Baker's cyst and probable osteoarthritis. **Recommend deferring intra-articular corticosteroid injection until *Strongyloides* IgG serology is confirmed negative.**