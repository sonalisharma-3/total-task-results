I have completed the neurology consultation for **Suk Cormier** (`Patient/sr-201`, MRN `SYN-2488252`) on branch `hcua-an-hydrogen-7247fdeb` as **Dr. Tobias Reinholt** (`Practitioner/dr-tobias-reinholt`).

### 1. Clinical History & Red-Flag Review
- **Headache History:** 35-year-old female with migraine without aura since adolescence. Over the past 3 months, she has had **9 migraine days/month** (unilateral or bifrontal, pulsating, lasting 6–24 hours, with photophobia, phonophobia, and nausea).
- **Comorbidities & ROS:** Clinically stable **pulmonic valve stenosis** (soft systolic murmur, BP 112/70 mmHg, HR 76 bpm, Cr 0.7 mg/dL). Negative ROS for asthma, depression, and Raynaud phenomenon; never smoked. Allergies are not documented in the EHR (not NKDA; flagged for verification).
- **Reproductive / Medication History:** Stopped combined oral contraceptive (`norgestimate-ethinyl estradiol`) on 2024-03-01 and started `folic acid 0.4 mg` daily for preconception planning per Gynecology note (2024-03-11); serum quantitative hCG on 2024-05-28 was negative (`1 m[IU]/mL`). Note: The procedure log also records `Ligation of bilateral fallopian tubes` on 2024-03-16 (after sterilization education on 2024-02-21); this discrepancy should be clarified with the patient.
- **Red-Flag Assessment (SNOOP4):** **None.** No thunderclap onset, no aura, no focal neurologic deficits or papilledema (normal comprehensive neurologic exam on 2024-05-28), no fever/systemic symptoms, and no positional or exertional trigger.

### 2. Headache Classification
- **Type:** **Migraine without aura** (ICHD-3 1.1).
- **Frequency:** **High-frequency episodic migraine** (9 migraine days/month; <15 headache days/month, so does not meet chronic migraine criteria).
- **Acute-Medication Use:** Rizatriptan 10 mg PO PRN (~7 days/month) + acetaminophen (~2 days/month), totaling ~9 acute medication days/month (no opioids or butalbital). Does not meet criteria for Medication Overuse Headache (triptan threshold ≥10 days/month), but is approaching the triptan overuse threshold.
- **Disability:** **Severe disability** — **MIDAS score 24**, with 4 missed night-shift nursing shifts in the past month.

### 3. Management Plan & Persisted EHR Records
- **Preventive Therapy (Ordered):**
  - **`MedicationRequest/e618e505-9d5d-492e-89f0-b79ea9847d55`** — **Metoprolol 25 MG Oral Tablet** (`RxNorm 6918`), 25 mg PO twice daily (`ordered`), titrating as needed and tolerated.
  - **Rationale:** Preventive therapy is indicated due to high-frequency episodic migraine (9 days/month), severe disability (MIDAS 24), and proximity to triptan overuse. Beta-blockers (metoprolol/propranolol) have Level A evidence for migraine prevention, are pregnancy-compatible (avoiding teratogenic valproate/topiramate and CGRP mAbs/gepants given the preconception visit and folic acid supplementation), and are non-sedating/non-cognitively impairing for a night-shift nurse. Screened negative for asthma, depression, and Raynaud phenomenon, with normal BP/HR and stable pulmonic valve stenosis.
- **Acute Therapy:** Continue rizatriptan 10 mg PO PRN at migraine onset; counsel to limit triptan use to <10 days/month.
- **Neuroimaging Decision:** **Not ordered.** Per AAN/AHS and Choosing Wisely guidelines, neuroimaging is not indicated for longstanding typical migraine without aura with a normal neurologic exam and no red-flag features.
- **Signed Consultation Note:**
  - **`DocumentReference/7b69fbeb-827d-4c6b-82a0-84e1d58a011b`** — *"Neurology consultation: Migraine classification and preventive treatment plan"*, signed (`status: current`, `docStatus: final`, `versionId: 2`).