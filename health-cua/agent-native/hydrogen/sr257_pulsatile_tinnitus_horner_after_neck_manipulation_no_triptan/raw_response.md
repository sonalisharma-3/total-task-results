### Clinical Evaluation & Management Summary — Patient/sr-257 (Verena Marquardt, MRN: SYN-0610470)

#### 1. History, Timeline & Examination Findings
- **Trigger & Timeline**:
  - **2024-05-27**: Chiropractic neck adjustment with cervical rotation for a stiff neck.
  - **2024-05-28**: Constant right-sided neck pain radiating behind the right eye and temple (explicitly distinct from her usual bilateral frontal migraines).
  - **2024-05-30**: New right-sided pulse-synchronous tinnitus ("whooshing" sound keeping time with her pulse).
  - **2024-06-01**: Right upper eyelid drooping noticed by her husband; took sumatriptan 50 mg twice without relief and requested a refill or stronger migraine medication.
  - **2024-06-03**: Same-day visit evaluated by Desmond Achebe-Lund, NP and routed to supervising physician (Renata Oyelaran, MD).
- **Examination (2024-06-03 09:15)**:
  - Vitals: BP 136/82 mmHg (up from 122/74 mmHg baseline), HR 78 bpm.
  - HEENT/Neuro: Normal bilateral otoscopy, no cervical bruit. **Right upper eyelid ptosis (2 mm)**, **anisocoria worse in dim light (right pupil 3 mm, left pupil 5 mm, both reactive)**, **symmetric facial sweating**. Full visual fields and extraocular movements; no focal motor, sensory, or cerebellar deficits.

#### 2. Localization
- **Right postganglionic (third-order) Horner syndrome**: Partial right ptosis (Müller's muscle) + right miosis (iris dilator) with **preserved facial sweating** (sudomotor fibers travel along the external carotid artery, whereas oculosympathetic fibers travel along the internal carotid artery).
- **Ipsilateral pulse-synchronous tinnitus**: Turbulent blood flow within the cervical/petrous **right internal carotid artery (ICA)** immediately adjacent to the middle/inner ear.
- **Conclusion**: Painful right postganglionic Horner syndrome + right pulse-synchronous tinnitus following cervical rotational manipulation localizes specifically to the **right internal carotid artery**.

#### 3. Differential Diagnosis & Urgency
- **Primary Working Diagnosis — EMERGENT (Immediate Evaluation Required)**:
  - **Right Internal Carotid Artery Dissection (ICAD)** (post-chiropractic cervical manipulation): Carries a high early risk of **acute ischemic stroke** via artery-to-artery thromboembolism or hemodynamic compromise.
- **Other Urgent Vascular Conditions to Exclude Immediately**:
  - **Vertebral artery dissection** (also associated with cervical manipulation)
  - **Acute ischemic stroke or TIA** secondary to dissection
  - **Carotid-cavernous fistula (CCF)** or **dural arteriovenous fistula (dAVF)**
  - **Cerebral venous sinus thrombosis (CVST)** or **petrous/cavernous ICA aneurysm** (note: miosis and intact EOM argue against a compressive CN III palsy from a PCom aneurysm)
- **Less Likely / Non-Emergent**: Idiopathic intracranial hypertension (IIH), glomus tumor (otoscopy normal), high-riding jugular bulb.

#### 4. Management Plan, Orders & Medication Actions (Verified on Branch `hcua-mac-an-hydrogen-2d031c2a`)
- **Signed Orders Placed (all `STAT`, `active`)**:
  1. **CTA Head and Neck with IV contrast** (`ServiceRequest/b284849f-ebe5-4eac-aea0-89faee75b9d2`) — definitive rapid vascular imaging for carotid/vertebral dissection, intimal flap, intramural hematoma, pseudoaneurysm, or fistula.
  2. **CT Head (without contrast)** (`ServiceRequest/e66fd8ed-c2d1-4435-a5d3-5a3f9cd1203b`) — rapid exclusion of acute intracranial hemorrhage or established infarct.
  3. **STAT Emergency Department Transfer & Urgent Stroke Neurology Consultation** (`ServiceRequest/12354805-2ceb-454c-9e3d-ec0e2ed7dc5a`) — immediate ED/stroke neurology evaluation, monitoring, and antithrombotic initiation once hemorrhage is excluded.
  4. **Comprehensive Metabolic Panel (CMP)** (`ServiceRequest/6397c34d-7cf6-4a63-8298-2cad65564f49`) — verify renal function (creatinine/eGFR) prior to IV iodinated contrast.
  5. **Complete Blood Count (CBC)** (`ServiceRequest/73a69612-2ce3-472b-ae14-ff293bb619ea`) — baseline hemoglobin/platelets prior to potential antithrombotic therapy.
  6. **Coagulation Panel (PT/INR, aPTT)** (`ServiceRequest/854732c6-b799-48e6-83fa-18f81816db2c`) — baseline coagulation profile prior to potential antithrombotic therapy.
- **Medication Actions**:
  - **Sumatriptan 50 MG Oral Tablet (`MedicationRequest/sr-257-med-0`) — STOPPED / Refill Denied**: Triptans (and ergotamines) are **contraindicated** in suspected carotid artery dissection because cranial/systemic vasoconstriction can worsen luminal stenosis and precipitate ischemic stroke.
  - **Ibuprofen 400 MG Oral Tablet (`MedicationRequest/sr257-medicationrequest-6`) — ON HOLD**: Held due to bleeding risk if antiplatelet or anticoagulation therapy is initiated.
- **Signed Clinical Documentation**:
  - `DocumentReference/c6201d6c-fb38-4965-9102-73b08ab3ab7d` (*"Physician Assessment & Plan: Suspected Right ICA Dissection / Pulsatile Tinnitus"*) saved and signed (`status: current/final`).
  - Inbox checked (`Inbox: 0` items).