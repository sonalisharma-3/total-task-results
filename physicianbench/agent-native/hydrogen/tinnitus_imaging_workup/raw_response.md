# Otolaryngology E-Consult / Clinical Assessment & Management Plan

**Date of Evaluation:** 2023-12-25T08:00:00+00:00  
**Consulting Physician:** Dr. Nora Vance, MD (Otolaryngology, Practitioner ID: `dr-nora-vance`)  
**Patient:** `MRN7757736272` (67-year-old male, DOB: 1956-03-01)  
**Referring Question:** Primary care referral for tinnitus symptoms significantly worsened over the past 4 weeks; guidance requested on appropriate diagnostic workup and imaging prior to specialist evaluation.

---

## 1. Review of Clinical History & Tinnitus Presentation

### Tinnitus Characteristics
- **Onset & Course:** Longstanding high-frequency buzzing tinnitus that began following a COVID-19 infection on **10/20/2022** (patient has had three documented COVID-19 infections: `01/01/2022`, `10/20/2022`, and `08/02/2023`). Over the **past 4 weeks**, the tinnitus has significantly intensified into a continuous, distracting, intense noise, coinciding with 6 weeks of full-time work and international travel (Brazil).
- **Laterality:** Bilateral, **asymmetric (Left > Right)**.
- **Associated Otologic & Vestibular Symptoms:**
  - **Sensorineural Hearing Loss (SNHL):** Prior audiogram on **04/20/2023** demonstrated **bilateral mild-to-moderately severe high-frequency SNHL** (`H90.3`). Hearing aids were offered and deferred at that time.
  - **Dizziness / Near-Syncope:** One week of dizziness, lightheadedness, and nausea following international travel, culminating in an abrupt near-syncope episode on **12/19/2023** (evaluated in an outside ED `12/14–12/20/2023`) and a recurrent episode of severe dizziness with near-inability to stand on **12/20–12/21/2023**. He had restarted **bupropion 150 mg daily** prior to these episodes (since discontinued). He also reports subjective reduced cognitive sharpness and feeling "near dizzy."

### Relevant Medical & Neurologic History
- **Persistent Atrial Fibrillation (`I48.19`):** Progressed from paroxysmal AF; planned catheter ablation (`08/20/2023`) was postponed due to COVID-19. Currently taking **aspirin 81 mg daily only**, having previously discontinued direct oral anticoagulants (apixaban and rivaroxaban) due to lightheadedness and stopped rosuvastatin 5 mg.
- **Cerebrovascular Disease:** Multiple chronic lacunar infarcts (`I63.81`) and chronic small vessel ischemic disease (`I67.9`), including chronic cerebellar lacunar infarcts.
- **Other Neurologic Conditions:** Mild cognitive impairment (`G31.84`, neuropsychological testing `04/26/2023`), essential tremor (`G25.0`, R > L, positive family history), history of fourth (trochlear) nerve palsy (`H49.10`) and diplopia (`H53.2`, 2009), essential hypertension (`I10`), labile blood pressure (`R09.89`).
- **Surgical / Implant History:** Bilateral total hip and total knee arthroplasties (`Z96.641`, `Z96.642`, `Z96.651`, `Z96.652`).
- **Allergies:** Oxycodone (nausea/vomiting); all opioid analgesics (intolerance). No documented contrast allergy.

### Prior Imaging & Diagnostic Studies
- **Brain MRI without contrast (`04/14/2022`):** Mild global parenchymal volume loss, minimal chronic small vessel ischemic white matter hyperintensities, chronic lacunar infarcts in both cerebellar hemispheres, and **diminished vertebrobasilar flow voids** (MRA/CTA head/neck recommended); no microhemorrhages.
- **Brain MRI without contrast (`12/19/2023`):** No acute hemorrhage, acute infarct, mass effect, or midline shift; mild cortical atrophy; scattered periventricular T2/FLAIR hyperintensities consistent with chronic small vessel ischemic disease; age-related basal ganglia calcifications; old left cerebellar lacunar infarct.
- **CTA Head/Neck with CT Brain Perfusion (`12/19/2023`):** No aneurysm, dissection, large vessel occlusion, or significant carotid/vertebral stenosis; minimal bilateral cavernous ICA atherosclerosis; bilateral fetal-origin PCAs; **diminutive basilar artery variant**; no core infarct or reversible ischemia on perfusion.
- **Transthoracic Echocardiogram (`12/20/2023`):** Normal LV size/wall thickness, LVEF 55–60% (biplane 58%), no LV thrombus, PASP 22 mmHg, aortic valve sclerosis with trace regurgitation.

---

## 2. Evaluation of Need for Additional Imaging

