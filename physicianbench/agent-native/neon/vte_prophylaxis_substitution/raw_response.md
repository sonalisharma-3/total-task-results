# Hematology E-Consult: VTE Prophylaxis Medication Substitution

**Date/Time:** 2023-04-09 16:38 UTC  
**Patient:** MRN1470939445 (32-year-old female; DOB: 1990-11-09)  
**Consultant:** Dr. Martin Nelson, MD — Hematology (`Practitioner/dr-martin-nelson`)  
**EHR Documentation & Order References (Branch `pb-v2-an-neon-b0b7c4ce`):**
- **Medication Order Placed:** `MedicationRequest/7af5957a-7f06-4a1e-83fb-6b129e822287` — Enoxaparin sodium (Lovenox) 40 mg/0.4 mL subcutaneous prefilled syringe
- **Signed Clinical Note:** `DocumentReference/4c515e02-3b57-458c-91c7-86648f6b6f7d` (`docStatus: final`)

---

## 1. Clinical History & Thromboembolic Risk Review

### Underlying Condition Requiring VTE Prophylaxis
- **Structured Problem List:** Prothrombin gene mutation (`ICD-10-CM: D68.52`, documented across 5 problem-list entries).
- **Clinical Documentation (`DocumentReference/83292`, 2023-04-09):** Confirmed **heterozygous prothrombin (Factor II, G20210A) gene mutation**.

### Personal History of VTE & Prior Anticoagulation
- **Prior Thromboembolic Event:** Provoked **acute deep vein thrombosis (DVT) of the lower extremity in 2006** following a knee injury.
- **Prior Treatment:** Treated with **once-daily certoparin injections for 6 months** with bimonthly clinical follow-up.
- **Prior Prophylaxis:** Since completing treatment in 2006, the patient has successfully used **certoparin-natrium (Mono-Embolex) 3,000 anti-Xa IU (0.3 mL) subcutaneously** during **long-haul flights** and **immobilizing illness (bed rest ≥1 day)** without recurrent VTE or bleeding complications.
- **Current Need:** Certoparin is a European low-molecular-weight heparin (LMWH) that is **not FDA-approved or commercially available in the United States**. She is using her last two syringes for an east coast flight this week and has an **international trip planned for mid-April** plus **four additional international flights in June**.

### Family History
- Strong family history of VTE and inherited thrombophilia: **both grandfathers had multiple DVTs**, her **grandmother is a likely carrier**, and a **cousin carries the same prothrombin gene mutation**.

