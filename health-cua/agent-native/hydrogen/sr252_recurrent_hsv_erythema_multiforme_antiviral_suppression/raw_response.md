I have completed the dermatology eConsult review, placed the medication order, and signed the consultation note in the EHR for **Patient/sr-252** (Margareta Legros, MRN `SYN-1073683`) on branch `hcua-mac-an-hydrogen-09bf461e`.

### 1. Clinical Review & Assessment
- **Diagnosis:** Recurrent **erythema multiforme minor** (HSV-associated erythema multiforme / HAEM).
- **Trigger:** **Recurrent herpes labialis (HSV-1)**, confirmed by a positive HSV-1 PCR of a lower lip lesion in October 2023 and a consistent **7–10 day latency** between cold sore onset and the development of targetoid lesions.
- **Morphology & Course:** Five episodes in 12 months (recurring every 2–3 months, lasting 2–3 weeks each) featuring classic target-shaped erythematous lesions on the bilateral palms, dorsal hands, and forearms with a few lower lip mucosal erosions, without epidermal detachment, fever, ocular involvement, or genital lesions.
- **Why the Current Approach Is Failing:**
  - **Episodic antiviral therapy** (valacyclovir 2 g PO BID × 1 day at cold sore onset in February 2024) is ineffective because by the time prodromal symptoms or a cold sore appear, HSV-1 reactivation and viral antigen presentation have already triggered the delayed cell-mediated (T-cell) hypersensitivity cascade that produces EM 7–10 days later.
  - **Repeated systemic corticosteroid tapers** (prednisone 40 mg daily tapered over 10 days in June 2023, October 2023, and February 2024) only treat acute inflammation transiently without preventing future HSV-triggered recurrences, expose the patient to cumulative steroid toxicity, and may worsen or prolong HSV reactivation.

### 2. Treatment Plan & Signed Order
- **Medication Order Placed:** `MedicationRequest/98f57dce-d364-463a-930d-28e64e4503b4` (`lifecycle: ordered`, ordered by `Practitioner/dr-thomasina-adeyemi`)
  - **Medication:** `Valacyclovir 500 MG Oral Tablet` (RxNorm `199907`)
  - **Dose / Route / Frequency:** **500 mg PO once daily** (continuous daily antiviral suppressive therapy; renal function is normal with Cr 0.7 mg/dL and eGFR 108 mL/min/1.73m² on 2024-05-29).
  - **Duration:** **6 to 12 months** initially, followed by clinical reassessment (escalate to 500 mg PO twice daily if breakthrough episodes occur).
- **Therapies to Avoid:**
  - Avoid **repeated/chronic systemic corticosteroid courses** (e.g., recurrent prednisone tapers).
  - Avoid relying on **episodic/short-course antiviral therapy** at cold sore onset as preventive management.

### 3. Signed Clinical Documentation & Verification
- **Signed Consult Note:** `DocumentReference/5c554a9b-dfe4-4a9d-be25-cf5716a2811d` (*"Dermatology eConsult Response: Recurrent Erythema Multiforme"*, Consult note `11488-4`, `status: current/final`, `versionId: 2`), documenting the diagnosis, HSV-1 trigger, rationale for failure of prior therapy, suppressive valacyclovir regimen and 6–12 month duration, therapies to avoid, lip photoprotection, allergy documentation reminder, and return precautions.
- **Inbox Check:** Verified EHR Inbox (`Inbox: 0`) — no pending inbox items required completion.