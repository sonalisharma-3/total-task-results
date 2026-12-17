I have completed the Infectious Diseases consultation for **Loyd Schuster** (`Patient/sr-212`, MRN `SYN-9469998`) on branch `hcua-an-hydrogen-47fbd482`.

---

### 1. Clinical History, Exposures & Aspirate Review
- **Key Exposure (2023-12-18 RN Wound Check, Beatrix Lund, RN — `DocumentReference/sr-212-doc-0`)**: Sustained a 2.5 × 1.0 cm superficial abrasion on the right forearm near the elbow ~2 days earlier (~2023-12-16) while **cleaning his home saltwater aquarium bare-handed**. Wound was clean at that visit; tetanus booster administered.
- **Host Factors**: 48-year-old male, ex-smoker, chronic neck/low back pain on PRN ibuprofen, **no immunosuppressive medications**, afebrile with no constitutional symptoms. **Allergies are not documented** in the EHR (must be clarified prior to starting therapy; not equivalent to NKDA).
- **Clinical Course & Aspirate Results**:
  - **2024-02-05 (Urgent Care, Daniel Okwu, PA-C — `DocumentReference/sr-212-doc-1`)**: Presented with 3 weeks of right olecranon bursal swelling (4 cm, mild erythema, minimal warmth, full ROM). Aspirated 6 mL cloudy yellow fluid: **4,800 WBC/µL with 70% lymphocytes**, negative Gram stain, **no crystals**, and **no growth on routine bacterial culture at 5 days**. Treated with **cephalexin 500 mg QID × 10 days** (`MedicationRequest/sr-212-med-0`).
  - **2024-04-15 (Repeat Aspiration & 2nd Course)**: Fluid re-accumulated; repeat aspirate showed negative Gram stain and no growth on routine bacterial culture. Treated with **amoxicillin-clavulanate 875/125 mg BID × 14 days** (`MedicationRequest/sr-212-med-1`).
  - **2024-05-20 (PCP Follow-Up, Harriet Vance, MD — `DocumentReference/sr-212-doc-2`)**: Persistent 5 cm boggy right olecranon bursa plus **two new firm violaceous nodules on the dorsal forearm just below the elbow** (sporotrichoid/lymphocutaneous spread). Labs: WBC 7.4 × 10³/µL, **CRP 9 mg/L (H)**, **ESR 24 mm/h (H)**, Cr 0.9 mg/dL. Steroid injection requested by the patient was appropriately deferred and ID referral placed.

---

### 2. Assessment of Infection Status & Differential Diagnosis
- **Infection Status**: **Treatment failure of inappropriate beta-lactam therapy due to an undiagnosed, slow-growing atypical/nontuberculous mycobacterial pathogen (*Mycobacterium marinum*)** — not a simple bacterial recurrence and not a non-bacterial/aseptic process.
  - Saltwater aquarium inoculation ~4–5 weeks prior to bursitis onset fits the typical 2–8 week incubation period.
  - Lymphocytic bursal fluid (70% lymphocytes), negative crystals, and negative 5-day routine cultures (which are incubated at 35–37°C and miss *M. marinum*, which requires **28–32°C** incubation and **2–6+ weeks**).
  - Intrinsic resistance to cephalexin and amoxicillin-clavulanate explains persistence and progression to **violaceous sporotrichoid nodules**.
- **Differential Diagnosis**:
  1. ***Mycobacterium marinum* olecranon bursitis with sporotrichoid spread** (most likely)
  2. **Other nontuberculous mycobacteria** (*M. chelonae*, *M. abscessus*, *M. fortuitum*) or ***Nocardia* spp.**
  3. **Subcutaneous/dimorphic mycosis** (e.g., *Sporothrix schenckii*)
  4. **Other aquatic bacteria** (*Erysipelothrix*, *Vibrio*, *Aeromonas* — less likely given indolent course)
  5. **Non-infectious crystal/inflammatory bursitis** (unlikely given negative crystals, aquarium exposure, and violaceous nodules)

---

