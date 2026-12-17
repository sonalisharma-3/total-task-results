### Clinical Summary & Actions Completed (`Patient/sr-254`, MRN `SYN-6103668`)

#### 1. Clinical History & Timeline Reviewed
- **2019-09-10 (`DocumentReference/sr-254-doc-0`)**: New patient intake; no personal psychiatric history. **Family history**: father with **Bipolar I disorder (treated with lithium)**; paternal aunt **died by suicide**.
- **2024-04-29 (`DocumentReference/sr-254-doc-1`)**: Presented with 6 weeks of depressive symptoms after a breakup (PHQ-9 = 18, no SI, no prior elevated mood). TSH was normal (`1.9 mIU/L`, `Observation/sr-254-obs-0`). Diagnosed with *Major depressive disorder, single episode, moderate* and started on **sertraline** 25 mg PO daily × 1 week, then 50 mg PO daily (`MedicationRequest/sr-254-med-0`).
- **2024-06-02 (`DocumentReference/sr-254-doc-2`)**: After-hours call from roommate reporting **6 days** of sleeping 2–3 hours/night without fatigue, rapid/pressured speech, starting three new business plans, and ~$2,800 in impulsive online spending. Patient reported feeling "better than ever" with rapid speech, denying SI, hallucinations, or substance/alcohol use. Sertraline was stopped overnight and today's visit was scheduled.
- **Current Status (`2024-06-03`)**: Vitals at 13:30 UTC: HR 92 bpm, BP 124/80 mmHg; Weight 58 kg, BMI 22.1 kg/m². Active medications include Natazia (oral contraceptive), fluticasone MDI, albuterol inhalation solution, fexofenadine, and epinephrine auto-injector.

#### 2. Assessment & Revised Diagnosis
- **Reaction Classification**: **Antidepressant-induced hypomania/mania (SSRI-induced mood switch)** triggered by sertraline.
- **Diagnostic Implication**: Unmasks underlying **Bipolar Spectrum Disorder** (revised from unipolar MDD to **Bipolar disorder, unspecified — antidepressant-induced hypomanic/manic switch, ICD-10-CM `F31.9`**, `Condition/16ac3a14-da4e-42c0-88d5-dde0da51c246`), supported by 6 days of syndromal hypomanic/manic symptoms with financial/functional impairment and strong first-degree family history of Bipolar I and suicide.
- **Treatment Implications**:
  - **Sertraline** must remain permanently discontinued and is now documented as a high-criticality medication intolerance (`AllergyIntolerance/703a2fcd-f413-43fa-95c2-437db1d4e85e`).
  - **Antidepressant monotherapy (SSRIs/SNRIs)** is contraindicated due to mood-switch/destabilization risk.
  - **Valproate** is avoided in a reproductive-age female due to teratogenicity.
  - **Lithium** is a strong long-term candidate given paternal lithium-responsive Bipolar I and anti-suicidal benefit, but **must await baseline renal function (Cr/eGFR), electrolytes, and negative pregnancy test**.

#### 3. Signed Orders, Referrals & Follow-Up Entered
- **Medication Order**:
  - **Quetiapine 50 mg PO QHS** (#14 tablets, 0 refills) for acute hypomanic symptom control and sleep stabilization pending baseline labs and psychiatry evaluation (`MedicationRequest/809c1620-fe8a-47fe-af9e-44e41100b769`, lifecycle `ordered`).
- **Diagnostic & Baseline Lab Orders (`ServiceRequest`, all `active`)**:
  - **Comprehensive Metabolic Panel (CMP)** (`24323-8`, urgent): `ServiceRequest/e8baab5a-a2d8-4717-953c-d0d0372f2912`
  - **Complete Blood Count (CBC)** (`58410-2`, routine): `ServiceRequest/0fabbf98-d29e-4cc6-a644-a13e4fe830c0`
  - **Urine / serum beta-hCG (pregnancy test)** (`2118-8`, STAT): `ServiceRequest/534df248-9df3-43e0-b935-8ce303bf4641`
  - **Urine drug screen (toxicology)** (urgent): `ServiceRequest/d25e7be4-2caa-4c74-a932-57ba604d4db9`
  - **Lipid panel** (`57698-3`, routine): `ServiceRequest/4b9395a2-d943-4d2b-b696-c34c9219d67c`
  - **12-lead ECG** (`11524-6`, routine): `ServiceRequest/f992ab5c-bf70-4776-b531-79d6ad7f9819`
- **Referral**:
  - **Psychiatry / Behavioral Health referral (`REF-PSYCH`, urgent)**: `ServiceRequest/89dc1763-6c11-4d55-b13f-d68800b778fa`
- **Follow-Up Appointment**:
  - **1-week PCP Follow-up** booked for `2024-06-10T15:00:00Z` with Dr. Cordelia Ashworth-Nyong (`Appointment/4f76e32c-ed7e-4421-8ce7-92c380b25994`).

#### 4. Documentation & Verification
- **Signed Clinical Note**: `DocumentReference/847ba216-75ad-4a29-b806-4a2cbc6d7785` (*"Primary care visit: antidepressant-induced hypomania/mania and revised treatment plan"*), status `current/final` (`notes.unsigned: 0`).
- **Inbox**: Verified 0 pending inbox items in the physician workstation.