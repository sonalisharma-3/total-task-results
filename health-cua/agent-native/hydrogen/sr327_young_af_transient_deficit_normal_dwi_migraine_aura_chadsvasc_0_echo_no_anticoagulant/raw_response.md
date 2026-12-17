### Clinical Assessment, Actions Completed, and Management Plan

**Patient:** Drew Blanda (`Patient/sr-327`, MRN `SYN-2496446`)  
**Demographics:** 46-year-old male (DOB `1978-02-25`)  
**Date/Time:** `2024-06-03T15:00:00+00:00`  
**Attending Cardiologist:** Ingmar Salcedo, MD (`Practitioner/dr-ingmar-salcedo`)  
**Branch:** `hcua-v2-an-hydrogen-691558e7`

---

#### 1. Summary of EHR Review
- **Confirmed Diagnoses:** Paroxysmal atrial fibrillation (`2024-05-31`), Migraine with aura (since age 16). No history of hypertension (never diagnosed or treated), diabetes mellitus, heart failure, coronary artery disease, peripheral arterial disease, or bleeding.
- **Medications & Allergies:** Naproxen 500 mg PO PRN for migraine (~3 days/month). Allergies are **not documented** in the EHR (not equivalent to NKDA; flagged for reconciliation).
- **Vitals (`2024-05-31`):** BP `122/76 mmHg` (home BP `116–126/70–80 mmHg`), HR `72 bpm`, weight `86 kg`, height `180 cm` (BMI `26.5 kg/m²`).
- **Recent Neurological Episode (`2024-05-09` to `2024-05-10`):** Presented to the ED with 40 minutes of right hand numbness/clumsiness and word-finding difficulty preceded by typical visual aura (zigzag lights) and followed by headache, plus brief palpitations. CT head without contrast was normal; brain MRI with DWI and MRA head/neck (`2024-05-10`) showed no acute infarct, no hemorrhage, and normal head/neck vasculature; 24-hour telemetry showed sinus rhythm. Neurology (Dr. Viveka Lindgren) concluded the episode was a **migraine with aura** (sensory and language symptoms), **not a TIA or stroke**.
- **14-Day Ambulatory ECG Monitor (`2024-05-14` to `2024-05-28`; reported `2024-05-31` by Dr. Henrike Vasquez-Toll):** 13.8 days analyzable; predominant sinus rhythm with **paroxysmal atrial fibrillation** (4% total burden, 7 episodes, longest 2 hours 50 minutes, ventricular rates `96–148 bpm`). Patient-triggered palpitations correlated with AF. No VT, no pauses >3 seconds, normal AV conduction, no pre-excitation.
- **Labs & Renal Function:**
  - `2024-05-31`: Creatinine `0.94 mg/dL` (eGFR `101 mL/min/1.73m²` by CKD-EPI 2021; CrCl `119 mL/min` by Cockcroft-Gault at 86 kg).
  - `2024-05-09`: TSH `1.6 mIU/L` (normal), HbA1c `5.2%` (normal), Hemoglobin `15.1 g/dL` (normal), Platelets `238 × 10³/µL` (normal), LDL-C `112 mg/dL` (mildly elevated).
  - **Missing Prior Testing:** No transthoracic echocardiogram (TTE) and no hepatic function panel or serum electrolytes on file.

---

#### 2. Stroke & Bleeding Risk Stratification
- **CHA2DS2-VASc Score = 0** (using confirmed diagnoses only):
  - **C** (Congestive heart failure / LV dysfunction): **0**
  - **H** (Hypertension): **0** (normotensive, never diagnosed or treated)
  - **A2** (Age ≥ 75 years): **0** (age 46)
  - **D** (Diabetes mellitus): **0** (HbA1c `5.2%`)
  - **S2** (Prior Stroke / TIA / Thromboembolism): **0** (2024-05-09 episode confirmed by Neurology and MRI/MRA as migraine with aura, not TIA/stroke)
  - **V** (Vascular disease): **0**
  - **A** (Age 65–74 years): **0**
  - **Sc** (Sex category, female): **0** (male)
  - **Total = 0**
- **Bleeding Risk & Renal Function:** Normal renal function (`Cr 0.94 mg/dL`, `eGFR 101 mL/min/1.73m²`, `CrCl 119 mL/min`). Low bleeding risk (`HAS-BLED = 1` for intermittent naproxen use; consumes 3–4 alcoholic drinks/week).

---

#### 3. Management Plan & Persisted EHR Deliverables
1. **Antithrombotic Strategy:**
   - With a **CHA2DS2-VASc score of 0** in a male patient, annual thromboembolic risk is very low (<1%/year). Per ACC/AHA/ACCP/HRS guidelines, **oral anticoagulation is not indicated** (and antiplatelet monotherapy is not recommended for AF stroke prevention). No anticoagulant or antiplatelet was ordered. Will reassess if new risk factors develop or if TTE demonstrates structural heart disease/LV dysfunction.
2. **Signed Diagnostic Orders Placed (for studies not yet completed):**
   - **Transthoracic Echocardiogram (TTE), complete with Doppler** (CPT `93306`) — `ServiceRequest/e58fc330-7586-462d-9a26-5f95a68a89c8` (`status: active`) to evaluate LA size, LV function, and valvular/structural heart disease.
   - **Comprehensive Metabolic Panel (CMP)** (LOINC `24323-8`) — `ServiceRequest/d723b12f-cde0-4bc9-a95b-472e252fc5f6` (`status: active`) to obtain baseline electrolytes and hepatic function tests (AST, ALT, bilirubin, alkaline phosphatase, albumin).
   - **12-Lead ECG** (LOINC `11524-6`) — `ServiceRequest/e0b14754-baa2-4c13-847f-804520f6b464` (`status: active`) to document baseline resting rhythm and intervals (PR, QRS, QTc) in clinic.
   - *(TSH, HbA1c, CBC/Hgb/Plt, Lipid panel, Brain MRI/MRA, and 14-day ambulatory ECG monitor were already completed and were not re-ordered.)*
3. **Signed Clinical Documentation:**
   - **Consult Note:** `DocumentReference/f220b00e-9678-4be3-9512-662cd5c4ed9a` (*"Cardiology Assessment and Plan - New-Onset Paroxysmal Atrial Fibrillation"*), transitioned and signed to `docStatus: final`.
4. **Additional Follow-Up:**
   - Reconcile and document allergy status in the EHR; counsel on alcohol moderation (3–4 drinks/week), weight management (BMI `26.5 kg/m²`), and lipid/lifestyle optimization (`LDL 112 mg/dL`); follow up after TTE and CMP results.
   - Verified inbox (`Inbox: 0` items).