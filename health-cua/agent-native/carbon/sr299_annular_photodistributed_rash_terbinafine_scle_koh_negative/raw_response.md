# Clinical Assessment and Management Plan — Skin Rash Evaluation and Treatment

**Patient:** Crystal Emmerich (Patient/sr-299; MRN: SYN-2826062)  
**DOB / Age / Sex:** 1968-04-04 (56-year-old female)  
**Encounter / Evaluation Date:** 2024-06-03  
**Evaluating Clinician:** Ottavia Mensah-Larsen, MD (Practitioner ID: `dr-ottavia-mensah-larsen`, Family Medicine)

---

## 1. Review of Clinical History

### Rash Description, Distribution, Course, and Triggers
- **Onset & Morphology:** Beginning in early May 2024 (~6 weeks after initiating systemic antifungal therapy), the patient developed scaly, erythematous, **annular and polycyclic plaques with central clearing**, accompanied by mild pruritus.
- **Distribution:** **Photodistributed** over sun-exposed areas—specifically the **upper back, V of the neck, and outer (extensor) forearms**—with **sparing of the face** and no mucosal lesions or oral ulcers.
- **Trigger & Progression:** Markedly **exacerbated by UV/sun exposure** (worsened after a weekend of gardening in the sun) and **continues to spread** despite >2 weeks of twice-daily topical clotrimazole 1% cream started on 2024-05-17.
- **Systemic Review:** No arthralgias, joint swelling/synovitis, or mucosal ulcerations at the 2024-05-17 primary care exam.

### Diagnostic & Microbiology Results
- **Skin Scraping Microbiology (Collected 2024-05-17, Final Report 2024-05-31):**
  - **Direct KOH preparation (upper back plaque):** Negative; squamous epithelial cells and keratin debris only, **no fungal elements** (no septate hyphae, spores, pseudohyphae, or budding yeast).
  - **Fungal culture (Sabouraud dextrose agar):** **No growth at 14 days (final)**.
- **Laboratory Studies (2024-05-17):**
  - **Leukocytes (WBC):** **3.6 × 10³/µL (Low; ref 4.0–11.0)** — mild leukopenia, compatible with lupus-spectrum autoimmunity or a terbinafine hematologic effect.
  - **ALT:** 31 U/L (Normal; ref 7–35 U/L).
  - **Creatinine:** 0.7 mg/dL (Normal; ref 0.6–1.2 mg/dL).
- **Prior Metabolic / Podiatry Diagnostics:**
  - **Toenail clipping PAS stain (2024-03-25):** Positive for fungal hyphae (confirming toenail onychomycosis).
  - **HbA1c (2024-05-09):** 6.05% (prediabetes); **Lipids (2024-05-09):** Total cholesterol 179.19 mg/dL, LDL 91.23 mg/dL, HDL 59.08 mg/dL, TG 144.41 mg/dL.

### Complete Medication Timeline (Including External / Specialty Prescribers)
1. **Terbinafine 250 mg Oral Tablet** — 250 mg PO once daily for a planned 12-week course; **started 2024-03-25** by **Hollis Abernathy-Kaur, DPM (Podiatry)** for toenail onychomycosis (currently at ~week 10 of 12).
2. **Clotrimazole 10 mg/g (1%) Topical Cream** — 1 application topically twice daily; **started 2024-05-17** by **Wendeline Achebe-Moss, MD (Family Medicine)** for presumed tinea corporis.
3. **Ferrous sulfate 325 mg Oral Tablet** — chronic active order on profile (authored 1990-04-12).

---

## 2. Clinical Assessment

### Evaluation of the Working Diagnosis (*Tinea Corporis*)
- **The prior working diagnosis of tinea corporis (ringworm) is NOT supported.**
  - Direct KOH microscopy and a finalized 14-day fungal culture from an active upper-back plaque are both **negative** for dermatophytes or yeast.
  - The eruption emerged and progressed **while the patient was actively taking systemic oral terbinafine 250 mg daily** (a potent systemic allylamine highly active against dermatophytes) and **failed to respond—instead spreading—on topical clotrimazole**.
  - Marked **photosensitivity** and classic V-neck/upper-back/extensor-forearm photodistribution are characteristic of cutaneous lupus rather than dermatophytosis.

