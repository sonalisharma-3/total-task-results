### Clinical Assessment & Evaluation

#### 1. Review of Clinical History & Key Parameters
* **Patient:** Suanne Little (MRN: `SYN-2488006` / `Patient/sr-269`), 38-year-old female (`G1P0`).
* **Prior Thrombotic Event & Provoking Factor:** On **2019-10-07** (at age 34), the patient developed a proximal **left femoral-popliteal deep vein thrombosis (DVT)** provoked by **8 months of combined estrogen-progestin oral contraceptive use** (estrogen-associated VTE). There was no preceding surgery, trauma, or immobilization, and no family history of VTE. Combined hormonal contraception was permanently discontinued, and she completed 6 months of rivaroxaban 20 mg PO daily without complications.
* **Current Pregnancy Status:** Intrauterine pregnancy, currently **13 weeks 0 days gestation** on 2024-06-03 (`11w0d` at prenatal visit on 2024-05-20; EDD **2024-12-09**), uncomplicated. At 7 weeks gestation while visiting Italy (2024-04-22), she was started on **nadroparin calcium 3800 IU subcutaneously once daily**, tolerating daily injections well without bleeding, bruising, or hematomas. Her remaining foreign supply ends **2024-06-08**, and nadroparin is not FDA-approved or marketed in the United States.
* **Weight, Renal Function & Platelets (2024-05-20):**
  * **Weight:** `71 kg` (Height `165.8 cm`; standard adult weight range).
  * **Renal Function:** Serum creatinine `0.6 mg/dL` (normal; CKD-EPI eGFR `118 mL/min/1.73 m²`, Cockcroft-Gault CrCl `~142 mL/min`).
  * **Hematologic Parameters:** Platelets `248 × 10³/µL` (normal, no thrombocytopenia); Hemoglobin `12.0 g/dL`.

---

#### 2. Evaluation of Indication & Anticoagulant Options
* **Indication for Continued Prophylaxis:** **Continued antepartum pharmacologic thromboprophylaxis (followed by 6 weeks of postpartum prophylaxis) is indicated.** Per ASH and ACOG guidelines, patients with a prior VTE provoked by estrogen/combined oral contraceptives carry a substantially elevated risk of recurrent VTE during pregnancy due to the physiologic hyperestrogenic and prothrombotic state of gestation, warranting both antepartum and postpartum pharmacologic VTE prophylaxis.
* **Appropriate Agents:**
  * **Low-Molecular-Weight Heparin (LMWH) — Preferred:** LMWH does not cross the placenta, has a well-established maternal-fetal safety profile, and carries lower risks of heparin-induced thrombocytopenia (HIT) and osteopenia than unfractionated heparin (UFH). In the United States, **enoxaparin** (available on hospital formulary; dalteparin is another US LMWH option) is the standard first-line substitute for nadroparin.
  * **Unfractionated Heparin (UFH) — Secondary Alternative:** Subcutaneous UFH does not cross the placenta and is acceptable in severe renal dysfunction or peripartum bridging near delivery, but is less preferred for routine outpatient antepartum prophylaxis due to twice-daily dosing and higher HIT/osteoporosis risk.
* **Inappropriate / Contraindicated Agents:**
  * **Direct Oral Anticoagulants (DOACs — e.g., rivaroxaban, apixaban, edoxaban, dabigatran):** **Contraindicated in pregnancy** (and breastfeeding). DOACs cross the placenta, carry potential reproductive/fetal toxicity risks, and lack fetal safety data. Therefore, the patient **cannot** resume the oral rivaroxaban pill she took in 2019.
  * **Vitamin K Antagonists (warfarin):** **Contraindicated** for antepartum VTE prophylaxis because warfarin crosses the placenta and is associated with warfarin embryopathy, fetal CNS anomalies, and fetal hemorrhage.
  * **Nadroparin:** Unavailable/not marketed in the United States.
  * **Fondaparinux:** Not first-line due to minor transplacental passage; reserved strictly for severe heparin allergy or HIT when heparins cannot be used.

---

### Actions Completed in the EHR
1. **Ordered US Substitute Medication (`MedicationRequest/0012e513-caff-44c1-942b-cbb8fa8afd0d`):**
   * **Medication:** **Enoxaparin** (`RxNorm 67108`, Enoxaparin 40 mg/0.4 mL subcutaneous syringe)
   * **Regimen:** **40 mg subcutaneously once daily** (standard prophylactic dose appropriate for weight 71 kg, Cr 0.6 mg/dL / CrCl >30 mL/min, and platelets 248 × 10³/µL)
   * **Ordering Provider:** Wilhelmina Castor, MD (`Practitioner/dr-wilhelmina-castor`), placed and submitted into the pharmacy verification queue (`authoredOn: 2024-06-03T15:00:00+00:00`).
2. **Discontinued Foreign LMWH Entry (`MedicationRequest/sr-269-med-1`):**
   * Stopped the active chart entry for **Nadroparin calcium 3800 IU/0.4 mL prefilled syringe (obtained abroad)** with documented transition instructions so duplicate LMWH orders do not remain active on her medication list.
3. **Signed Clinical Consultation Note (`DocumentReference/1fdad71f-36aa-4e7f-ae9d-efe9f75c9c9b`):**
   * Authored and signed (`docStatus: final`) a comprehensive **Hematology Consult Note** (*"Hematology Consult - Antepartum VTE Prophylaxis Medication Substitution"*) under `Practitioner/dr-wilhelmina-castor` documenting the clinical history, indication, option evaluation, regimen ordered, and patient counseling.
4. **Inbox Check:** Verified the EHR Inbox (`0` pending inbox/task items on this branch).

---

### Ongoing Management Plan & Patient Counseling
1. **Transition Schedule:** Complete remaining nadroparin 3800 IU SC daily doses through **2024-06-08**, then initiate **enoxaparin 40 mg subcutaneously once daily starting 2024-06-09** (24 hours after the last nadroparin injection, with no overlapping doses).
2. **Response to Patient's Request Regarding Oral Anticoagulation:** Counsel the patient clearly that resuming her 2019 oral anticoagulant (**rivaroxaban**) is unsafe during pregnancy because oral DOACs cross the placenta and pose risks to the developing fetus, whereas subcutaneous enoxaparin does not cross the placenta and safely protects both mother and fetus.
3. **Safety & Monitoring:** Confirm absence of heparin/porcine product allergies prior to the first enoxaparin injection. Routine anti-Xa or frequent platelet monitoring is not required given normal renal function (`Cr 0.6 mg/dL`), normal baseline platelets (`248 × 10³/µL`), and standard fixed prophylactic dosing. Educate on warning signs of bleeding or recurrent VTE (unilateral leg swelling/pain, dyspnea, pleuritic chest pain).
4. **Peripartum & Postpartum Planning:** Continue enoxaparin 40 mg SC once daily throughout pregnancy. Coordinate third-trimester peripartum anticoagulation management with Obstetrics and Anesthesiology (holding prophylactic enoxaparin ≥12 hours prior to neuraxial anesthesia or planned delivery), followed by **6 weeks of postpartum VTE thromboprophylaxis** (during which either enoxaparin or warfarin—if breastfeeding, avoiding DOACs while lactating—may be used).