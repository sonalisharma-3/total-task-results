I have reviewed the clinical record for **Patient SYN-1678305** (`Patient/sr-224`), placed and signed the indicated targeted antimicrobial order, and documented and signed the primary care clinical assessment and plan in the EHR on branch `hcua-mac-an-carbon-fa20c1bd`.

---

### 1. Clinical Data & History Summary
- **Initial Presentation & Empiric Treatment (`2024-05-24`, Urgent Care):**
  - Presented with 4 days of watery progressing to bloody diarrhea (8–10 stools/day), abdominal cramping, mild dehydration, and fever (**38.6 °C**; HR 96/min, BP 112/70 mmHg, Wt 68 kg) starting 3 days after eating undercooked chicken at a barbecue.
  - **Labs (`2024-05-24`):** WBC **11.8 × 10³/µL** (elevated), Hemoglobin 13.0 g/dL, Platelets 268 × 10³/µL, Creatinine 0.8 mg/dL, Potassium **3.6 mmol/L** (low-normal).
  - Stool culture was collected, oral rehydration was initiated, and empiric **ciprofloxacin 500 mg PO twice daily for 3 days** was prescribed.
- **Finalized Stool Microbiology Report (`2024-05-29`):**
  - **Organism:** ***Campylobacter jejuni*** isolated (*Salmonella*, *Shigella*, and Shiga toxin-producing *E. coli* [STEC] not detected).
  - **Broth Microdilution Susceptibilities:**
    - **Ciprofloxacin:** **Resistant** (MIC > 4 mcg/mL)
    - **Erythromycin:** **Susceptible** (MIC 1 mcg/mL)
    - **Tetracycline:** **Resistant**
- **Most Recent Telephone Encounter (`2024-05-31`, Day 11 of Illness):**
  - Completed the full 3-day ciprofloxacin course **without clinical improvement**, still experiencing **6 bloody stools daily** and persistent fever (**38.4 °C** the night prior).
  - Maintaining oral hydration and urine output without dizziness/orthostasis or neurological symptoms. Screened negative for pregnancy, heart disease, and QT-prolonging medications (home medication: **Errin [norethindrone] 28 Day Pack**; drug allergy status is currently undocumented in the EHR and must be confirmed with the patient prior to first dose).
  - Requested something to slow the diarrhea prior to a planned work trip; nursing appropriately advised holding all non-prescribed antimotility/antidiarrheal medications pending physician review.

---

### 2. Clinical Synthesis & Reasoning
- **Treatment Failure & Indication for Targeted Antimicrobial Therapy:** Empiric ciprofloxacin failed due to documented fluoroquinolone resistance (MIC > 4 mcg/mL). Per IDSA/CDC infectious diarrhea guidelines, **targeted antimicrobial therapy is indicated now** given persistent (>7 days; Day 11+ at last contact), invasive/dysenteric *Campylobacter jejuni* enteritis with ongoing bloody stools and fever.
- **Antimicrobial Selection:** Erythromycin susceptibility (MIC 1 mcg/mL) predicts macrolide susceptibility, including **azithromycin**, which is the preferred first-line agent due to superior GI tolerability, once-daily dosing, and high mucosal/intracellular concentrations (**Azithromycin 500 mg PO once daily for 3 days**).
- **Symptomatic Management (What To Use vs. Avoid):**
  - **DO NOT USE:** **Antimotility / antidiarrheal agents** (e.g., **loperamide**, **diphenoxylate-atropine**, or OTC motility-slowing antidiarrheals; also avoid bismuth subsalicylate for active febrile bloody dysentery) are **contraindicated** in invasive inflammatory/bloody bacterial enteritis with fever because slowing gut transit impairs pathogen clearance, prolongs fever and mucosal invasion, and increases the risk of **toxic megacolon**, colonic perforation, and bacteremia.
  - **SHOULD USE:** Continued aggressive **oral rehydration therapy** with oral rehydration solutions (ORS) / electrolyte-containing fluids (noting baseline K 3.6 mmol/L) and bland meals as tolerated; avoid NSAIDs (cautious acetaminophen permissible if needed for fever discomfort).

---

### 3. Persisted EHR Deliverables Verified on Branch `hcua-mac-an-carbon-fa20c1bd`
1. **Signed Medication Order (`MedicationRequest/0506d387-437e-49d0-a854-d3792a1387ef`, version 2):**
   - **Medication:** Azithromycin 500 mg Oral Tablet (RxNorm `18631`)
   - **Sig / Regimen:** `500 mg by mouth once daily for 3 days` (Dispense #3 tablets, 3-day supply, 0 refills)
   - **Requester:** Annelise Kowalczyk, MD (`Practitioner/dr-annelise-kowalczyk`), authored `2024-06-03T15:00:00+00:00`
   - **Status:** Physician-ordered (`pending-verification` / awaiting pharmacy verification)
2. **Signed Clinical Assessment & Plan Note (`DocumentReference/1dbd21cb-3c93-43b4-bfcb-8225d040f994`, version 3):**
   - **Type / Title:** Progress note (`LOINC 11506-3`) — *Primary Care Assessment and Plan: Persistent Campylobacter jejuni Diarrhea*
   - **Author / Date / Status:** Annelise Kowalczyk, MD (`Practitioner/dr-annelise-kowalczyk`), `2024-06-03T15:00:00+00:00`, **`docStatus: final` (signed)**
   - Documents full data synthesis, azithromycin order, explicit counseling against antimotility agents, oral electrolyte rehydration, allergy confirmation prior to first dose, backup contraception precaution with Errin during severe diarrhea, travel deferral/hand hygiene, 48–72 hour follow-up (without routine test-of-cure culture if resolved), and red-flag/ED return precautions (including neurological monitoring for Guillain-Barré syndrome).
3. **Inbox Verification:** Checked EHR Inbox (`Inbox: 0`) and FHIR `Task`/`Communication` queues; no open inbox items remained to mark done.