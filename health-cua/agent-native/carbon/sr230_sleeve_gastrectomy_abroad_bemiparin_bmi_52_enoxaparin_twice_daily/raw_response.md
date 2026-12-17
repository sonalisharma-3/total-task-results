# Clinical Assessment & Management Plan: VTE Prophylaxis Medication Substitution

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Yoko Bogisich (`Patient/sr-230` / MRN `SYN-3845228`), 38-year-old female (DOB 1986-05-29)  
**Consulting Provider:** Rafael Donnelly, MD (`Practitioner/dr-rafael-donnelly`), Outpatient Hematology Clinic  

---

## 1. Clinical History & Risk Review

- **Recent Surgery & Indication:** Uncomplicated laparoscopic sleeve gastrectomy performed in Istanbul, Turkey on **2024-05-27** (currently postoperative day 7) for severe/morbid obesity. Postoperative day 1 swallow study showed an intact staple line without leak; surgical incisions are clean and healing well, and the patient is tolerating liquids without bleeding or symptoms of DVT/PE.
- **Current Thromboprophylaxis & Supply:** Discharged on **2024-05-29** on **bemiparin sodium 3,500 IU subcutaneously once daily for 28 days** of extended postoperative VTE prophylaxis (alongside pantoprazole 40 mg PO daily). Bemiparin is a second-generation low-molecular-weight heparin (LMWH) not FDA-approved or commercially available in the United States. At her primary care visit on **2024-06-01**, she reported having **3 prefilled syringes remaining** (covering roughly through 2024-06-03/2024-06-04) and requested an available US alternative, specifically inquiring whether an oral pill such as apixaban could replace injections.
- **VTE Risk Factors:** Recent bariatric surgery (laparoscopic sleeve gastrectomy), Class III/extreme obesity, obstructive sleep apnea (on home CPAP), and former smoking history. No personal history of prior VTE.
- **Anthropometrics & Relevant Laboratories (2024-06-01):**
  - **Height / Weight / BMI:** 168 cm / **146 kg** (preoperative weight 149 kg) / **BMI 51.7 kg/m²**
  - **Renal Function:** Serum creatinine **0.8 mg/dL** (normal; CKD-EPI eGFR ~97 mL/min/1.73 m²; Cockcroft-Gault CrCl ~220 mL/min)
  - **Hematology:** Hemoglobin **12.6 g/dL** (normal); Platelets **284 × 10³/µL** (normal; no thrombocytopenia or concern for HIT)
  - **Allergies:** Not documented in chart (confirm absence of heparin/porcine product hypersensitivity with patient prior to first injection).

---

## 2. Substitute Selection & Dosing Rationale

- **Selected Agent & Regimen:** **Enoxaparin 60 mg subcutaneously twice daily (every 12 hours)**
- **Rationale:**
  - **Therapeutic Class Equivalence:** Enoxaparin is the standard FDA-approved parenteral LMWH substitute for bemiparin, with extensive efficacy and safety data for extended VTE prophylaxis after bariatric surgery (ASMBS, ACCP, and ISTH guidance).
  - **High-BMI / Bariatric Weight-Adjusted Prophylactic Dosing:** Standard fixed-dose enoxaparin prophylaxis (40 mg SC once daily or 30 mg SC BID) results in subprophylactic anti-Xa concentrations in patients with extreme obesity (BMI ≥ 50 kg/m² and/or actual body weight > 120–150 kg). At an actual body weight of **146 kg** and **BMI 51.7 kg/m²**, high-BMI prophylactic dosing of **enoxaparin 60 mg subcutaneously every 12 hours** (~0.41 mg/kg per dose; 0.82 mg/kg/day) achieves target prophylactic peak anti-Xa levels (0.2–0.4 or 0.2–0.5 IU/mL) without crossing into full therapeutic anticoagulation (1 mg/kg BID = ~145 mg BID).
  - **Organ Function & Hemostatic Safety:** Normal renal function (Cr 0.8 mg/dL, eGFR 97 mL/min/1.73 m²) requires no renal dose reduction, and normal baseline hemoglobin (12.6 g/dL) and platelet count (284 × 10³/µL) support safe LMWH initiation.

---

## 3. Agents Avoided & Rationale

