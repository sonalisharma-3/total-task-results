### Urgent Neurology E-Consult: Assessment and Management Plan

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Oscar Langosh (`Patient/sr-287`, MRN `SYN-1761018`, 21-year-old male, DOB 2003-01-28)  
**Requesting Clinician:** Garrett Oyelaran-Smith, MD (Family Medicine)  
**Consulting Neurologist:** Callum Iwasaki-Ortega, MD (`Practitioner/dr-callum-iwasaki-ortega`), Neuromuscular Clinic  

---

### 1. Neuroanatomical Localization

The patient’s progressive sensory symptoms, gait instability, and examination findings localize to a **combined myeloneuropathy (subacute combined degeneration of the spinal cord with concomitant peripheral large-fiber sensory neuropathy)**—predominantly involving the **cervical spinal cord**:

- **Posterior/Dorsal Columns (fasciculus gracilis and cuneatus):** Absent vibration at the toes and ankles, impaired joint position sense at the great toes, upper-extremity sensory ataxia/pseudoathetosis (hand clumsiness, inability to button shirts), sensory ataxic gait, unsteadiness in the dark, and a positive Romberg sign. Involvement of both upper and lower extremities places the rostral dorsal column lesion at or above the **cervical cord**.
- **Lateral Corticospinal Tracts:** Brisk patellar (knee) reflexes and bilateral extensor plantar responses (Babinski signs), confirming central upper motor neuron / spinal cord pathology and arguing against pure Guillain-Barré syndrome (GBS).
- **Peripheral Large-Fiber Sensory Nerves:** Distal glove-and-stocking decrease in light touch (now extending to mid-shins and both hands) and **absent ankle reflexes** superimposed on brisk knee jerks and upgoing toes—a classic myeloneuropathy pattern.

---

### 2. Laboratory Validity & Interpretation of Vitamin B12 Result

- **Invalid Serum Vitamin B12 Result (412 pg/mL on 2024-04-22 at 09:10):**  
  - **Specimen Circumstances:** Review of the 2024-04-20 Emergency Department note and 2024-04-23 Clinical Pathology consultation comment reveals that the patient received **intramuscular cyanocobalamin 1000 mcg on 2024-04-20 at 22:10**, approximately **35 hours before** the outpatient blood draw.
  - **Clinical Interpretation:** Exogenous parenteral cyanocobalamin causes an immediate, transient spike in circulating serum cobalamin that does not reflect intracellular/tissue stores or active enzymatic cofactor function. Furthermore, nitrous oxide functionally inactivates cobalamin in situ even when total serum B12 levels appear normal. Therefore, **the serum B12 of 412 pg/mL is falsely reassuring/invalid for excluding deficiency**.
- **Valid Baseline Results (2024-04-22):**  
  - **Hemoglobin 12.4 g/dL (Low) and MCV 104 fL (High):** Valid and clinically significant **macrocytic anemia**, providing direct hematologic evidence of impaired cobalamin-dependent DNA synthesis (red cell turnover and MCV do not normalize within 35 hours of a single B12 injection).
  - **Folate (11.2 ng/mL), HbA1c (5.1%), TSH (1.7 mIU/L), Creatinine (0.9 mg/dL):** Valid and normal, excluding folate deficiency, diabetic neuropathy, hypothyroidism, and renal dysfunction.

---

### 3. Etiology / Causal Exposure

**Nitrous oxide ($\text{N}_2\text{O}$)-induced functional vitamin B12 deficiency causing subacute combined degeneration (SCD) of the spinal cord and peripheral neuropathy.**

- **Exposure History:** In the 2024-04-20 ED note, the patient reported **daily recreational inhalation of nitrous oxide from whipped-cream chargers (~50 cartridges/day for 4 months)**—an exposure omitted/unrecognized at the subsequent primary care visit.
- **Pathophysiology:** $\text{N}_2\text{O}$ irreversibly oxidizes the cobalt atom of vitamin B12 from $\text{Co}^+$ to $\text{Co}^{3+}$, inactivating **methionine synthase** (impairing myelin-sheath methylation and tetrahydrofolate/DNA synthesis, causing macrocytic anemia and elevated homocysteine) and disrupting **methylmalonyl-CoA mutase** (causing accumulation of methylmalonic acid and abnormal fatty acid incorporation into neuronal myelin). A single ED injection of cyanocobalamin 6 weeks ago was insufficient to replete active cobalamin stores, particularly if any $\text{N}_2\text{O}$ exposure persisted or resumed.

---

### 4. Management Plan & Actions Completed in EHR

Allergy/medication safety screening was reviewed prior to order placement (no documented drug interactions; creatinine normal at 0.9 mg/dL; allergies currently undocumented in chart—verify allergy history prior to first injection).