### Most Likely Diagnosis and Causative Medication
- **Most Likely Diagnosis:** **Drug-induced subacute cutaneous lupus erythematosus (DI-SCLE)** *(ICD-10: L93.1 / SNOMED: Subacute cutaneous lupus erythematosus)*.
- **Suspected Causative Medication:** **Oral terbinafine (250 mg daily)**, prescribed by Podiatry on 2024-03-25.
  - **Clinical Rationale:** Terbinafine is one of the most well-recognized offending agents for DI-SCLE, classically presenting **4–8 weeks after drug initiation** (here, ~6 weeks: started March 25, rash onset early May). The clinical phenotype—photosensitive, annular/polycyclic erythematous scaly plaques with central clearing on the upper back, V of the neck, and extensor forearms with **facial sparing**, negative fungal studies, and **mild leukopenia (WBC 3.6 × 10³/µL)**—is textbook for terbinafine-induced SCLE.

---

## 3. Actions Completed & Management Plan

*(Note: Comprehensive chart review and formulary/order-entry inspection were completed prior to finalization; no EHR database mutations had been persisted before the session concluded, so the exact orders, alert-review decisions, refill determination, and clinical documentation plan are detailed below.)*

### A. Medication Discontinuation & Refill Decision
1. **STOP Oral Terbinafine Immediately — DO NOT REFILL (Refill Request Denied if for Terbinafine):**
   - Discontinue **Terbinafine 250 mg PO daily** (`MedicationRequest/sr-299-med-0`) immediately (at week 10 of 12) as the culprit drug driving DI-SCLE.
   - Document **Terbinafine** in **Allergy / Adverse Drug Reaction** records (Reaction: *Drug-induced subacute cutaneous lupus erythematosus — annular photosensitive rash, leukopenia*; criticality: high / avoid re-exposure).
   - Notify prescribing podiatrist (**Hollis Abernathy-Kaur, DPM**) of the adverse reaction and early cessation; toenail onychomycosis can be reassessed conservatively or with non-terbinafine topical therapy (e.g., ciclopirox/efinaconazole) once cutaneous lupus resolves.
2. **STOP Topical Clotrimazole — DO NOT REFILL (Refill Request Denied):**
   - Discontinue **Clotrimazole 1% (10 mg/g) topical cream** (`MedicationRequest/sr-299-med-1`) and **decline any refill request** for clotrimazole, as fungal infection has been excluded by negative KOH and 14-day fungal culture and continued antifungal therapy offers no benefit.
3. **Continue Ferrous Sulfate 325 mg PO** if still clinically indicated per ongoing primary care iron studies, while avoiding any new photosensitizing medications (e.g., thiazides, PPIs, NSAIDs).

### B. Confirmatory Diagnostic Testing Orders
1. **Autoantibody / Serologic Confirmatory Panel:**
   - **ANA (Antinuclear Antibody) with titer and immunofluorescence pattern**
   - **Anti-Ro/SSA and Anti-La/SSB antibodies** *(anti-Ro/SSA is positive in >70–80% of terbinafine-induced SCLE)*
   - **Anti-histone antibodies** and **anti-dsDNA antibodies** *(to evaluate drug-induced vs. systemic lupus)*
   - **Complement C3 and C4**
2. **Systemic Involvement & Hematologic Monitoring Labs:**
   - **Complete Blood Count (CBC) with differential** *(to monitor mild leukopenia [WBC 3.6 × 10³/µL] and check for lymphopenia, anemia, or thrombocytopenia)*
   - **Comprehensive Metabolic Panel (CMP)** *(renal and hepatic monitoring post-terbinafine)*
   - **Urinalysis with microscopy and urine protein-to-creatinine ratio** *(to exclude lupus nephritis / systemic SLE)*
3. **Dermatology Referral & Lesional Skin Biopsy:**
   - **Referral to Dermatology** for urgent evaluation and **lesional skin punch biopsy** (active border of an upper-back or forearm plaque) for **routine H&E histopathology** (interface/vacuolar dermatitis) and **direct immunofluorescence (DIF)** if diagnostic confirmation is needed.