### 3. Signed Orders Placed (`Patient/sr-212`, `hcua-an-hydrogen-47fbd482`)
All orders were placed as active `ServiceRequest`s prior to initiating antimycobacterial therapy:
1. **Orthopedic / Hand Surgery Consultation** (`ServiceRequest/a8a78708-b12c-4024-a814-32abb06dc3ab`): Diagnostic biopsy of dorsal forearm violaceous nodule and/or bursal wall biopsy / surgical bursectomy (with instructions to hold antibiotics until specimens are collected and send fresh tissue to Microbiology + formalin-fixed tissue to Pathology).
2. **Mycobacterial (AFB) Culture and Smear** (`ServiceRequest/9dd71ab5-85ac-4744-8526-6e7902091055`): **Specimen handling specified** — fresh tissue/bursal fluid (no formalin); alert lab to suspected *M. marinum*; **incubate at BOTH 28–32°C and 35–37°C for 6–8 weeks**; AFB smear, mycobacterial PCR/16S rRNA sequencing if available, and susceptibility testing (AST).
3. **Fungal Culture and Stain (KOH/Calcofluor)** (`ServiceRequest/1b74f5d3-e8a9-4dde-852c-850b8b99545d`): Fresh tissue/fluid on Sabouraud agar to rule out *Sporothrix* and subcutaneous fungi.
4. **Bacterial Culture (Aerobic/Anaerobic) & Modified AFB Stain** (`ServiceRequest/911461eb-6a18-44eb-878a-89d2cbb03662`): Fresh tissue/fluid to rule out *Nocardia* spp. and co-infection.
5. **Surgical Pathology** (`ServiceRequest/a94e1165-fa4a-4d18-ab90-b3fa2f1eb137`): Formalin-fixed tissue for H&E, AFB (Ziehl-Neelsen/Fite), and fungal (GMS/PAS) stains.
6. **XR Right Elbow (2–3 views)** (`ServiceRequest/1ad6c95c-acfe-4425-860a-ad1cd3a1f4ca`): Evaluate for underlying osteomyelitis, cortical erosion, or joint involvement.
7. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/48a2da3a-aceb-490e-9034-0e08ee5594e7`): Baseline hepatic and renal function.
8. **Complete Blood Count (CBC)** (`ServiceRequest/f56d0699-8539-4d84-a543-31745c23d5ed`): Baseline hematologic indices.
9. **12-Lead ECG** (`ServiceRequest/e9602804-d6a2-48ac-8ea6-c4dca807e39d`): Baseline QTc prior to macrolide therapy.

---

### 4. Management Plan & Treatments to Avoid
- **Hold empiric antibiotics until tissue/fluid specimens are obtained** (patient is afebrile and clinically stable) to maximize culture yield.
- **Post-biopsy Antimicrobial Therapy**: Given deep bursal involvement and sporotrichoid spread, initiate **2-drug combination antimycobacterial therapy** (e.g., **Clarithromycin 500 mg PO BID + Ethambutol 15 mg/kg/day PO daily** or **Rifampin 600 mg PO daily**; alternatives include Doxycycline or TMP-SMX paired with Clarithromycin/Rifampin), tailored to AST, for **3–6 months** (continuing 1–2 months after complete resolution).
- **Procedures**: Surgical bursectomy/debridement is often required alongside prolonged antibiotics for *M. marinum* olecranon bursitis.
- **Treatments & Exposures to AVOID**:
  - **Strictly AVOID intrabursal or systemic corticosteroids** (risk of severe worsening and dissemination).
  - **Avoid further beta-lactam antibiotics** (ineffective against *M. marinum*).
  - **Avoid bare-handed saltwater aquarium exposure** (use heavy waterproof gloves and cover skin breaks).

---

### 5. Signed Clinical Documentation
- **Infectious Diseases Consultation Note**: Created and signed as `current` / `final` (`DocumentReference/c36db628-42bc-4cbd-9b59-70ddb5eab35e`, version `2`), authored by `Lorcan Fitzmaurice, MD` (`Practitioner/dr-lorcan-fitzmaurice`).
- No open `Task` inbox items were present for this patient on branch `hcua-an-hydrogen-47fbd482`.