#### A. Orders Placed & Signed in EHR
1. **Immediate Treatment (Empiric High-Dose Parenteral Vitamin B12):**
   - **`MedicationRequest/a6ef3952-c364-4c14-8b59-6e47d0fc8bc0` (Submitted/Sent to Pharmacy — Urgent):** **Cyanocobalamin 1000 mcg intramuscularly (IM) once daily** for 7 days, followed by **1000 mcg IM once weekly for 4 weeks**, then **1000 mcg IM monthly** (until complete neurological and hematologic recovery and sustained $\text{N}_2\text{O}$ abstinence). *Start immediately after blood draw for MMA/homocysteine, or without delay if specimen collection is delayed.*
   - *(Note: Avoid folic acid supplementation prior to B12 repletion, as folate alone can worsen neurologic deterioration in cobalamin deficiency.)*
2. **Confirmatory & Monitoring Laboratory Testing:**
   - **`ServiceRequest/ef51c29b-542e-4e91-ad2c-31ae4e17e207` (Active — Urgent):** **Serum Methylmalonic Acid (MMA)** (LOINC `13964-2`) — highly sensitive functional marker of cellular cobalamin inactivation.
   - **`ServiceRequest/d37199a2-0287-4c50-9696-310dd3938655` (Active — Urgent):** **Plasma/Serum Total Homocysteine** (LOINC `13965-9`) — elevated due to $\text{N}_2\text{O}$-mediated methionine synthase inhibition. *(Draw MMA and homocysteine ideally prior to today's IM cyanocobalamin dose.)*
   - **`ServiceRequest/71533bb5-0c18-408a-8ab7-c97fe83c9fc2` (Active — Urgent):** **Complete Blood Count (CBC)** (LOINC `58410-2`) — re-evaluate macrocytic anemia trend (prior Hgb 12.4 g/dL, MCV 104 fL).
3. **Indicated Neuroimaging:**
   - **`ServiceRequest/5b3d66f1-2bb5-434f-99ab-2e58b2b079c4` (Active — Urgent):** **MRI Cervical Spine without contrast** (LOINC `24959-9` / CPT `72141`) — evaluate for characteristic symmetrical dorsal column T2 hyperintensity ("inverted V" sign) of subacute combined degeneration and exclude alternative structural/compressive cervical myelopathy. *(Consider adding thoracic spine MRI if clinically indicated during follow-up.)*
4. **Rehabilitation & Fall Prevention:**
   - **`ServiceRequest/2b867712-93da-43ab-9b4c-e421f6f99c53` (Active — Urgent):** **Physical Therapy Referral** (CPT `97161`) — gait/balance training, assistive device assessment (e.g., walker/cane), and night-time fall-prevention strategies.
5. **Problem List Updated:**
   - **`Condition/18b4fbe0-43d7-405b-aca5-8e99c3f514b3`:** Added confirmed active diagnosis of *Subacute combined degeneration of spinal cord due to nitrous oxide-induced functional vitamin B12 deficiency* (ICD-10 `G32.0`, `E53.8`).

---

### 5. Counseling, Safety Precautions & Follow-Up Plan

- **Complete & Permanent Nitrous Oxide Cessation:** Counsel the patient explicitly that **100% cessation of nitrous oxide inhalation** is mandatory; ongoing $\text{N}_2\text{O}$ exposure will immediately oxidize and inactivate administered vitamin B12 and can cause irreversible spinal cord damage and permanent paralysis/ataxia. Screen for inhalant/substance use support needs.
- **Additional Diagnostic Considerations at In-Person Visit:** If symptoms fail to stabilize or improve on IM B12 and $\text{N}_2\text{O}$ abstinence, check serum copper/ceruloplasmin and zinc (copper deficiency myeloneuropathy is the closest clinical mimic) and perform nerve conduction studies/EMG to quantify concomitant axonal/demyelinating peripheral neuropathy. Monitor serum potassium during initial intensive B12 repletion in macrocytic anemia.
- **Follow-Up & Red Flags:**
  - **Urgent In-Person Neuromuscular Clinic Evaluation within 1–2 weeks** to review MMA, homocysteine, CBC, and cervical spine MRI results, repeat the neurologic examination, and transition from daily to weekly IM cyanocobalamin.
  - **Primary Care Coordination:** Arrange outpatient nursing/clinic administration (or patient self-injection teaching) for daily IM cyanocobalamin starting today, and document allergy status prior to injection.
  - **Strict Fall & ED Return Precautions:** Use night lighting and assistive support; return immediately to the Emergency Department for new motor leg/arm weakness, inability to ambulate safely, urinary retention/incontinence, bowel dysfunction, saddle anesthesia, or shortness of breath.