I have completed the Infectious Diseases consultation for **Loyd Schuster** (`Patient/sr-212`, MRN `SYN-9469998`), entered all diagnostic and consultation orders in the EHR, and signed the Infectious Diseases Consultation Note on branch `hcua-an-neon-f6881149`.

---

### 1. Clinical History, Key Exposure & Host Factors
- **Critical Epidemiologic Exposure (from 2023-12-18 RN wound check note, Beatrix Lund, RN):** On ~**2023-12-16**, the patient sustained a 2.5 × 1.0 cm superficial abrasion on the right forearm near the elbow while **cleaning his home saltwater aquarium bare-handed**. He did not connect this injury to his elbow swelling ("without recalled trauma" at urgent care).
- **Course & Aspirate Findings:**
  - **~Mid-Jan 2024 (~3–4 weeks post-aquarium abrasion):** Onset of indolent right elbow swelling.
  - **2024-02-05 (Urgent Care):** 4 cm fluctuant right olecranon bursa, afebrile, full ROM. Aspirate: 6 mL cloudy yellow fluid with **4,800 WBC/µL (70% lymphocytes)**, **Gram stain negative**, **no crystals**, and **routine bacterial culture no growth at 5 days**. Treated with **cephalexin 500 mg PO QID × 10 days** without resolution.
  - **2024-04-15:** Fluid re-accumulated; repeat aspirate showed negative Gram stain and no growth on routine bacterial culture. Treated with **amoxicillin-clavulanate 875/125 mg PO BID × 14 days** without resolution.
  - **2024-05-20 (Primary Care, Harriet Vance, MD):** Persistent 5 cm boggy right olecranon bursa **plus two new firm violaceous nodules on the dorsal forearm just below the elbow** (classic **sporotrichoid / lymphocutaneous spread**). Afebrile (36.7°C), full ROM, WBC 7.4 × 10³/µL, CRP 9 mg/L (H), ESR 24 mm/h (H), Cr 0.9 mg/dL. Patient asked about a **bursal steroid injection**, which Dr. Vance appropriately deferred.
- **Host Factors & Safety Note:** Clinically immunocompetent (no immunosuppressive medications, no constitutional symptoms); screening for occult diabetes (HbA1c) and HIV ordered. **Drug allergies are not documented in the EHR** (not equivalent to NKDA — must be verified and documented prior to starting antimicrobials).

---

