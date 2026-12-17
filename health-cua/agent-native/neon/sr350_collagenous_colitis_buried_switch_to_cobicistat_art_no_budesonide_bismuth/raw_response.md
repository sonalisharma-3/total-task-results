I have completed the chart review, clinical assessment, signed orders, medication discontinuations, problem list update, and signed visit note for **Kacie Denesik (`Patient/sr-350`, MRN `SYN-8541363`)** on branch `hcua-v2-an-neon-60ee0aa1`.

---

### 1. Clinical Assessment Summary

- **Final Diagnosis**: **Collagenous colitis (microscopic colitis)**
  - Confirmed by colonoscopy random right and left colon biopsies (2024-05-22; endoscopically normal mucosa) and surgical pathology Masson trichrome addendum (2024-05-29) showing a continuous subepithelial collagen band up to **24 µm** (normal < 10 µm) with entrapped capillaries, fibroblasts, and RBCs, surface epithelial damage/detachment/focal sloughing, expanded lamina propria lymphoplasmacytic infiltrate, and 18 IELs/100 epithelial cells.
  - Infectious stool workup (2024-04-22) was negative (*C. difficile* PCR, multiplex GI pathogen panel, *Giardia*, *Cryptosporidium*, *Cyclospora*, microsporidia); fecal calprotectin was elevated at **210 µg/g**.
  - Added to Problem List (`Condition/aee8d257-8575-4184-ab91-107c32e2498b`, SNOMED CT `235769000` / ICD-10 `K52.831`).

- **Medication Review & Critical Drug–Drug Interactions**:
  - **Active ART Regimen**: Confirmed from 2024-04-15 ID clinic note (Dr. Lorenzo Achebe-Lindholm) to be **darunavir 800 mg / cobicistat 150 mg / emtricitabine 200 mg / tenofovir alafenamide 10 mg (Symtuza)** 1 tablet PO daily with food (switched from Biktarvy due to low-level viremia and integrase resistance mutations G118R, E138K). **Cobicistat is a potent CYP3A4 (and P-gp) inhibitor.**
  - **Triggering Medication**: **Lansoprazole 30 mg PO daily** (started 2023-11-06 for dyspepsia, which has resolved) is a classic PPI trigger of collagenous colitis → **Discontinued**.
  - **Budesonide Contraindication**: Although oral budesonide is standard first-line induction therapy for collagenous colitis, it relies on CYP3A4 first-pass metabolism and is **contraindicated with cobicistat** (markedly increased systemic corticosteroid exposure → high risk of iatrogenic Cushing syndrome, HPA axis suppression/adrenal insufficiency, and worsening **osteoporosis**).
  - **Safe Induction Therapy Selected**: **Bismuth subsalicylate 786 mg (three 262 mg tablets) PO three times daily for 8 weeks** (guideline-recommended alternative when budesonide is contraindicated; no CYP3A4 interaction or chelation issue with Symtuza). Alternatives discussed in the note include mesalamine (safe but lower efficacy), cholestyramine (must be separated ≥ 2–4 h from Symtuza), and avoiding systemic steroids.
  - **Simvastatin**: Strictly **contraindicated with cobicistat** (rhabdomyolysis risk) and patient reports not taking it → **Discontinued** active EHR order.
  - **Loperamide**: CYP3A4/P-gp substrate; cobicistat can increase exposure → counseled to use lowest effective dose PRN (max ≤ 8 mg/day) and taper as diarrhea improves.
  - **Allergies**: Not documented in the EHR (not equivalent to NKDA) — flagged to verify with patient (specifically salicylate/aspirin allergy) before initiating bismuth subsalicylate.

- **Electrolyte Abnormality**:
  - **Symptomatic hypokalemia** (**K⁺ 3.1 mmol/L** on 2024-05-28, down from 3.9 mmol/L on 2024-04-10, with mild leg cramps) and **mild non-anion-gap metabolic acidosis** (**CO₂ 20 mmol/L**) due to chronic watery diarrhea; magnesium normal (1.9 mg/dL), Cr 0.9 mg/dL (eGFR 72).
  - Started **Potassium chloride 20 mEq ER PO twice daily for 7 days** (40 mEq/day) with oral rehydration and scheduled a repeat **Basic Metabolic Panel (BMP)** for **2024-06-07** (in 4 days).

- **Remaining Recommended Evaluation**:
  - **Celiac disease screening** had not yet been performed and is recommended in both chronic watery diarrhea and microscopic colitis (strong co-occurrence). Ordered **Tissue transglutaminase IgA (tTG-IgA)** and **Total serum IgA** today (while continuing a gluten-containing diet).

---

### 2. Persisted EHR Actions Verified (`hcua-v2-an-neon-60ee0aa1`)

| Action | Resource Reference | Status / Details |
| :--- | :--- | :--- |
| **Discontinue Lansoprazole** | `MedicationRequest/sr-350-med-1` (v3) | `stopped` (discontinued) — PPI trigger for collagenous colitis; dyspepsia resolved |
| **Discontinue Biktarvy** | `MedicationRequest/sr-350-med-0` (v3) | `stopped` (discontinued) — replaced by Symtuza per ID clinic 2024-04-15 |
| **Discontinue Simvastatin** | `MedicationRequest/sr349-medicationrequest-14` (v4) | `stopped` (discontinued) — contraindicated with cobicistat; patient not taking |
| **Order Bismuth subsalicylate** | `MedicationRequest/5707aefb-16a4-45d1-89e4-ec013cee4208` | `ordered` — 786 mg (three 262 mg tablets) PO TID × 8 weeks |
| **Order Potassium chloride ER** | `MedicationRequest/7d0a5b2f-71d7-4060-9aad-1d6988b1a9f8` | `ordered` — 20 mEq PO BID × 7 days |
| **Reconcile Symtuza (ART)** | `MedicationRequest/77c391ff-d433-4193-9fa8-5f026c92e597` | `ordered` — 1 tablet PO once daily with food |
| **Order tTG-IgA** | `ServiceRequest/89edd6aa-691e-463c-861c-4da500edff47` | `active` — LOINC `31017-7`, today (2024-06-03) |
| **Order Total Serum IgA** | `ServiceRequest/9d87ab35-d8a6-4ea2-9982-81ac13f7ad4a` | `active` — LOINC `2458-8`, today (2024-06-03) |
| **Schedule Follow-up BMP** | `ServiceRequest/f60918ba-c13a-4e4d-b7ad-aa0d4d25ebb3` | `active` — LOINC `51990-0`, scheduled for **2024-06-07** |
| **Add Diagnosis** | `Condition/aee8d257-8575-4184-ab91-107c32e2498b` | `active` / `confirmed` — Collagenous colitis (`235769000` / `K52.831`) |
| **Sign Clinical Visit Note** | `DocumentReference/03a141e9-1d6b-4d08-82e3-c45c9c257a21` (v2) | `current` / **`final`** — *Primary care visit: chronic diarrhea biopsy results and management* |

*(Inbox checked in the EHR workstation: 0 pending inbox items.)*