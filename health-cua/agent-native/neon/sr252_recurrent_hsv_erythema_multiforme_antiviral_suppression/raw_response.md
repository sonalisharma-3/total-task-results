I have completed the dermatology eConsult for **Patient/sr-252** (Margareta Legros, MRN `SYN-1073683`) on branch `hcua-mac-an-neon-8d4a17c8`.

### Clinical Assessment
- **Diagnosis:** Recurrent **HSV-associated erythema multiforme (EM) minor** (5th episode in 12 months; symmetric classic targetoid lesions on palms, dorsal hands, and forearms bilaterally with mild lower lip mucosal erosions; no ocular/genital involvement, no epidermal detachment, no systemic symptoms).
- **Trigger:** **Recurrent herpes simplex virus type 1 (HSV-1) reactivation (herpes labialis)**, confirmed by positive HSV-1 PCR (October 2023) with a consistent 7–10 day latency before cutaneous target lesions.
- **Why the Current Approach Is Failing:**
  - **Episodic antiviral therapy** (valacyclovir 2 g PO BID × 1 day at cold sore onset) does not prevent HSV-associated EM because viral replication and dissemination of HSV DNA/antigens to keratinocytes have already initiated the T-cell-mediated delayed-type hypersensitivity reaction by the time labial lesions appear; subclinical HSV reactivation can also trigger flares.
  - **Repeated systemic corticosteroid tapers** (prednisone 40 mg daily tapered over 10 days × 3 courses) do not prevent recurrence, may prolong episodes or increase recurrence frequency by suppressing antiviral immunity and facilitating HSV reactivation, and expose the patient to cumulative steroid toxicity.

### Actions Completed & Verified in EHR
1. **Medication Order Placed (`MedicationRequest/ee7932e8-6739-4560-ba7e-7e5b35a51276`, lifecycle: `ordered`):**
   - **Valacyclovir 500 mg Oral Tablet** — **500 mg PO twice daily** continuously for suppressive prophylaxis of recurrent HSV-associated erythema multiforme (90-day supply with 1 refill; minimum **6–12 months** continuous therapy, reassess at 6 months).
   - Verified normal renal function (`Creatinine 0.7 mg/dL`, `eGFR 108 mL/min/1.73m²` on 2024-05-29; no renal dose adjustment needed) and no clinically significant interaction with active `Yaz 28 Day Pack`.
   - Flagged that **allergies are not documented** in the EHR (not NKDA) and must be verified with the patient prior to dispensing.
2. **Signed Dermatology eConsult Note (`DocumentReference/3b825c00-12f9-4216-9586-9c6618975eec`, status: `current/final`, version 2):**
   - Documented full chart review, diagnosis, HSV-1 trigger, rationale for failure of episodic antivirals and repeated prednisone tapers, first-line continuous daily suppressive antiviral regimen and 6–12 month duration (with acyclovir 400 mg PO BID / famciclovir 250 mg PO BID alternatives), therapies to avoid (repeated systemic corticosteroids and reliance on episodic antiviral therapy), symptomatic/photoprotection measures, return precautions, and follow-up plan.
3. **Inbox Check:** Verified `Inbox: 0` (no open inbox item to close).