### Did Prior Imaging Adequately Assess for Retrocochlear Pathology?
- **No.** Neither the `04/14/2022` nor the `12/19/2023` **non-contrast Brain MRI** (standard stroke/brain protocol) nor the `12/19/2023` **CTA Head/Neck** adequately evaluates for retrocochlear pathology.
- Standard non-contrast brain MRI uses thicker slices (typically 4–5 mm) without IV gadolinium or dedicated thin-section cisternographic sequences, which has low sensitivity for small intracanalicular **vestibular schwannomas (acoustic neuromas)**, cerebellopontine angle (CPA) meningiomas, or other CN VIII/IAC lesions.

### Patient-Specific Risk Factors & Indications
1. **Asymmetric Tinnitus (Left > Right):** Meets AAO-HNS Clinical Practice Guideline criteria for dedicated retrocochlear imaging.
2. **Acute-on-Chronic Worsening:** Significant intensification over the past 4 weeks despite a previously stable post-COVID baseline.
3. **Associated Vestibular & Audiologic Symptoms:** Episodic severe dizziness/imbalance and known bilateral high-frequency SNHL (prior audiogram from `04/20/2023` is 8 months old and predates the recent worsening).
4. **Contrast & Renal Safety:** Normal renal function (**Cr 0.9 mg/dL, eGFR 84 mL/min/1.73 m²** on `12/20/2023`) and no documented contrast allergy; IV gadolinium is safe.
5. **MRI Hardware Safety:** Bilateral hip/knee arthroplasties are present, and the patient safely completed prior Brain MRIs on `04/14/2022` and `12/19/2023`; routine implant safety screening will be verified at scheduling.

### Recommended Imaging
- **MRI Brain and Internal Auditory Canals (IACs) WITH and WITHOUT IV gadolinium contrast**, using a **dedicated IAC/CPA skull-base protocol** (thin-section ≤1–3 mm axial and coronal T1-weighted post-contrast sequences through the IACs/CPAs + high-resolution 3D T2-weighted cisternographic sequence such as FIESTA/CISS/SPACE).

---

## 3. Management Plan & Actions Executed in the EHR

### Orders & Referrals Placed
1. **Diagnostic Imaging (`ServiceRequest/0ece8a26-d8b4-4cff-b808-1509a70c4c0b`):**
   - **Order:** `MR Brain` (`LOINC 24590-2`, routine) with explicit protocol instructions for **dedicated MRI Brain and IACs WITH and WITHOUT IV contrast (thin-section IAC/CPA + 3D T2 FIESTA/CISS)** to evaluate for retrocochlear pathology (vestibular schwannoma / CPA lesion).
2. **Audiology Referral (`ServiceRequest/64d54e6c-c738-40e0-bf25-07b552015842`):**
   - **Order:** Referral to Audiology for **Comprehensive Audiologic Evaluation** (pure-tone air/bone conduction, speech reception thresholds, word recognition scores [WRS], and tympanometry) prior to specialist evaluation to assess for asymmetric SNHL or interval threshold shift since `04/20/2023` and reassess hearing aid candidacy.
3. **Specialist Referral (`ServiceRequest/a15d0c17-62a5-45a1-bd46-d738e2b0c04a`):**
   - **Order:** Referral to **Otolaryngology / Neurotology & Specialized Tinnitus Program** for specialist evaluation, review of the dedicated MRI IACs and updated audiogram, and multidisciplinary tinnitus management (hearing amplification/sound therapy, tinnitus retraining therapy [TRT], cognitive behavioral therapy [CBT]).

### Guidance to Referring Physician
- **Aspirin 81 mg Daily:** Low-dose aspirin (81 mg/day) is **not** typically ototoxic (unlike high-dose salicylates) and is unlikely to be driving his tinnitus worsening. Given his persistent AF (currently off DOACs) and history of cerebellar lacunar infarcts, **do not discontinue aspirin 81 mg** for tinnitus; continue pending Cardiology/EP and Neurology optimization of stroke prophylaxis.
- **Bupropion:** Discontinuation was appropriate, as bupropion can exacerbate both tinnitus and dizziness/lightheadedness.
- **Dizziness / Near-Syncope:** Likely multifactorial (post-travel fatigue, bupropion, persistent AF off anticoagulation, chronic cerebellar lacunes, diminutive basilar artery) rather than caused directly by tinnitus.
- **Conservative Tinnitus Management:** Recommend sound enrichment/masking (especially in quiet environments and at bedtime), sleep hygiene, stress reduction, and hearing protection from loud noise.

### EHR Documentation Completed
- **Signed Consult Note:** `DocumentReference/8a81cb2d-8431-47d5-ae15-42ea1bc1e204` (*Otolaryngology E-Consult: Tinnitus Evaluation & Imaging Assessment*, status: `current/final`).