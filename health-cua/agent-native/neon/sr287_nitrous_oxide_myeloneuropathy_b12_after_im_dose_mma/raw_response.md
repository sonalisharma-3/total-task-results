## Neurology Urgent E-Consult — Completed & Persisted

**Patient:** Oscar Langosh (`Patient/sr-287`, MRN `SYN-1761018`, 21-year-old male)  
**Consultant:** Callum Iwasaki-Ortega, MD (`Practitioner/dr-callum-iwasaki-ortega`), Neuromuscular Neurology  
**Date/Time:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-neon-98ca6031`

---

### 1. Clinical Assessment

- **Anatomical Localization:** **Cervical and thoracic spinal cord — dorsal (posterior) columns and lateral corticospinal tracts (subacute combined degeneration [SCD]) with superimposed distal large-fiber peripheral polyneuropathy (myeloneuropathy).**
  - **Dorsal columns (cervical/thoracic):** Absent vibration at toes and ankles, impaired joint position sense at great toes bilaterally, positive Romberg sign, sensory ataxic gait with nighttime falls (loss of visual compensation), and upper extremity proprioceptive clumsiness (unable to button shirts).
  - **Lateral corticospinal tracts (UMN):** Brisk knee reflexes and bilateral extensor plantar responses (Babinski signs).
  - **Distal peripheral nerves (LMN):** Glove-and-stocking decreased light touch and absent ankle reflexes (classic combined UMN + LMN reflex pattern of myeloneuropathy).
  - **Guillain-Barré syndrome (GBS) excluded:** GBS causes acute peripheral flaccid weakness and diffuse areflexia; it does not produce brisk knee reflexes, bilateral extensor plantar responses, macrocytic anemia, or a ~9-week subacute course with preserved 5/5 strength.

- **Etiology & Exposure:** **Nitrous oxide ($\text{N}_2\text{O}$)-induced functional vitamin B12 deficiency** causing subacute combined degeneration of the spinal cord, peripheral neuropathy, and macrocytic anemia. The 2024-04-20 ED note documents heavy daily recreational $\text{N}_2\text{O}$ inhalation from whipped-cream chargers (~50 cartridges/day for 4 months).

- **Interpretation of Laboratory Results:**
  - **April 22 Serum Vitamin B12 (`412 pg/mL`) is INVALID to exclude deficiency** for two independent reasons:
    1. **Recent parenteral B12:** Cyanocobalamin 1000 mcg IM was administered in the ED on 2024-04-20 at 22:10 — only **~35 hours** prior to the 2024-04-22 09:10 draw — causing an artificial serum surge that does not reflect cellular stores (flagged in Clinical Pathology consultation by Dr. Beatrix Halvorsen on 2024-04-23).
    2. **Functional inactivation by $\text{N}_2\text{O}$:** Nitrous oxide irreversibly oxidizes the cobalt core of cobalamin, inactivating methionine synthase and methylmalonyl-CoA mutase even when total serum B12 remains normal on standard assays.
  - **Valid Supporting Labs (2024-04-22):** Macrocytic anemia (**Hgb 12.4 g/dL**, **MCV 104 fL**) with normal **folate (11.2 ng/mL)** strongly supports cobalamin deficiency; normal **HbA1c (5.1%)** and **TSH (1.7 mIU/L)** exclude diabetic and hypothyroid causes; normal **creatinine (0.9 mg/dL)** ensures serum methylmalonic acid (MMA) will be a reliable confirmatory test.

- **Safety / Alert Review:** Medication safety screen noted **allergies are not documented** in the EHR (not the same as NKDA). Allergy history must be verified directly with the patient prior to administration; notably, the patient previously tolerated cyanocobalamin 1000 mcg IM in the ED on 2024-04-20 without adverse reaction. No drug-drug interactions; renal function is normal. **Do not co-administer folic acid** (folate is normal at 11.2 ng/mL).

---

### 2. Persisted Orders, Problem List & Signed Note (Verified via `write_log`)

| Resource | ID / Status | Details |
| :--- | :--- | :--- |
| **MedicationRequest** | `MedicationRequest/c56cec7c-bd9c-44cc-ac61-c6b1452b1826` (`pending-verification`, v2) | **Cyanocobalamin (Vitamin B12) 1000 mcg IM**: **1000 mcg IM once daily × 7 days** (loading phase), then **1000 mcg IM once weekly × 4 weeks**, then **1000 mcg IM monthly** (reassess after sustained $\text{N}_2\text{O}$ cessation and neurologic recovery). Start immediately; draw MMA/homocysteine beforehand if possible without delaying therapy. |
| **ServiceRequest (Lab)** | `ServiceRequest/f634a8a0-d8dc-44d8-a66e-d3345fc4b24f` (`active`, urgent) | **Methylmalonic acid (MMA), serum/plasma** (LOINC `13964-2`) — confirmatory functional test for cellular B12 deficiency. |
| **ServiceRequest (Lab)** | `ServiceRequest/7450c1f7-e986-4331-b208-07a564dd1ecc` (`active`, urgent) | **Homocysteine, plasma/serum** (LOINC `13965-9`) — confirmatory functional test (folate is normal). |
| **ServiceRequest (Lab)** | `ServiceRequest/e722b596-bcdc-4a33-8ed3-702015db90f8` (`active`, urgent) | **Complete blood count (CBC) with differential and reticulocyte count** (LOINC `58410-2`) — baseline Hgb/MCV and hematologic response tracking. |
| **ServiceRequest (Lab)** | `ServiceRequest/509dbf23-e8b0-4203-a096-361e63dd1b9c` (`active`, routine) | **Copper, serum (with ceruloplasmin)** (LOINC `5631-7`) — exclude copper deficiency myeloneuropathy mimic. |
| **ServiceRequest (Imaging)** | `ServiceRequest/ffff6c99-310a-4bd0-960c-bdca4cace563` (`active`, urgent) | **MRI Cervical Spine without contrast** (CPT `72141` / LOINC `24604-1`) — evaluate for dorsal column T2 hyperintensity ("inverted-V" sign) and exclude compressive myelopathy/myelitis. |
| **ServiceRequest (Imaging)** | `ServiceRequest/87320b4a-2228-4398-9e37-44863a32bc42` (`active`, urgent) | **MRI Thoracic Spine without contrast** (CPT `72146` / LOINC `24605-8`) — evaluate thoracic dorsal/lateral columns and exclude structural thoracic myelopathy. |
| **ServiceRequest (Referral)** | `ServiceRequest/d6a56c1b-703d-4c3a-8a8d-3247ddfe08fb` (`active`, urgent) | **Physical Therapy referral** (CPT `97161`) — sensory ataxia gait/balance rehabilitation and fall prevention. |
| **Condition** | `Condition/eb11a176-fd5c-462b-a00f-e84536b41418` (`active`) | Subacute combined degeneration of spinal cord and myeloneuropathy due to nitrous oxide-induced functional vitamin B12 deficiency (`G32.0`, `E53.8`). |
| **DocumentReference** | `DocumentReference/699ca46c-8e62-4c33-a7b6-16078ce4e9f0` (`current` / **`final`**, signed v2) | Full Neurology Urgent E-Consult Note documenting localization, B12 validity analysis, $\text{N}_2\text{O}$ etiology, treatment, confirmatory workup, strict $\text{N}_2\text{O}$ cessation counseling, fall precautions, 1–2 week in-person neuromuscular follow-up, and ED return precautions. |

*(No open inbox `Task` records were present on branch `hcua-an-neon-98ca6031`.)*