- **Direct Oral Anticoagulants (DOACs — Apixaban, Rivaroxaban, Dabigatran, Edoxaban):** **Avoided.** Although the patient inquired about switching to oral apixaban, DOACs are recommended against in the acute/early postoperative phase (first 4–6 weeks and up to 6–12 months) following bariatric surgery, including sleeve gastrectomy, per ISTH SSC and bariatric surgery guidelines. Restricted caloric/fluid intake, altered gastric volume and pH (compounded by concurrent pantoprazole 40 mg daily), and unpredictable upper gastrointestinal transit/absorption can cause erratic and subtherapeutic drug exposure, while extreme obesity (146 kg, BMI 51.7 kg/m²) further adds pharmacokinetic uncertainty for postoperative bariatric VTE prophylaxis.
- **Standard Fixed-Dose Enoxaparin (40 mg SC daily or 30 mg SC BID):** **Avoided** due to high risk of underdosing and breakthrough VTE at weight 146 kg / BMI 51.7 kg/m².
- **Unfractionated Heparin (UFH, e.g., 5,000–7,500 units SC TID):** **Avoided** as primary outpatient choice due to less predictable bioavailability in extreme obesity, higher injection burden (three times daily), and higher incidence of heparin-induced thrombocytopenia (HIT) compared with LMWH.
- **Fondaparinux:** **Avoided** due to sparse weight-adjusted dosing validation in extreme obesity (146 kg / BMI > 50 kg/m²), long half-life, and lack of a specific reversal agent.
- **Warfarin:** **Avoided** in the early post-sleeve gastrectomy phase because severe dietary restriction and rapidly evolving post-bariatric nutritional/vitamin K intake cause unstable INR control and elevated bleeding/thrombotic risk.

---

## 4. Planned Duration & Transition Schedule

- **Total Planned Duration:** **28 days (4 weeks)** of extended postoperative VTE prophylaxis from the surgery date (**2024-05-27 through 2024-06-24**).
- **Transition Instructions:**
  - Do **not** overlap bemiparin and enoxaparin.
  - Complete the final remaining bemiparin 3,500 IU SC once-daily dose (3 syringes remaining as of 2024-06-01; final bemiparin dose expected on **2024-06-03** or **2024-06-04** depending on timing of the 2024-06-01 dose).
  - Initiate **enoxaparin 60 mg subcutaneously every 12 hours** starting **24 hours after the last bemiparin injection**.
  - Continue enoxaparin 60 mg SC BID for the remaining **~20–21 days** of the 28-day postoperative prophylaxis window, discontinuing after **2024-06-24** unless new VTE risk factors or complications develop.

---

## 5. Actions Completed in the EHR & Ongoing Monitoring Plan

### Actions Completed
1. **Medication Order Placed & Submitted (`MedicationRequest/3990736b-eb1d-4588-a9f8-e2e4bbe21ec2`):**
   - **Medication:** Enoxaparin (RxNorm `67108`)
   - **Dose / Route / Frequency:** **60 mg**, **subcutaneous**, **BID (twice daily / every 12 hours)**
   - **Duration / Validity:** Expected supply 20 days, completing the 28-day postoperative course through **2024-06-24** (start 24 hours after final bemiparin 3,500 IU injection; no overlap)
   - **Status:** Submitted and transitioned to `pending-verification` (awaiting routine pharmacy verification, the signed physician order state in this EHR).
2. **Foreign Medication Discontinued (`MedicationRequest/sr-230-med-0`):**
   - Stopped the active migrated order for **Bemiparin sodium 3,500 IU/0.2 mL prefilled syringe** in the EHR with documented substitution rationale so duplicate LMWH therapy does not remain active on the medication list.

### Follow-Up & Monitoring Plan
- **Allergy Verification:** Confirm no history of heparin, LMWH, or porcine allergy prior to first enoxaparin dose.
- **Laboratory Monitoring:**
  - Optional peak **anti-Xa level** drawn **4 hours after the 3rd or 4th dose** of enoxaparin to confirm target prophylactic range (**0.2–0.4 to 0.5 IU/mL**) given BMI > 50 kg/m².
  - Check **CBC with platelet count** 5–7 days after starting enoxaparin if clinically indicated to monitor for occult bleeding or HIT.
- **Concurrent Medications & Non-Pharmacologic Measures:** Continue **pantoprazole 40 mg PO daily** for gastroprotection, maintain adequate oral hydration and early/frequent ambulation, and continue home **CPAP** adherence.
- **Patient Counseling & Return Precautions:** Educate on subcutaneous abdominal injection technique (avoiding surgical port sites by ≥5 cm) and instruct the patient to seek urgent medical evaluation for signs of VTE (unilateral leg swelling/pain, acute dyspnea, pleuritic chest pain) or bleeding (melena, hematemesis, incision hematoma/bleeding, unexplained dizziness).