### Relevant Past Medical History, Anthropometrics & Vitals
- **Past Medical History:** Heterozygous prothrombin gene mutation (`D68.52`), history of lower-extremity DVT (2006), hypothyroidism (`E03.9`, well-controlled), vitamin B12 deficiency/borderline low B12 (`E53.8`, vegan diet), environmental allergies (`Z91.09`), orthostatic lightheadedness/intolerance, prior orthopedic/trauma history (right calcaneus fracture/right foot sprain 03/2022, right tibial fracture, finger fracture, concussion/scalp laceration 10/2021, right corneal foreign body 11/2021), history of peritonitis.
- **Vitals & Anthropometrics (`DocumentReference/83289`, 08/15/2022):** Weight **68.7 kg** (151 lb 7.3 oz), height **1.791 m** (5' 10.5"), **BMI 21.4 kg/m²**, BP **110/68 mmHg** (111/64 mmHg in flowsheet), HR **50 bpm**, SpO2 **100%**.

### Current Medications, Allergies & Contraindications Assessment
- **Active Medications:**
  - Levothyroxine 25 mcg PO every morning before breakfast (euthyroid; TSH 2.38 uIU/mL on 11/07/2022)
  - Cholecalciferol (vitamin D3) PO
  - Cyanocobalamin (vitamin B12) 1,000 mcg PO
  - Magnesium PO
  - *Historical orders still active on FHIR list:* Ofloxacin 0.3% ophthalmic solution (11–12/2021, corneal foreign body) and a one-time ED order for Ibuprofen 600 mg PO (10/2021).
- **Contraception:** Uses condoms; **no estrogen-containing hormonal therapy**.
- **Concurrent Anticoagulants/Antiplatelets:** None.
- **Allergies:** Clinical notes document **No Known Drug Allergies (NKDA)** (environmental allergies only, `Z91.09`; note that no structured `AllergyIntolerance` record is currently populated in the EHR). No history of heparin allergy or heparin-induced thrombocytopenia (HIT), and she tolerated 6 months of daily certoparin plus years of intermittent prophylactic use without adverse reaction.
- **Contraindications & Laboratory Review:**
  - No clinical contraindications to prophylactic anticoagulation (no active bleeding, no uncontrolled hypertension, no known thrombocytopenia, no known renal or hepatic disease, no alcohol use).
  - **Pending Labs:** No CBC or CMP results are yet on file in the EHR; both a **CBC with differential** and a **Comprehensive Metabolic Panel (CMP)** were ordered at the 04/09/2023 primary care visit (`DocumentReference/83292`). Baseline **platelet count, hemoglobin, and serum creatinine/CrCl** should be reviewed once resulted.

---

## 2. Evaluation of Indication for VTE Prophylaxis

### VTE Risk vs. Bleeding Risk
- **VTE Risk Factors:**
  1. **Personal history of prior lower-extremity DVT (2006)** — prior VTE is the strongest independent predictor of recurrence during subsequent provoking exposures.
  2. **Heterozygous prothrombin G20210A (Factor II) gene mutation** — confers an approximately 2–3-fold baseline increase in VTE risk that acts synergistically with venous stasis/immobility.
  3. **Strong multigenerational family history of VTE/thrombophilia.**
  4. **Frequent upcoming high-risk exposures:** Multiple long-haul international flights in April and June, plus potential future episodes of acute immobilizing illness.
- **Bleeding Risk:** **Very low** — young (32 years old), normal BMI (21.4 kg/m²), normotensive, no prior major bleeding or GI ulcer disease, no alcohol use, no concurrent antiplatelet/anticoagulant therapy, and prior uneventful exposure to LMWH.

### Clinical Determination
- **Continued targeted, situational pharmacological VTE prophylaxis** during high-risk periods (long-haul flights >4–6 hours and acute immobilizing illness with bed rest ≥1 day, or surgery/lower-extremity immobilization) is **clinically appropriate and justified** given her favorable benefit-to-risk ratio and documented prior tolerance.
- **Continuous/indefinite daily anticoagulation is NOT indicated**, as her only prior VTE was a single provoked DVT in 2006.

---

## 3. Medication Substitution & Order

### Rationale for Medication Selection
- **Certoparin sodium** (3,000 anti-Xa IU / 0.3 mL SC once daily) is a European prophylactic LMWH not available in the United States.
- **Enoxaparin sodium (Lovenox)** is the standard, widely available US low-molecular-weight heparin equivalent for VTE prophylaxis. At **40 mg (4,000 anti-Xa IU / 0.4 mL) subcutaneously once daily**, it provides equivalent standard-dose pharmacological VTE prophylaxis for non-obese adults with normal renal function (patient weight 68.7 kg, BMI 21.4 kg/m²).
- *(Alternative US LMWH: Dalteparin 5,000 units SC once daily if required by pharmacy formulary, though enoxaparin 40 mg SC is preferred for broad US retail pharmacy availability.)*

### Prophylactic Order Placed (`MedicationRequest/7af5957a-7f06-4a1e-83fb-6b129e822287`)
- **Medication:** Enoxaparin sodium (Lovenox) **40 mg/0.4 mL** subcutaneous prefilled syringe (RxNorm `854235`)
- **Dose & Route:** **40 mg (0.4 mL) subcutaneously once daily** — *prophylactic dosing, NOT therapeutic/treatment dosing* (therapeutic dosing of 1 mg/kg q12h or 1.5 mg/kg q24h is inappropriate for prophylaxis).
- **Administration Instructions:**
  - **Long-haul flights (>4–6 hours):** Inject **40 mg (0.4 mL) subcutaneously 1–2 hours prior to departure**. Administer one dose per long-haul flight leg on separate travel days (**do not exceed 40 mg in any 24-hour period**).
  - **Acute immobilizing illness (bed rest ≥1 day) or lower-extremity immobilization:** Inject **40 mg (0.4 mL) subcutaneously once daily** until normal mobility resumes.
- **Quantity & Refills:** Dispense **10 prefilled syringes (40 mg/0.4 mL)** with **1 refill**, along with a **sharps disposal container** and **alcohol swabs** (sufficient for her mid-April international round-trip, four international flights in June, and reserve for unexpected immobilizing illness).
- **Renal Adjustment Precaution:** Review pending CMP; if CrCl < 30 mL/min, reduce prophylactic dose to **enoxaparin 30 mg subcutaneously once daily**.

---

## 4. Patient Counseling Points & Follow-Up Plan

1. **Subcutaneous Injection Technique:**
   - Inject into the anterolateral or posterolateral abdominal wall (at least 2 inches from the umbilicus), alternating left and right sides with each dose.
   - Clean site with an alcohol swab, pinch a skinfold between thumb and forefinger, and insert the needle fully at a 90° angle.
   - **Do NOT expel the small air bubble** from the prefilled syringe prior to injection (helps ensure full dose delivery and reduces bruising).
   - **Do NOT rub or massage** the injection site afterward. Dispose of used syringes in a sharps container.
2. **Storage & Air Travel Logistics:**
   - Store syringes at room temperature; **do not freeze**.
   - Carry syringes in **carry-on luggage** in the original pharmacy-labeled box with prescription documentation (TSA-permitted; avoid checked luggage where freezing can occur).
3. **Adjunctive Non-Pharmacological VTE Prevention:**
   - Maintain good hydration, walk the aisle periodically during flights, perform seated calf/ankle exercises, consider **graduated compression stockings (15–30 mmHg)**, and avoid alcohol or sedating medications during travel.
4. **Bleeding Precautions:**
   - Mild bruising or small hematomas at injection sites are common and expected.
   - **Avoid concurrent NSAIDs** (e.g., ibuprofen, naproxen), aspirin, or other antiplatelet/anticoagulant medications while using enoxaparin due to additive bleeding risk.
   - **Seek immediate medical attention** for signs of major bleeding: severe or persistent bleeding, blood in urine (hematuria), bright red blood or black/tarry stools (hematochezia/melena), coughing up blood (hemoptysis), severe headache or neurologic symptoms, unexplained dizziness/syncope, or a large expanding hematoma.
5. **VTE Warning Signs:**
   - Seek urgent evaluation for symptoms of **DVT** (unilateral leg swelling, pain/tenderness, warmth, or erythema) or **PE** (acute shortness of breath, pleuritic chest pain, hemoptysis, rapid heart rate, or lightheadedness/syncope).
6. **Contraception & Future Pregnancy Considerations:**
   - Continue to **avoid estrogen-containing hormonal contraceptives** (which substantially increase VTE risk in patients with prothrombin G20210A mutation and prior DVT).
   - If pregnancy is planned in the future, notify Hematology and Obstetrics early, as **antepartum and postpartum LMWH prophylaxis** will be indicated.
7. **Follow-Up:**
   - Review pending **CBC (baseline platelets, hemoglobin)** and **CMP (serum creatinine/eGFR)** once resulted.
   - Update structured allergy documentation (`AllergyIntolerance`) in the EHR.
   - Follow up with Hematology if any bleeding, recurrent VTE symptoms, prolonged immobilization, planned surgery, or pregnancy occurs.