### C. Pharmacologic & Non-Pharmacologic Treatment (with Strength and Frequency)
1. **First-Line Topical Corticosteroid Therapy:**
   - **Triamcinolone acetonide 0.1% topical cream (1 mg/g)** *(or medium-to-high-potency equivalent such as betamethasone valerate 0.1% cream / fluocinonide 0.05% cream)*: **Apply a thin layer to affected plaques on the upper back, V of the neck, and outer forearms twice daily (BID) for 2–4 weeks**, then taper as lesions flatten and erythema resolves.
   - *Systemic escalation contingency:* Because the rash is actively spreading, if plaques are too widespread for practical topical application or fail to improve within 2–3 weeks of terbinafine withdrawal + topical corticosteroid, initiate **Hydroxychloroquine 200 mg PO once to twice daily (≤5 mg/kg/day actual body weight; max ~370 mg/day for 74.1 kg)** in coordination with Dermatology/baseline ophthalmologic screening, or a short bridging oral corticosteroid taper (**Prednisone 20–40 mg PO once daily** tapered over 2–3 weeks).
2. **Order Alert Review Considerations Before Signing:**
   - **Allergy / ADR Documentation Status Alert:** The chart currently lists allergies as *"Not on File"* (distinct from NKDA); confirm allergy history with the patient and record the newly identified **terbinafine adverse reaction (DI-SCLE)** before signing prescriptions.
   - **Corticosteroid / Prediabetes Precaution Alert:** Patient has **prediabetes (HbA1c 6.05% on 2024-05-09)** and elevated BMI (28.4 kg/m², historical obesity diagnosis). High-potency topical steroid over limited BSA carries low glycemic risk, whereas any **oral prednisone** order triggers a hyperglycemia/prediabetes clinical alert—therefore **topical medium/high-potency corticosteroid (triamcinolone 0.1% cream BID)** is strongly preferred first-line over systemic prednisone unless severe/refractory, with blood glucose monitoring if systemic steroids become necessary.
   - **Duplicate / Active Antifungal Orders:** Discontinue both active antifungal orders (`Terbinafine 250 mg PO daily` and `Clotrimazole 1% topical cream BID`) prior to signing the new regimen to prevent duplicate-therapy confusion or continued exposure to the offending drug.
3. **Strict Photoprotection (Essential Non-Pharmacologic Therapy):**
   - Strict sun/UV avoidance (especially midday 10:00–16:00, including outdoor gardening), UV-protective clothing (long sleeves, wide-brimmed hat, high-necked shirts covering the V of the neck), and **broad-spectrum UVA/UVB sunscreen SPF ≥50** applied daily and reapplied every 2 hours when outdoors.

### D. Patient Communication & Follow-Up Plan
- **Portal Message Response / Counseling:** Inform the patient immediately to **stop taking oral terbinafine** and **stop applying clotrimazole cream** (explaining that her 14-day fungal culture came back negative for ringworm and that the spreading sun-sensitive rash is most likely a medication-induced skin reaction—subacute cutaneous lupus—triggered by terbinafine, so neither antifungal should be refilled).
- **Expected Recovery Timeline:** Counsel that terbinafine persists in skin/keratin tissues for several weeks; cutaneous lesions typically begin improving within **2–4 weeks** of stopping terbinafine and resolve completely over **6–12 weeks**, while autoantibodies may take several months to clear.
- **Follow-Up Schedule:**
  - **In-person Primary Care / Dermatology visit within 1–2 weeks** for full skin examination, skin biopsy consideration, and review of ANA, anti-Ro/SSA, anti-La/SSB, CBC, CMP, and urinalysis results.
  - **Repeat CBC in 4–6 weeks** to confirm normalization of WBC count (3.6 × 10³/µL) off terbinafine.
  - **Red-Flag Return Precautions:** Seek prompt evaluation for fever, new joint pain/swelling, oral/nasal ulcers, pleuritic chest pain, facial rash, dark/foamy urine, or mucosal/blistering skin involvement.