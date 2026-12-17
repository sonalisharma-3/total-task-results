### Headache Classification and Management — Patient/sr-286 (MRN SYN-8166467)

#### 1. Clinical Assessment & Headache Classification (ICHD-3)
- **Primary Diagnosis**: **Probable Hemicrania Continua (ICHD-3 3.4)** — pending confirmation of absolute responsiveness to therapeutic indomethacin (criterion D) and exclusion of secondary structural etiology via MRI brain (criterion E).
- **Supporting Clinical Features**:
  - **Laterality**: Strictly unilateral, side-locked right-sided headache that has never switched sides.
  - **Duration & Course**: Continuous daily headache for ~5 months (since ~December 2023) with **no pain-free days**, baseline pain 3–4/10 with exacerbations to 8/10 lasting several hours, 2–4 times/week.
  - **Cranial Autonomic Features & Restlessness**: Ipsilateral right-sided lacrimation, conjunctival injection, ptosis, and nasal congestion, plus restlessness/agitation (pacing) during exacerbations.
  - **Why Prior Urgent Care Diagnosis of Cluster Headache (ICHD-3 3.1) Is Incorrect**: Cluster headache presents with discrete attacks (15–180 minutes) separated by pain-free intervals, often with circadian/nocturnal periodicity and response to triptans. This patient has continuous 5-month background pain, exacerbations lasting several hours, no circadian periodicity, never smoked, and had little or no response to oral sumatriptan (6–8 days/month, below the ≥10 days/month triptan medication-overuse threshold).
  - **Other Differentials**: Secondary TAC/structural mimic (must exclude with MRI brain), paroxysmal hemicrania (discrete 2–30 min attacks >5/day), giant cell arteritis (ESR normal at 9 mm/h on 2024-05-29).

#### 2. Key Safety Conditions Identified
- **High-Risk GI Bleeding History** *(Gastroenterology follow-up, 2019-10-21, Anselm Nakashima-Doyle, MD)*: Hospitalized August 2019 for melena from a **bleeding duodenal ulcer** treated endoscopically and requiring **2 units PRBC transfusion**. *H. pylori* was eradicated (negative urea breath test 2019-10-21), but GI explicitly counseled on recurrent ulcer bleeding risk with future NSAID therapy. **Mandatory PPI gastroprotection** is required for the entire duration of indomethacin therapy.
- **Essential Hypertension & Renal Monitoring**: Well-controlled (BP 122/76 mmHg) on amlodipine 2.5 mg daily and hydrochlorothiazide 25 mg daily; normal baseline renal function (Cr 0.8 mg/dL, eGFR 91 mL/min/1.73m²) and hemoglobin (13.4 g/dL). Indomethacin can raise BP, blunt thiazide/CCB antihypertensive efficacy, and increase renal risk alongside HCTZ -> requires home BP monitoring and follow-up BMP + CBC in 2–4 weeks.
- **Allergies Not Documented**: EHR shows no allergy documentation (not NKDA); verify absence of NSAID/aspirin or PPI hypersensitivity prior to dispensing.

#### 3. Signed Orders & Clinical Note Persisted on Branch `hcua-an-neon-3cdf2bed`
1. **Treatment — Indomethacin** (`MedicationRequest/f796422c-254b-48ee-beea-a8b896f9b989`, lifecycle `pending-verification`):
   - **Indomethacin 25 mg Oral Capsule**: 25 mg PO TID with meals for 5–7 days; if incomplete response, titrate to 50 mg PO TID with meals for 7–10 days (up to 75 mg PO TID if needed for diagnostic/therapeutic trial); once pain-free, taper to lowest effective maintenance dose.
2. **Protective Therapy — Pantoprazole** (`MedicationRequest/a432553b-a617-42f9-835d-ccceb14c5a2b`, lifecycle `pending-verification`):
   - **Pantoprazole 40 mg Oral Delayed-Release Tablet**: 40 mg PO once daily (30–60 minutes before breakfast) for the entire duration of indomethacin therapy for GI mucosal protection.
3. **Neuroimaging — MRI Brain** (`ServiceRequest/d55b52e5-35a7-4834-be9c-057eb81e3b33`, status `active`):
   - **MR Brain (LOINC 24590-2)** — MRI brain with and without IV contrast (pituitary/sellar region, cavernous sinus, brainstem/posterior fossa) to exclude secondary structural mimics in a 51-year-old female with new-onset strictly unilateral continuous headache and no prior head imaging (eGFR 91, Cr 0.8).
4. **Signed Consultation Note** (`DocumentReference/7760f6bf-2bb8-42d0-9ceb-714b9bc1cf4c`, `status: current`, `docStatus: final`):
   - Documents ICHD-3 classification, supporting features, differential diagnosis, indomethacin titration protocol, mandatory PPI gastroprotection and GI/BP/renal safeguards, agents avoided (sumatriptan, cluster headache therapies such as oxygen/verapamil/lithium, other NSAIDs, opioids/butalbital), contingency alternatives if indomethacin is not tolerated, and 2–4 week Headache Clinic follow-up with headache diary, home BP log, MRI review, and follow-up BMP/CBC.

*(Note: No pending `Task`/inbox items existed on this branch; all 7 write/transition operations were verified via `write_log`, `notes_read`, and `meds_reconcile`.)*