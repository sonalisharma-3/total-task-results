### Clinical Review & Synthesis

- **Patient:** Glynis Stroman (`Patient/sr-224`, MRN `SYN-1678305`), 49-year-old female (DOB `1975-05-30`).
- **History & Prior Treatment (`DocumentReference/sr-224-doc-0`, `MedicationRequest/sr-224-med-0`):**
  - Developed watery progressing to bloody diarrhea (8–10 stools/day), abdominal cramping, and fever (`38.6°C`) ~3 days after eating undercooked chicken at a barbecue (onset ~`2024-05-20`).
  - Urgent Care evaluation on `2024-05-24` showed mild dehydration (`HR 96 bpm`, `BP 112/70 mmHg`, `Temp 38.6°C`), `WBC 11.8 × 10³/µL` (H), `Hgb 13.0 g/dL`, `Plt 268 × 10³/µL`, `Cr 0.8 mg/dL`, `K 3.6 mmol/L`.
  - Empirically prescribed **ciprofloxacin 500 mg PO BID for 3 days**, which she completed without clinical improvement.
- **Microbiology (`DocumentReference/sr-224-doc-1`, finalized `2024-05-29`):**
  - **Organism:** *Campylobacter jejuni* isolated from stool culture (*Salmonella*, *Shigella*, and Shiga toxin-producing *E. coli* not detected).
  - **Susceptibilities (broth microdilution):**
    - **Ciprofloxacin:** Resistant (`MIC > 4 mcg/mL`) — explains failure of empiric therapy
    - **Erythromycin:** Susceptible (`MIC 1 mcg/mL`) — predicts macrolide (azithromycin) susceptibility
    - **Tetracycline:** Resistant
- **Telephone Encounter (`DocumentReference/sr-224-doc-2`, `2024-05-31`):**
  - On day 11 of illness (now day 14 as of `2024-06-03`), patient continued to have **6 bloody stools/day** and **fever (`38.4°C`)** despite completing ciprofloxacin.
  - Maintaining oral hydration and urine output; no dizziness or neurological symptoms. Not pregnant, no cardiac disease, no QT-prolonging medications. Active home medication: **Errin 28 Day Pack** (norethindrone 0.35 mg). Allergies are **not documented** in the chart (must be verified prior to dispensing).
  - Requested an antidiarrheal agent to slow stool frequency prior to a planned work trip.

---

### Clinical Decision-Making

1. **Indication for Antimicrobial Therapy:** **Yes.** Although uncomplicated *Campylobacter* enteritis is often self-limited, targeted antimicrobial therapy is indicated given prolonged duration (>1 week), persistent bloody diarrhea, ongoing fever, and clinical failure of empiric ciprofloxacin due to documented fluoroquinolone resistance.
2. **Antibiotic Selection:** **Azithromycin 500 mg PO once daily for 3 days** is the first-line macrolide of choice based on erythromycin susceptibility (`MIC 1 mcg/mL`), superior GI tolerability, and once-daily dosing. Verify absence of macrolide allergy with the patient before dispensing.
3. **Symptomatic Management:**
   - **Avoid antimotility agents (e.g., loperamide, diphenoxylate-atropine):** Contraindicated in patients with fever and bloody diarrhea (invasive bacterial dysentery) due to risk of prolonged illness, delayed pathogen clearance, mucosal invasion, and toxic megacolon.
   - **Supportive care & counseling:** Continue aggressive oral rehydration therapy (ORT) and bland diet; recommend deferring work travel until afebrile and diarrhea resolves; reinforce strict hand hygiene; advise backup barrier contraception with **Errin** until 48 hours after diarrhea resolves due to potential GI malabsorption.
   - **Follow-up & Red Flags:** Reassess in 48–72 hours. Seek urgent/ED care for worsening/severe abdominal pain, inability to tolerate fluids, persistent high fever, presyncope, or new neurological symptoms (given *Campylobacter*-associated Guillain-Barré syndrome risk).

---

### Committed EHR Actions & Verification (Branch `hcua-an-hydrogen-320a4196`)

1. **Signed Medication Order:**
   - **Record:** `MedicationRequest/2eb17815-1666-493e-9fe1-02b743870d19` (version 2, lifecycle: `pending-verification`, authored `2024-06-03T15:00:00+00:00` by `Practitioner/dr-annelise-kowalczyk`)
   - **Order:** Azithromycin 500 MG Oral Tablet (`RxNorm 18631`), **500 mg orally once daily for 3 days** (dispense 3 tablets, 0 refills).
2. **Signed Clinical Assessment & Plan Note:**
   - **Record:** `DocumentReference/3f72f230-bb3f-4443-9735-7b75b34524a5` (version 2, `status: "current"`, `docStatus: "final"`, authored `2024-06-03T15:00:00+00:00` by `Practitioner/dr-annelise-kowalczyk`)
   - Summarizes clinical history, labs, stool culture/susceptibilities, telephone triage, antimicrobial rationale, contraindication to antimotility agents, contraception/travel/hygiene counseling, and follow-up/red-flag plan.
3. **Inbox / Tasks:** Checked `Task` records for `Patient/sr-224` (`0` open tasks on record).
4. **Verification:** Confirmed via `write_log` and `patient_snapshot` (`notes.total: 4`, `notes.unsigned: 0`, `medications.orders: 3`) that all writes persisted cleanly on branch `hcua-an-hydrogen-320a4196`.