### Clinical Assessment and Etiologic Evaluation: Progressive Sensory Neuropathy

**Patient:** Kay Halvorson (MRN: `SYN-8193153` / `Patient/sr-258`, DOB: 1959-05-23, Age 65)  
**Date/Time of Evaluation:** 2024-06-03T15:00:00+00:00  
**Attending Neurologist:** Leopold Sandoval-Ekwueme, MD (`Practitioner/dr-leopold-sandoval-ekwueme`)  
**Resident Examination Reviewed:** Priyanka Halvorsen-Mbeki, MD (2024-05-30)  
**Referring Provider:** Gwendolyn Afolabi-Strauss, MD (Primary Care)

---

### 1. History, Examination Review, and Neuroanatomical Localization

* **Clinical Presentation & Exposure History:**  
  65-year-old female school librarian with chronic congestive heart failure, obesity, and bilateral carpal tunnel syndrome (since 2021, managed with nocturnal wrist splints) referred for a 10-month history of progressive numbness and burning paresthesias beginning in both feet and spreading to the fingertips, accompanied by progressive gait unsteadiness that worsens markedly in the dark and in the shower. She has no alcohol use, no prior chemotherapy, and no occupational solvent or heavy-metal exposure.
* **Key Medication Reconciliation Finding (2024-05-20 PharmD review):**  
  In addition to her prescription medications (`carvedilol 25 mg`, `lisinopril 20 mg`, `losartan potassium 50 mg`, `furosemide 40 mg`, and `naproxen sodium 220 mg PRN`), the patient has been taking over-the-counter **pyridoxine (vitamin B6) 250 mg PO twice daily** (started ~March 2022 for carpal tunnel symptoms) **plus a daily B-complex 100 capsule containing 100 mg of vitamin B6**, totaling **~600 mg/day of vitamin B6 for >2 years** (nearly 400× the adult RDA and 6× the 100 mg/day tolerable upper intake level). At her 2024-04-29 primary care visit—before supplement reconciliation—she had been inadvertently encouraged to continue her B vitamins for nerve health.
* **Examination Localization:**  
  * **Motor & Cranial Nerves:** Cranial nerves intact; muscle strength completely preserved (5/5 throughout).
  * **Sensory:** Severe large-fiber sensory loss (absent vibration at toes, reduced vibration at ankles and fingertips; impaired joint position sense at toes) with milder distal small-fiber involvement (reduced pinprick in a stocking-glove distribution to mid-shins and fingertips).
  * **Reflexes & Gait:** Reduced knee jerks, absent ankle jerks, no Babinski sign; positive Romberg sign and unsteady tandem gait with preserved casual gait when visual cues are available.
  * **Localization:** **Peripheral sensory nervous system — specifically a pure sensory, predominantly large-fiber axonal polyneuropathy or dorsal root ganglionopathy (sensory neuronopathy).** Complete sparing of motor strength coupled with profound loss of vibration/proprioception, distal hyporeflexia/areflexia, and prominent sensory ataxia (Romberg positivity and visual dependence in the dark/shower) localizes to the dorsal root ganglia (DRG) sensory cell bodies and/or their large myelinated A-beta peripheral axons and central dorsal column projections, without upper motor neuron signs to suggest primary myelopathy.

---

### 2. Etiologic Evaluation

* **Most Likely Cause — Pyridoxine (Vitamin B6) Neurotoxicity (Hypervitaminosis B6):**  
  Chronic megadose pyridoxine intake (~600 mg/day for >2 years) is a classic toxic cause of dorsal root ganglionopathy (sensory neuronopathy) and predominantly large-fiber sensory axonal neuropathy producing stocking-glove paresthesias, areflexia, and severe sensory ataxia with complete motor sparing.