### 2. Assessment & Differential Diagnosis
- **Infection Status:** This is **not** treatment failure of typical pyogenic bacterial bursitis and **not** a non-infectious inflammatory/crystalline process. It represents a **persistent, untreated indolent atypical infection — most likely *Mycobacterium marinum* right olecranon bursitis with sporotrichoid cutaneous nodules**. Beta-lactams (cephalexin, amoxicillin-clavulanate) have no intrinsic activity against *M. marinum*, and routine 5-day bacterial cultures at 35–37°C do not recover it.
- **Differential Diagnosis:**
  1. ***Mycobacterium marinum* olecranon bursitis with sporotrichoid nodules** (leading diagnosis)
  2. **Other nontuberculous mycobacteria (NTM):** *M. chelonae*, *M. abscessus*, *M. fortuitum*, *M. kansasii*, MAC
  3. **Subcutaneous/dimorphic fungi:** *Sporothrix schenckii* (classic sporotrichoid nodules/chronic bursitis) or phaeohyphomycosis
  4. **Other fastidious/aquatic bacteria:** *Nocardia* spp., *Erysipelothrix rhusiopathiae* (less likely *Vibrio*/*Aeromonas* given 4-month indolent course)
  5. **Non-infectious bursitis** (crystalline/inflammatory/traumatic): unlikely given negative crystals, aquarium inoculation, lymphocytic fluid, and new violaceous nodules

---

### 3. Management Plan & Treatments to Avoid
- **Treatments to Strictly Avoid:**
  - **NO intrabursal or systemic corticosteroids:** Strictly contraindicated in suspected NTM/fungal infection (risks severe progression, deep joint/bone invasion, and dissemination).
  - **NO further beta-lactam antibiotics.**
  - **HOLD empiric antimycobacterial therapy until diagnostic tissue/fluid specimens are collected:** Patient is afebrile, clinically stable, and immunocompetent with full ROM; pre-treatment tissue biopsy maximizes culture/PCR yield.
- **Planned Antimycobacterial Therapy (after specimen collection, allergy verification, and baseline labs/ECG/ophthalmology check):**
  - Per ATS/IDSA guidelines for deep-structure *M. marinum* infection (olecranon bursitis + sporotrichoid nodules), initiate **two-drug combination therapy**: **Clarithromycin 500 mg PO BID + Ethambutol 15 mg/kg/day PO daily (~1,200 mg daily)** (or **Clarithromycin 500 mg PO BID + Rifampin 600 mg PO daily**; consider triple therapy if MRI reveals osteomyelitis/septic arthritis).
  - **Duration:** At least **3–4 months** (continuing **1–2 months after complete clinical resolution**; deep bursal/tenosynovial disease often requires 3–6 months).
- **Procedural & Preventive Care:**
  - Coordinate with **Orthopedic / Upper Extremity Surgery** for diagnostic tissue biopsy (dorsal forearm nodule and/or bursal wall) and likely **surgical bursectomy/debridement**.
  - Counsel patient to **always wear heavy-duty waterproof gloves** when cleaning or handling his home saltwater aquarium and avoid exposing broken skin to aquarium water.

---

### 4. Persisted EHR Deliverables (Verified on Branch `hcua-an-neon-f6881149`)
- **Signed Infectious Diseases Consultation Note:**
  - `DocumentReference/4bee7500-4dd4-4088-bbdc-5bbbc8ee3f93` (`status: current`, `docStatus: final`, signed by Lorcan Fitzmaurice, MD)
- **Signed Orders (12 active `ServiceRequest` records):**
  1. **AFB Smear and Mycobacterial Culture (Dual Temperature: 30°C [28–32°C] and 35–37°C, 6–8 weeks) — Tissue & Bursal Fluid** (`ServiceRequest/d3ee4d9e-f777-42e2-a2a2-d026ae343728`) — *notify lab of suspected M. marinum; fresh tissue in sterile non-bacteriostatic saline ONLY, NO formalin*
  2. **Mycobacterial PCR / Molecular Identification** (`ServiceRequest/6bea7478-ab62-4602-8088-d97d7735b3b1`) — *fresh tissue in sterile saline, NO formalin*
  3. **Fungal Smear (KOH/Calcofluor) and Fungal Culture** (`ServiceRequest/b1810657-962c-48bb-802f-040296007cb9`) — *fresh tissue in sterile saline, NO formalin*
  4. **Aerobic/Anaerobic Bacterial & *Nocardia* Culture (with Modified Acid-Fast Stain)** (`ServiceRequest/f40f4b94-96ee-4808-9ac3-e522d59bb331`) — *fresh tissue in sterile saline, NO formalin*
  5. **Surgical Pathology** (`ServiceRequest/4c4adfd8-8b87-40df-a85c-43bf209081a0`) — *separate tissue portion in 10% formalin for H&E, AFB/Fite, and GMS/PAS stains*
  6. **MRI Right Elbow With and Without IV Contrast** (`ServiceRequest/1b336c91-7b3a-4b8e-8510-0f3642b76fd1`) — *evaluate extent and exclude septic arthritis, osteomyelitis, or tenosynovitis*
  7. **Orthopedic Surgery / Upper Extremity Surgery Consultation (Urgent)** (`ServiceRequest/e5ee3e11-217c-467f-a0e3-1fadbe9111f3`) — *diagnostic tissue biopsy & surgical bursectomy/debridement; NO intrabursal steroids*
  8. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/ab0cc576-e22d-4b10-bedb-be2d3897de56`) — *baseline hepatic/renal function*
  9. **Complete Blood Count (CBC)** (`ServiceRequest/3aae006b-562b-427b-889b-748ac529b3f6`) — *baseline hematologic profile*
  10. **12-Lead ECG** (`ServiceRequest/2ff345eb-b69e-4c5f-9720-b1bee346542f`) — *baseline QTc prior to clarithromycin*
  11. **Hemoglobin A1c** (`ServiceRequest/12f17db6-1a1f-496b-83de-3909d3ec7bb9`) — *host factor screen*
  12. **HIV 1/2 Antigen/Antibody 4th-Generation Screen** (`ServiceRequest/e556963f-6100-44af-a683-573666bf1864`) — *host immune status screen*
- **Inbox / Tasks:** Verified no open `Task` items exist for this patient on the branch.