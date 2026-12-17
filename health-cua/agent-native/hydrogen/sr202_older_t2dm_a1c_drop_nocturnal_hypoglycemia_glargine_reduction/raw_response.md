### Clinical Summary & Actions Completed (`Patient/sr-202`, King Mayert, MRN `SYN-1972686`)

All actions were performed and verified on branch `hcua-an-hydrogen-a1467548` as `dr-leopold-marchbanks` (Physician / Endocrinology).

#### 1. Diabetes History & Current Status
- **A1c Trajectory**:
  - `2023-11-15`: **10.4%** (`Observation/sr-202-obs-0`) — started insulin glargine 10 units QHS on `2023-11-20` with self-titration instructions (2 units every 3 days to fasting BG 100–130 mg/dL).
  - `2024-02-20`: **7.6%** (`Observation/sr-202-obs-1`).
  - `2024-05-29`: **6.2%** (`Observation/sr-202-obs-2`).
- **Recent Labs & Vitals (`2024-05-29`)**:
  - Creatinine `1.0 mg/dL` (`Observation/sr-202-obs-3`), eGFR `76 mL/min/1.73m²` (`Observation/sr-202-obs-4`), Hemoglobin `14.2 g/dL` (`Observation/sr-202-obs-5`).
  - Weight `78 kg` (down 4 kg since Jan 2024), Height `175 cm` (BMI `25.5 kg/m²`), BP `128/74 mmHg`, HR `70 bpm`.
  - Allergies: Not documented in chart.
- **Current Diabetes Medications**:
  - **Insulin glargine 100 UNT/ML pen** (`MedicationRequest/sr-202-med-2`): patient self-titrated up to **30 units SC once daily at bedtime**.
  - **Metformin hydrochloride 1000 mg PO twice daily** (`MedicationRequest/sr-202-med-0`).
  - **Sitagliptin 100 mg PO once daily** (`MedicationRequest/sr-202-med-1`).
  - *(Also on Hydrochlorothiazide 25 mg PO daily for essential hypertension, `MedicationRequest/sr202-medicationrequest-3`).*
- **Recent Telephone Encounter (`2024-05-30`, Grace Oyelaran, RN, CDCES, `DocumentReference/sr-202-doc-1`)**:
  - 14-day meter download showed fasting glucose **58–84 mg/dL** with **5 readings <70 mg/dL**.
  - **Severe nocturnal hypoglycemia** on `2024-05-26` at `03:10`: BG **48 mg/dL** with sweating and confusion, requiring third-party assistance (neighbor gave juice). No missed meals, no alcohol.

#### 2. Clinical Assessment & Glycemic Target
- **Over-treatment**: An A1c of **6.2%** on basal insulin in a 75-year-old represents over-treatment and is directly causing recurrent fasting hypoglycemia and a Level 2/3 nocturnal hypoglycemic event.
- **Individual Hypoglycemia Risk Factors**: Advanced age (75 years), living alone (widowed), active driver (safety risk), recent 4 kg weight loss reducing insulin requirements, and patient self-titration of basal insulin to 30 units QHS.
- **Appropriate Glycemic Target**: Per ADA guidelines for older adults, target an individualized **A1c of 7.0–7.5% (<7.5%)** and **fasting glucose 100–130 mg/dL** with zero readings <70 mg/dL.

#### 3. Persisted Orders & Documentation
1. **Discontinued Prior Basal Insulin Order**:
   - `MedicationRequest/sr-202-med-2` (version 3): Transitioned `active → stopped` (discontinued) with reason *"Dose reduced to 20 units QHS due to A1c 6.2% and nocturnal/fasting hypoglycemia"*.
2. **New Basal Insulin Order**:
   - `MedicationRequest/328d7257-58e9-4c02-9200-16702ce88b52` (version 1, `ordered`): **Insulin glargine 100 UNT/ML Injectable Solution (pen), 20 units subcutaneously once daily at bedtime** (~33% dose reduction; explicit instruction not to self-titrate upward; target fasting BG 100–130 mg/dL). Metformin 1000 mg BID and Sitagliptin 100 mg daily continued.
3. **Follow-Up Glycemic Monitoring Order**:
   - `ServiceRequest/217a7e7b-43b1-4909-8286-3a582d820221` (version 1, `active`): **Hemoglobin A1c (LOINC 4548-4)**, routine, for 3-month reassessment after basal insulin de-intensification.
4. **Signed Clinical Assessment & Plan Note**:
   - `DocumentReference/676e8c51-f056-49cb-a273-3d4b1e55e08c` (version 2, `status: current`, `docStatus: final`): **"Endocrinology Diabetes Management Reassessment"** authored by Leopold Marchbanks, MD (`2024-06-03T15:00:00+00:00`), summarizing the A1c trajectory, hypoglycemia risk assessment, dose reduction, daily fasting & pre-driving SMBG instructions, 1–2 week Endocrinology/CDCES meter-log follow-up, and 3-month repeat A1c.