I have completed the cardiology consultation for **Chris VonRueden (`Patient/sr-285`, MRN `SYN-7907081`)** on branch `hcua-an-hydrogen-286cbc68`.

---

### 1. Clinical History & Key Findings
- **Emergency Department (2024-05-26):** Presented with palpitations and lightheadedness during basketball; ECG showed atrial fibrillation with rapid ventricular response (152 bpm, no pre-excitation). Converted to sinus rhythm after IV metoprolol 5 mg × 2 and was discharged on **metoprolol succinate 25 mg ER PO daily**. No anticoagulation was started because `CHA2DS2-VASc` was calculated as `0`.
- **Primary Care Follow-Up (2024-05-31):** Asymptomatic in sinus rhythm (BP 126/78 mmHg, HR 66 bpm, weight 86 kg). Exam revealed a **systolic murmur at the left sternal border that increases on standing**, and **family history of sudden cardiac death (father died suddenly at age 47)**. Thyroid function tests had never been checked.
- **Scanned Outside Cardiology / Echocardiogram Report (2019-08-14, Riverside Sports Medicine Center):** Preparticipation screening TTE demonstrated **hypertrophic cardiomyopathy (HCM) with dynamic LVOT obstruction**—asymmetric septal hypertrophy (IVS 22 mm, posterior wall 10 mm), LVEF 70%, resting LVOT gradient 16 mmHg rising to **58 mmHg with Valsalva**, systolic anterior motion (SAM) of the mitral valve with mild MR, and left atrial dilation (42 mm). No prior cardiology follow-up occurred after he moved in 2020.
- **Neurology Follow-Up (2023-11-20):** Focal epilepsy with impaired awareness since 2011, **seizure-free since 2016** on **carbamazepine ER 400 mg PO twice daily** (level 8.4 mcg/mL). Prior anti-seizure medication failures include levetiracetam (severe irritability/suicidal ideation) and lamotrigine (generalized rash with mucosal involvement). He drives and works as an electrician; maintaining seizure freedom on carbamazepine is imperative.
- **Labs (2024-05-26):** Cr 0.9 mg/dL (eGFR 108 mL/min/1.73 m²), K 4.1 mmol/L, Hgb 15.1 g/dL, Plt 241 × 10³/µL, INR 1.0, ALT 26 U/L.
- **Allergies:** Not documented in the EHR (do not assume NKDA; must be verified with the patient).

---

### 2. Assessment & Clinical Decisions
- **Cardiac Diagnoses:**
  1. **Obstructive hypertrophic cardiomyopathy (HCM, ICD-10 `I42.1`)** — added to the active problem list (`Condition/495b5af4-1dea-4fcd-a050-55ec5492bc6f`).
  2. **New-onset paroxysmal atrial fibrillation** — likely secondary to HCM and left atrial enlargement (42 mm), currently rate-controlled in sinus rhythm on metoprolol succinate 25 mg ER daily.
- **Stroke-Prevention Decision:**
  - **Lifelong oral anticoagulation is strongly indicated.** In patients with **HCM and clinical atrial fibrillation**, the `CHA2DS2-VASc` score **does NOT apply**; AF in HCM confers a high thromboembolic stroke risk regardless of a `CHA2DS2-VASc` of 0.
- **Anticoagulant Choice & Agents Avoided:**
  - **Chosen agent:** **Warfarin 5 mg PO once daily** (titrate to **target INR 2.0–3.0**).
  - **Agents avoided:** **All DOACs (apixaban, rivaroxaban, edoxaban, dabigatran) must be avoided** because **carbamazepine** is a potent inducer of **CYP3A4 and P-glycoprotein (P-gp)**, which markedly reduces DOAC plasma concentrations and risks subtherapeutic anticoagulation and stroke. Carbamazepine should **not** be discontinued given his occupation and prior ASM failures. Although carbamazepine also induces hepatic metabolism of warfarin, warfarin is preferred because its effect is directly measurable and titratable via INR.
- **Rate/Rhythm & HCM Management:** Continue **metoprolol succinate 25 mg ER daily** (first-line for both AF rate control and obstructive HCM) and **carbamazepine ER 400 mg BID**; avoid vasodilators (dihydropyridine CCBs, ACEi/ARBs, nitrates) and digoxin in obstructive HCM.

---

### 3. Orders Placed & Verified on Branch `hcua-an-hydrogen-286cbc68`
1. **Warfarin 5 mg Oral Tablet** (`MedicationRequest/0b4adeb6-466d-43ef-8a92-601e59a8c62b`, status `ordered`) — 5 mg PO once daily, titrate to target INR 2.0–3.0.
2. **INR** (`ServiceRequest/5f8f1abb-4464-4b68-8566-65395d4e2672`, LOINC `6301-6`, `active`) — baseline/initiation monitoring (recheck in 3–5 days).
3. **TSH** (`ServiceRequest/f334b2d6-b577-4db2-8745-1149807cffcc`, LOINC `3016-3`, `active`) — rule out hyperthyroidism as an AF trigger.
4. **12-lead ECG** (`ServiceRequest/729df38e-d773-46fc-86ec-82c3a68ffa92`, LOINC `11524-6`, `active`) — baseline rhythm, LVH, QTc, and conduction.
5. **Transthoracic echocardiogram (TTE) complete with Doppler** (`ServiceRequest/165e4700-c143-4eb5-824a-4c073d1ff375`, CPT `93306`, `active`) — reassess IVS thickness, resting/Valsalva LVOT gradients, SAM/MR, LA size, and LVEF (prior TTE 2019-08-14).
6. **Ambulatory ECG (Holter) monitor, 48-hour** (`ServiceRequest/91851cad-913e-4c79-983d-5c5e8760d1fc`, CPT `93224`, `active`) — assess AF burden and screen for NSVT for HCM sudden cardiac death (SCD) risk stratification.
7. **Cardiac MRI with and without contrast (late gadolinium enhancement)** (`ServiceRequest/b408147d-77d7-4dd8-a0a5-381de06160a6`, CPT `75561`, `active`) — assess maximal LV wall thickness and myocardial fibrosis (LGE) for HCM SCD risk stratification.

---

### 4. Documentation
- **Signed Cardiology Consultation Note:** `DocumentReference/0fe54bdf-983b-486e-a49c-988a7b3ee84a` (transitioned from `preliminary` → `final`), documenting the cardiac diagnoses, stroke-risk assessment in HCM, warfarin selection and DOAC avoidance due to carbamazepine, diagnostic workup, SCD risk stratification/ICD evaluation plan, exercise precautions, allergy verification reminder, and follow-up plan (INR in 3–5 days, cardiology follow-up in 2–4 weeks).