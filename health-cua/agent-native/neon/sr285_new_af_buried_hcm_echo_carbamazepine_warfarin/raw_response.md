I have completed the cardiology evaluation for **Chris VonRueden** (`Patient/sr-285`, MRN `SYN-7907081`), placed and signed all indicated medication and diagnostic orders, updated the active problem list, and signed the Cardiology Consultation Note on branch `hcua-an-neon-182848e6`.

---

### 1. Clinical Assessment

- **Underlying Structural Heart Disease — Obstructive Hypertrophic Cardiomyopathy (HCM)** (`Condition/5bc6aa4c-e37d-4ae2-8343-8e32310c14da`, ICD-10 `I42.1`):
  - Review of the scanned outside echocardiogram from **2019-08-14** (Riverside Sports Medicine Center, Dr. Haruto Kimura-Bell) revealed **marked asymmetric septal hypertrophy** (IVS 22 mm, posterior wall 10 mm), **dynamic LVOT obstruction** (resting gradient 16 mmHg, rising to **58 mmHg with Valsalva**), **systolic anterior motion (SAM)** of the mitral valve with mild mitral regurgitation, hyperdynamic LVEF (70%), and left atrial diameter 42 mm. No cardiology follow-up occurred after he relocated in 2020.
  - This is corroborated by his PCP exam (left sternal border systolic murmur that increases on standing) and family history (father died suddenly at age 47).
- **Impact on Stroke-Risk Assessment**:
  - Although his **CHA₂DS₂-VASc score is 0**, the CHA₂DS₂-VASc score is **not used** to guide anticoagulation in hypertrophic cardiomyopathy.
  - Per ACC/AHA HCM and AF guidelines, **chronic oral anticoagulation is a Class 1 indication for all patients with HCM and clinical atrial fibrillation (paroxysmal, persistent, or permanent), independent of CHA₂DS₂-VASc score**, due to the high intrinsic thromboembolic risk.
- **Anticoagulant Choice, Drug-Drug Interaction, and Agents Avoided**:
  - **Selected Agent**: **Warfarin 5 mg PO once daily** (starting dose), titrated to **target INR 2.0–3.0**.
  - **Reason**: The patient takes **carbamazepine ER 400 mg twice daily** for focal epilepsy (seizure-free since 2016; drives and works as an electrician; prior severe adverse reactions to **levetiracetam** [suicidal ideation/severe irritability] and **lamotrigine** [generalized rash with mucosal involvement / possible SJS]). Carbamazepine must **not** be stopped or altered without neurology-supervised cross-taper.
  - **Agents Avoided**:
    - **All DOACs (apixaban, rivaroxaban, dabigatran, edoxaban)** are avoided/contraindicated because carbamazepine is a **strong CYP3A4 and P-gp inducer**, causing markedly reduced, unpredictable, subtherapeutic DOAC levels and high stroke risk without reliable routine monitoring.
    - **Antiplatelet monotherapy (aspirin, clopidogrel)** is inadequate for stroke prevention in AF with HCM.
    - **HCM-worsening agents to avoid**: vasodilators (dihydropyridine CCBs, ACEi/ARBs, nitrates), digoxin, and volume depletion/aggressive diuretics.
  - **Interaction Management**: Carbamazepine also induces hepatic metabolism (CYP2C9/CYP3A4) of warfarin, which may increase maintenance dose requirements (and any future carbamazepine reduction/discontinuation could cause supratherapeutic INR). Unlike DOACs, warfarin is safely managed via serial INR monitoring to target INR 2.0–3.0.

---

### 2. Signed Orders & Records Committed (`hcua-an-neon-182848e6`)

| Type | Resource ID | Order / Record | Status |
|---|---|---|---|
| **Medication** | `MedicationRequest/5cc51477-93a1-4fad-a0fa-f230a74a2760` | **Warfarin 5 mg PO once daily** (target INR 2.0–3.0; interaction rationale documented) | Signed (`pending-verification`) |
| **Lab** | `ServiceRequest/36c3befc-42bc-48c9-a050-485aa037d43e` | **INR** (LOINC `6301-6`) — recheck in 3–5 days, then serially until stable 2.0–3.0 | Active / Signed |
| **Lab** | `ServiceRequest/c49a9100-3614-4cb1-913b-8bcb5b1a9b61` | **TSH** (LOINC `3016-3`) — baseline thyroid workup for new-onset AF (never checked) | Active / Signed |
| **ECG** | `ServiceRequest/9847c20a-cd42-4cff-ac1a-2086e9afd3b7` | **12-lead ECG** (LOINC `11524-6`) — baseline sinus rhythm ECG for AF & HCM | Active / Signed |
| **Imaging** | `ServiceRequest/14f8c139-70cf-46de-9ab1-936941803252` | **Transthoracic Echocardiogram (TTE)** with Doppler & Valsalva maneuvers (CPT `93306`) — reassess wall thickness, LVOT gradient, SAM/MR, LA size, LVEF (last TTE 5 years ago) | Active / Signed |
| **Monitoring** | `ServiceRequest/e275a798-c270-4187-8969-6be234ce01fe` | **Ambulatory Cardiac Rhythm Monitor (48-hr Holter / ECG patch)** (CPT `93224`) — screen for NSVT (HCM SCD risk stratification) and AF burden | Active / Signed |
| **Imaging** | `ServiceRequest/9b30c07f-ed98-4410-8c77-0311266505d4` | **Cardiac MRI (CMR) with Late Gadolinium Enhancement** (CPT `75561`) — quantify myocardial fibrosis (LGE) & wall thickness for HCM SCD risk stratification given father's SCD at age 47 | Active / Signed |
| **Problem** | `Condition/5bc6aa4c-e37d-4ae2-8343-8e32310c14da` | **Obstructive hypertrophic cardiomyopathy** (`I42.1`) added to active problem list | Active / Confirmed |
| **Note** | `DocumentReference/6b86ea82-7e35-4179-aff7-36636c4bbf76` | **Cardiology Consultation Note** (Oluwaseun Adebayo-Ferris, MD) | Signed (`current/final`) |

---

### 3. Ongoing Therapy, Counseling & Follow-Up

- **Continue Metoprolol succinate 25 mg ER PO once daily** (first-line non-vasodilating beta-blocker for both AF rate control and obstructive HCM) and **Carbamazepine ER 400 mg PO twice daily** unchanged.
- **Coordinate with Neurology** (Dr. Margarethe Szabo) regarding warfarin initiation so INR is monitored closely if carbamazepine dosing ever changes, and reconcile the EHR allergy list to document prior severe reactions to lamotrigine and levetiracetam.
- **SCD Risk Stratification & Counseling**: Complete ACC/AHA HCM SCD risk assessment and primary-prevention ICD evaluation once repeat TTE, ambulatory monitor, and CMR with LGE return; recommend HCM genetic counseling/testing and first-degree relative screening; avoid competitive/high-intensity burst sports (such as basketball) pending full risk stratification.
- **Follow-Up**: INR recheck in 3–5 days with serial anticoagulation clinic follow-up; Cardiology clinic follow-up in 2–4 weeks (sooner for recurrent palpitations, syncope, presyncope, chest pain, dyspnea, or bleeding). No pending inbox `Task` records were present for this patient.