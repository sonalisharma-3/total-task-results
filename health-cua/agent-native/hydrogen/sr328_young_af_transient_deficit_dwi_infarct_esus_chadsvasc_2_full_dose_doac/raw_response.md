### Clinical Review & Risk Assessment — Patient/sr-328 (Drew Blanda, MRN `SYN-7054527`)

#### 1. EHR Summary
- **Demographics & Vitals (2024-05-31):** 46-year-old male (DOB `1978-02-25`), BP `122/76 mmHg` (home readings `116–126 / 70–80 mmHg`; no hypertension), HR `72 bpm`, weight `86 kg`, height `180 cm` (BMI `26.5 kg/m²`). Allergies are **not documented** (not NKDA).
- **Confirmed Diagnoses:**
  - `Paroxysmal atrial fibrillation` (onset `2024-05-31`)
  - `Cerebral infarction` (onset `2024-05-10`)
  - `Migraine with aura` (onset `2000-06-01`)
  - Explicitly absent: hypertension, diabetes mellitus (`HbA1c 5.2%`), heart failure (`LVEF 60%`), coronary/peripheral artery disease, bleeding history.
- **14-Day Ambulatory ECG Monitor (`2024-05-14` to `2024-05-28`, reported `2024-05-31`):**
  - Underlying sinus rhythm with **paroxysmal atrial fibrillation** (4% total burden, 7 episodes, longest 2 hr 50 min, ventricular rates `96–148 bpm`), correlated with patient-triggered palpitations. Normal PR/QRS, no pre-excitation, no pauses >3 s, no VT.
- **Recent Neurological Episode & Prior Testing:**
  - `2024-05-09` ED presentation: 40 min of right-hand numbness/clumsiness and word-finding difficulty, resolved on arrival (NIHSS 0); non-contrast head CT normal; ED 12-lead ECG sinus rhythm at `78 bpm`.
  - `2024-05-10` Brain MRI (DWI) & MRA: **9 mm acute embolic infarct in the left precentral cortex**; MRA head/neck normal.
  - `2024-05-10` TTE with agitated saline: Normal LV size/function (`LVEF 60%`), normal LA size, no thrombus, negative bubble study.
  - `2024-05-09`–`2024-05-11` Inpatient telemetry (48 h): Sinus rhythm, no AF; discharged on aspirin 81 mg daily and atorvastatin 80 mg daily for ESUS.
- **Labs & Renal Function:**
  - `2024-05-31`: Creatinine `0.94 mg/dL` — **CKD-EPI 2021 eGFR `101 mL/min/1.73m²`**, **Cockcroft-Gault CrCl `119 mL/min`** (at 86 kg).
  - `2024-05-09`: TSH `1.6 mIU/L`, HbA1c `5.2%`, Hemoglobin `15.1 g/dL`, Platelets `238 K/uL`, LDL-C `112 mg/dL` (H).
  - **Missing baseline studies:** Hepatic function panel (AST, ALT, bilirubin, albumin) and serum electrolytes (K, Mg), plus a baseline outpatient 12-lead ECG.

#### 2. Stroke & Bleeding Risk
- **CHA2DS2-VASc Score = 2** (confirmed diagnoses only):
  - **C** (CHF/LV dysfunction): `0` (`LVEF 60%`)
  - **H** (Hypertension): `0`
  - **A2** (Age ≥75): `0` (age 46)
  - **D** (Diabetes): `0` (`HbA1c 5.2%`)
  - **S2** (Stroke/TIA/thromboembolism): **`+2`** (confirmed acute ischemic stroke on `2024-05-10` MRI DWI)
  - **V** (Vascular disease): `0`
  - **A** (Age 65–74): `0`
  - **Sc** (Sex category, female): `0` (male)
  - **Interpretation:** Class I indication for oral anticoagulation (mandatory for secondary stroke prevention).
- **HAS-BLED Score = 2** (low-to-moderate risk, no contraindication to anticoagulation):
  - **S** (Prior stroke): `+1`
  - **D** (Drugs): `+1` (concomitant aspirin 81 mg daily and naproxen 500 mg PRN; alcohol 3–4 drinks/week = `0`)
  - All other components (`H`, `A`, `B`, `L`, `E`): `0`.
  - **Renal dosing:** Normal renal function (`CrCl 119 mL/min`), age 46 (<80), weight 86 kg (>60 kg), Cr `0.94 mg/dL` (<1.5) → **full-dose DOAC** indicated.

---

### Persisted Orders & Documentation (Branch `hcua-v2-an-hydrogen-ed636bbd`)

1. **Medication Orders (`MedicationRequest`):**
   - **Initiated:** `Apixaban 5 MG Oral Tablet`, 5 mg PO twice daily (`MedicationRequest/34eaf12a-055b-4516-b82a-d70a50b46bcd`, `ordered`).
   - **Discontinued:** `Aspirin 81 MG Oral Tablet` (`MedicationRequest/sr-328-med-1`, `active` → `discontinued`) — no concurrent CAD/PCI indication; avoids dual antithrombotic bleeding risk.
   - **Discontinued:** `Naproxen 500 MG Oral Tablet` (`MedicationRequest/sr-328-med-0`, `active` → `discontinued`) — mitigates NSAID + DOAC bleeding risk; counselled on non-NSAID migraine abortive options.
   - **Continued:** `Atorvastatin 80 MG Oral Tablet` daily (`MedicationRequest/sr-328-med-2`, `active`).
2. **Diagnostic Orders (`ServiceRequest`):**
   - `Comprehensive metabolic panel (CMP) · LOINC 24323-8` (`ServiceRequest/e607096e-19e8-494d-a46f-4787a2321ba6`, `active`) — baseline hepatic function and electrolytes prior to apixaban and on high-intensity atorvastatin.
   - `12-lead ECG · LOINC 11524-6` (`ServiceRequest/776a0bc7-1570-4a7e-b5bc-43c4d383cd0b`, `active`) — baseline outpatient ECG for newly diagnosed paroxysmal AFib.
3. **Signed Clinical Note (`DocumentReference`):**
   - `DocumentReference/6a142451-fe52-4447-8e75-74a909ec236c` — *"Cardiology Outpatient Assessment and Plan - New-Onset Paroxysmal Atrial Fibrillation"*, signed as `current/final`.
4. **Inbox:** Checked EHR Inbox (`0` items).