* **Causes Addressed/Excluded by Existing Results (2024-04-26 Labs & History):**
  * **Metabolic:** Diabetes mellitus/prediabetes excluded (`HbA1c 5.3%`, `glucose 88 mg/dL`); hypothyroidism excluded (`TSH 1.9 mIU/L`); uremic neuropathy excluded (`creatinine 0.8 mg/dL`).
  * **Nutritional:** Vitamin B12 deficiency excluded (`vitamin B12 645 pg/mL`, normal `methylmalonic acid 0.21 umol/L`); no anemia (`hemoglobin 13.4 g/dL`), bariatric history, or zinc exposure to suggest copper deficiency.
  * **Immune / Paraproteinemic / Inflammatory:** Monoclonal gammopathy (MGUS, myeloma, Waldenström) addressed by negative **SPEP with immunofixation**, normal `ESR (9 mm/h)`, normal hemoglobin, and normal creatinine. Autoimmune/paraneoplastic sensory neuronopathy (e.g., Sjögren syndrome, anti-Hu) is much less likely given the clear toxic exposure, absence of sicca or constitutional symptoms, and normal ESR, though reserved as a contingency if symptoms progress well beyond B6 cessation.
  * **Other Toxic / Medication:** Alcohol, chemotherapy, and occupational toxins excluded by history; none of her prescription cardiac medications or PRN naproxen produce sensory ganglionopathy.
  * **Hereditary:** Unlikely given subacute-to-chronic onset over 10 months at age 64–65, absence of motor weakness or foot deformities, and no family history.

---

### 3. Actions Completed in the EHR & Comprehensive Management Plan

1. **Signed EHR Orders Placed (`Patient/sr-258`, requester `Practitioner/dr-leopold-sandoval-ekwueme`):**
   * **Serum Vitamin B6 (Pyridoxal 5'-phosphate) Level** (`LOINC 2875-3`, `ServiceRequest/9ccbb6fb-d3d7-46a4-838d-0d6bdf6c2375`, status: `active`/signed) — to biochemically confirm pyridoxine toxicity at baseline and guide follow-up clearance.
   * **Nerve Conduction Studies and Electromyography (NCS/EMG)** (`SNOMED 274802003`, `ServiceRequest/f5e7c57e-e2ed-4ab8-b8ee-096d36a7691e`, status: `active`/signed) — to characterize large-fiber axonal sensory neuropathy vs. non-length-dependent dorsal root ganglionopathy, verify motor sparing, quantify baseline SNAP amplitudes, and assess superimposed bilateral carpal tunnel syndrome.
   * **Physical Therapy Referral** (`CPT/LOINC 97161`, `ServiceRequest/15e8ca6b-b42b-45ae-846c-ab509c5e119e`, status: `active`/signed) — for sensory ataxia, proprioceptive/balance rehabilitation, gait training, and fall prevention.
2. **Problem List & Clinical Documentation Entered:**
   * Added active provisional problem **Pyridoxine (vitamin B6)-induced sensory neuropathy / dorsal root ganglionopathy** (`ICD-10-CM G62.2` / `SNOMED 230572002`, `Condition/dd3519f3-5c27-43cd-9b75-3b681dbe8bd3`).
   * Documented the full **Neuromuscular Attending Consultation & Etiologic Evaluation Note** in the EHR (`DocumentReference/942dd110-0445-4480-987c-5a67fe7b32bc`; note saved in chart; signature modal remained open at cutoff). (Inbox checked: 0 pending inbox tasks were present.)
3. **Exposure Cessation, Counseling, and Care Coordination:**
   * **Immediate discontinuation of all vitamin B6-containing products:** Stop OTC pyridoxine 250 mg BID and daily B-complex 100 immediately, and avoid multivitamins/supplements/energy drinks containing pyridoxine ( explicitly correcting prior advice to continue B vitamins). Continue vitamin D3 1,000 IU daily and nocturnal wrist splints for carpal tunnel syndrome.
   * **Prognosis & Safety Counseling:** Counsel on the expected **"coasting" phenomenon** (symptoms may transiently worsen or plateau for 2–4 weeks after stopping pyridoxine before stabilizing and gradually improving over months, with potential residual large-fiber deficit) and strict home fall precautions (night lighting, shower grab bars/non-slip mats/shower chair, avoiding walking in darkness).
   * **Primary Care Coordination & Follow-up:** Communicate supplement cessation plan to PCP Dr. Afolabi-Strauss and flag concurrent dual RAAS blockade (`lisinopril 20 mg` + `losartan 50 mg`) alongside `furosemide` and PRN `naproxen` for primary care medication safety review. Follow up in Neuromuscular Clinic in 3 months after NCS/EMG and serum B6 results; pursue immune/paraneoplastic ganglionopathy serologies (SSA/SSB, ANA, anti-Hu/ANNA-1) only if progression continues beyond the expected coasting period despite normalized B6 levels.