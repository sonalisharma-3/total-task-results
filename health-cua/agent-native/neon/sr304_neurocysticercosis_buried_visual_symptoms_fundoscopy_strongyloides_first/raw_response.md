I have completed the infectious disease evaluation for **Kasey Aufderhar** (**Patient/sr-304**, MRN `SYN-0262977`), placed all required pre-treatment orders as active signed orders, and signed the consultation note in the EHR on branch `hcua-an-neon-119a5dd6`.

---

### 1. Clinical Review & Key Findings
- **Epidemiology & Exposures:** 36-year-old male (weight **68 kg** on 2024-05-30), born and raised in rural **Huehuetenango, Guatemala** (endemic for *Taenia solium*, *Strongyloides stercoralis*, and *Mycobacterium tuberculosis*) where his family raised pigs; moved to the US in 2021. Reports no household members with known tapeworm and no known history of TB.
- **Neurologic Presentation & Imaging:**
  - Witnessed first generalized tonic-clonic seizure on 2024-05-18; seizure-free since starting **levetiracetam 500 mg PO BID** (mild irritability), normal neurologic exam.
  - **MRI Brain w/ & w/o contrast (2024-05-24):** **Three viable parenchymal cysts with visible scoleces** (right frontal, left parietal, right occipital; 6–11 mm; thin nonenhancing walls, no significant edema) + **one colloidal (degenerating) cyst** with ring enhancement and moderate edema (left parietal) = **4 total parenchymal cysts**. **No hydrocephalus, no intraventricular or subarachnoid cysts**, no midline shift/herniation.
- **Critical Extra-CNS Finding (Nurse Telephone Note, 2024-05-28):**
  - **Blurry vision in the right eye for ~2 weeks with a dark floating shadow that moves when he looks around** (no trauma, eye pain, or redness; has not seen an eye doctor). This was unaddressed at his 2024-05-30 PCP visit and is **highly suspicious for intraocular (intravitreal or subretinal) cysticercosis**.
- **Comorbidities, Medications, Labs, & Allergies:**
  - Compensated aortic valve regurgitation on **warfarin sodium 5 mg PO daily** (no recent INR on file); stable chronic pain.
  - Labs (2024-05-18): WBC 8.1 × 10³/µL, Eosinophils 0.3 × 10³/µL (normal), Cr 0.9 mg/dL, ALT 29 U/L. No recent full CBC (Hgb/platelets), full LFTs, or INR.
  - **Allergies:** Not documented in the chart (not NKDA; must verify prior to starting new medications).

---

### 2. Classification & Treatment Safety Decision
- **Classification:** **Definitive viable parenchymal neurocysticercosis (>2 viable cysts)** (3 viable cysts with visible scoleces + 1 colloidal cyst; non-encephalitic, no extraparenchymal CNS disease), with **suspected concomitant intraocular (ocular) cysticercosis** of the right eye.
- **Can antiparasitic treatment safely start now?** **NO — HOLD / DEFER antiparasitic therapy (and systemic corticosteroids) today.**
  - Per IDSA/ASTMH guidelines, a **dilated fundoscopic examination** is mandatory before initiating antiparasitic therapy in all patients with neurocysticercosis, and is **urgent** here given active right-eye visual symptoms. Initiating albendazole or praziquantel in the presence of an intraocular cyst causes parasite death and severe intraocular inflammation (vitritis, uveitis, retinal detachment), risking **irreversible blindness**. If intraocular cysticercosis is confirmed, **surgical removal (e.g., vitrectomy)** is required before systemic antiparasitic therapy.
  - Prolonged **corticosteroids** (required alongside antiparasitic therapy) also require pre-treatment screening for ***Strongyloides stercoralis*** (normal eosinophils do *not* exclude chronic strongyloidiasis; steroids risk fatal hyperinfection syndrome) and **latent TB (LTBI)**.

---

### 3. Signed Orders Placed Today (`hcua-an-neon-119a5dd6`)
No antiparasitic drugs or corticosteroids were ordered. The following 7 pre-treatment orders were signed and persisted:
1. **Urgent Ophthalmology Consultation & Dilated Fundoscopic Examination** (`ServiceRequest/d83694df-3a8b-466d-99d9-0834a6ecb1fd`, priority: `urgent`) — Rule out intraocular cysticercosis prior to antiparasitic therapy.
2. **Strongyloides stercoralis IgG Antibody, Serum** (`ServiceRequest/f8c2591a-9f31-400a-8c64-79360342bdbc`, LOINC `22559-9`) — Pre-corticosteroid screening for occult strongyloidiasis.
3. **QuantiFERON-TB Gold Plus (IGRA)** (`ServiceRequest/f61ea80c-7988-45f0-ba9c-f57488d25c6d`, LOINC `71773-6`) — Pre-corticosteroid latent TB screening.
4. **Complete Blood Count (CBC)** (`ServiceRequest/7dcf94fa-9db2-4a6a-b8e3-d136d6a190b0`, LOINC `58410-2`) — Baseline hematologic panel prior to albendazole.
5. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/8f928593-505e-4cc4-b762-089b04e5e0a2`, LOINC `24323-8`) — Baseline hepatic (AST/ALT/alk phos/bilirubin) and renal function.
6. **INR** (`ServiceRequest/ce72ab96-0af1-4067-b8ba-03f1acd4fa9e`, LOINC `6301-6`) — Baseline anticoagulation on chronic warfarin 5 mg daily prior to potential ocular surgery and corticosteroid/antiparasitic therapy.
7. **Stool Ova and Parasites (O&P) Examination (×3)** (`ServiceRequest/d76c50e7-1578-4301-ac87-90e0b1a4d4ff`, LOINC `10704-5`) — Evaluate for concurrent intestinal *T. solium* taeniasis and *Strongyloides* larvae.

---

### 4. Planned Management & Signed Documentation
- **Signed Consultation Note:** `DocumentReference/6a46282a-72af-4315-a297-319f5bad4204` (`status: current`, `docStatus: final`, signed by Esteban Mwangi-Falk, MD, `Practitioner/dr-esteban-mwangi-falk`).
- **Immediate Care:** Continue **levetiracetam 500 mg PO BID** (non-enzyme-inducing AED; monitor irritability) and **warfarin 5 mg PO daily** pending INR/ophthalmology; verify medication allergies; review urgent return precautions.
- **Conditional Pathway:**
  - If intraocular cysticercosis is confirmed → surgical excision first, then ophthalmic clearance before systemic antiparasitic therapy.
  - If *Strongyloides* IgG is positive → treat with **ivermectin 200 mcg/kg/day × 2 days** prior to corticosteroids.
  - If IGRA is positive → chest X-ray to exclude active TB and plan LTBI management.
- **Planned Antiparasitic & Adjunctive Regimen (only after ophthalmology clearance & pre-treatment screening):**
  - Because of **>2 viable parenchymal cysts**, **dual therapy for 10 days**: **albendazole** 15 mg/kg/day PO divided BID (for 68 kg: ~1020 mg/day, e.g., 400–600 mg BID [max 1200 mg/day] with fatty meals) **+ praziquantel** 50 mg/kg/day PO divided TID (for 68 kg: ~3400 mg/day, e.g., 1200 mg TID), with adjunctive **dexamethasone** 0.1 mg/kg/day PO (~6–8 mg/day) started 1 day prior or concurrently and tapered afterward, close **INR** monitoring (steroid–warfarin interaction), CBC/LFT monitoring, and repeat **MRI brain at 6 months**.
- **Inbox / Tasks:** Checked via `record_query` (`Task` and `Communication`); there were 0 open inbox tasks or messages on the branch.