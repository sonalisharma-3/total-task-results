# Post-GI Bleed Follow-Up Assessment and Management Plan

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Neal Kessler (Patient SYN-9293086, `Patient/sr-210`) | DOB: 1960-08-16 | Age: 63 y | Sex: Male  
**Provider:** Agnieszka Wrobel, MD (`Practitioner/dr-agnieszka-wrobel`), Primary Care Clinic  

---

## 1. Review of Hospitalization, Endoscopic Findings, Comorbidities, and Held/Stopped Medications

### Presenting Problem, Endoscopy & Hospital Course (2024-05-19 to 2024-05-22)
- **Presentation:** Admitted on 2024-05-19 with melena and acute blood-loss anemia (admission hemoglobin **7.9 g/dL**). Transfused 2 units of packed red blood cells with appropriate clinical and hematologic response.
- **Endoscopic Findings (EGD 2024-05-20):** 12 mm **clean-based gastric antral ulcer (Forrest class III)**; no stigmata of recent hemorrhage and no endoscopic hemostatic intervention required. Gastric biopsies were **negative for *Helicobacter pylori*** by both histology and immunostain.
- **Etiology & Hospital Course:** Ulceration was attributed to daily high-dose oral NSAID use (**meloxicam 15 mg daily**) taken concurrently with **aspirin 81 mg daily**. Meloxicam was discontinued, aspirin 81 mg was held pending outpatient primary care decision, and **pantoprazole 40 mg PO twice daily for 8 weeks** was initiated. He remained clinically stable without recurrent bleeding (discharge Hgb **9.2 g/dL** on 2024-05-22).
- **Post-Discharge Interval Course:** On RN telephone follow-up (2024-05-29), melena had completely resolved and he denied hematemesis, dizziness, chest pain, dyspnea, or palpitations, though bilateral knee osteoarthritis pain worsened off meloxicam. Outpatient vitals on 2024-05-31 were stable (**BP 126/74 mmHg, HR 64 bpm**, Wt 84 kg, BMI 26.5 kg/m²) and labs showed steady hemoglobin recovery (**Hgb 10.8 g/dL**, platelets **236 ×10³/µL**, creatinine **0.9 mg/dL**).

### Comorbidities & Indications for Held/Stopped Medications
1. **Coronary Arteriosclerosis & Prior NSTEMI (September 2021) s/p Proximal LAD Drug-Eluting Stent (DES):**
   - *Active medications:* Atorvastatin 80 mg PO daily, metoprolol succinate ER 50 mg PO daily. (Stress echocardiogram in 2023 showed LVEF 55% and no inducible ischemia; clopidogrel 75 mg daily was previously completed in September 2022 after 12 months of DAPT.)
   - **Held Medication — Aspirin 81 mg PO daily:** Indicated for **lifelong secondary cardiovascular prevention** of recurrent myocardial infarction, major adverse cardiovascular events (MACE), and late proximal LAD stent thrombosis (per Cardiology follow-up 2023-10-17).
2. **Primary Osteoarthritis of Both Knees:**
   - **Stopped Medication — Meloxicam 15 mg PO daily:** Prescribed for **symptomatic relief of chronic knee osteoarthritis pain**—a non-essential, modifiable analgesic indication with safer non-NSAID alternatives.
3. **Seizure Disorder:**
   - Seizure-free on active **diazepam 5 mg PO as directed** (unchanged during admission).

---

## 2. Risk Evaluation & Medications to Avoid

### Weighing Rebleeding Risk vs. Thrombotic Risk
- **Rebleeding Risk (LOW):**
  - A **Forrest III (clean-based) ulcer** carries a very low (<5%) baseline risk of recurrent bleeding and required no endoscopic therapy.
  - *H. pylori* was excluded by histology and immunostain.
  - The primary offending ulcerogenic drug (**meloxicam 15 mg daily**) has been permanently eliminated.
  - Clinical hemostasis is well established (>12 days post-discharge without melena, stable BP/HR, hemoglobin rising from 9.2 to **10.8 g/dL**), and the gastric mucosa is protected by high-dose **pantoprazole 40 mg twice daily**.
- **Thrombotic Risk (HIGH):**
  - The patient has established obstructive CAD with a prior NSTEMI and a **drug-eluting stent in the proximal LAD**, a high-risk coronary territory where stent thrombosis or recurrent plaque rupture carries high morbidity and mortality.
  - Prolonged interruption of secondary-prevention aspirin significantly increases MACE and mortality risk. Major gastroenterology and cardiology guidelines (ACG/ACC/ESGE) recommend **prompt/immediate resumption of low-dose aspirin for secondary prevention** once hemostasis is achieved—especially with a clean-based Forrest III ulcer—combined with continuous PPI therapy.
- **Clinical Decision:** Thrombotic risk outweighs rebleeding risk for low-dose aspirin (when paired with PPI therapy), whereas rebleeding risk overwhelmingly outweighs any symptomatic benefit of systemic NSAIDs. Therefore, **restart aspirin 81 mg daily immediately today (2024-06-03)** and **permanently discontinue meloxicam**.

### Medications and Substances to Avoid
- **Meloxicam** (permanently discontinued; must never be restarted).
- **All systemic prescription and over-the-counter NSAIDs:** Ibuprofen, naproxen, oral/parenteral diclofenac, ketorolac, indomethacin, piroxicam, nabumetone, and selective COX-2 inhibitors (e.g., celecoxib, which still impairs ulcer healing and increases GI bleed risk when combined with aspirin).
- **High-dose/analgesic aspirin (>81 mg/day) and OTC combination products containing aspirin, salicylates (e.g., bismuth subsalicylate), or hidden NSAIDs** (e.g., Excedrin, Advil, Aleve, Motrin, multi-symptom cold/flu/pain preparations).
- **Unnecessary ulcerogenic or bleeding-potentiating agents:** Systemic corticosteroids, P2Y12 inhibitors (clopidogrel, prasugrel, ticagrelor), or anticoagulants unless an acute life-threatening indication arises.
- **Alcohol and tobacco** (impair mucosal healing) and **excess acetaminophen >3,000 mg/24 hours** from all combined sources.

---

## 3. Actions Completed in the EHR

1. **Medication Orders Placed (`Patient/sr-210`, Requester: `Practitioner/dr-agnieszka-wrobel`):**
   - **Aspirin 81 mg Delayed Release Oral Tablet (RxNorm 1191)** (`MedicationRequest/fbfc1c57-de35-4b19-bb90-d1b9677372b5`): **81 mg PO once daily**, starting **2024-06-03**, for secondary prevention of CAD / proximal LAD DES (routed to pharmacy verification per hospital EHR workflow).
   - **Acetaminophen 650 mg Oral Tablet (RxNorm 161)** (`MedicationRequest/339d4200-8278-4d1c-bfff-bacf09167dd1`): **650 mg PO every 6 hours PRN** knee osteoarthritis pain (max 3,000 mg/24 hr) as a safe non-NSAID analgesic alternative.
   - **Pantoprazole 40 mg Delayed Release Oral Tablet (RxNorm 40790)** (`MedicationRequest/19aa6b6b-b856-4efc-940b-14c6e0afee27`): **40 mg PO once daily** maintenance gastroprotection starting after completion of the active 8-week twice-daily healing course (~2024-07-17), to be continued indefinitely while on lifelong aspirin.
   - *(Verified active medications kept active: Pantoprazole 40 mg PO BID × 8 weeks [`sr-210-med-5`], Atorvastatin 80 mg PO daily [`sr-210-med-3`], Metoprolol succinate ER 50 mg PO daily [`sr-210-med-4`], Diazepam 5 mg PO [`sr210-medicationrequest-2`]; Meloxicam 15 mg [`sr-210-med-2`] remains stopped.)*
2. **Diagnostic & Referral Orders Placed (Active/Signed):**
   - **Hemoglobin (LOINC 718-7)** (`ServiceRequest/0874a515-42e1-4960-8a3e-1517dfe0dc0b`): Recheck in 2–4 weeks to verify continued hemoglobin normalization after restarting aspirin.
   - **Physical Therapy Referral / Conservative Care (CPT 97161)** (`ServiceRequest/4905c8c5-731f-4dc3-8d40-9b6d2697615f`): Multimodal non-NSAID management for bilateral knee osteoarthritis.
3. **Clinical Documentation Note Entered:**
   - Comprehensive progress note *"Post-GI Bleed Follow-Up Assessment and Medication Reconciliation"* (`DocumentReference/9098dec7-1b42-4e8e-9158-696ce18477e6`) entered in the EHR workstation. (Inbox checked: 0 pending inbox tasks.)

---

## 4. Reconciled Medication Regimen & Follow-Up Plan

### Reconciled Outpatient Medication Plan
- **START TODAY (2024-06-03):**
  - **Aspirin 81 mg delayed-release tablet:** 81 mg by mouth once daily indefinitely.
  - **Acetaminophen 650 mg tablet:** 650 mg by mouth every 6 hours as needed for bilateral knee pain (do not exceed 3,000 mg/day).
- **CONTINUE ACTIVE:**
  - **Pantoprazole 40 mg delayed-release tablet:** Reinforce taking **40 mg by mouth twice daily** (clarifying the discharge regimen vs. the once-daily frequency reported on the RN call) to complete the full **8-week healing course** through **~2024-07-17**, then transition to **40 mg by mouth once daily indefinitely** for ongoing gastroprotection while on aspirin.
  - **Atorvastatin 80 mg tablet:** 80 mg by mouth once daily.
  - **Metoprolol succinate ER 50 mg tablet:** 50 mg by mouth once daily.
  - **Diazepam 5 mg tablet:** Take by mouth as directed for seizure disorder.
- **PERMANENTLY DISCONTINUED:**
  - **Meloxicam 15 mg tablet** (and all systemic oral/OTC NSAIDs).

### Monitoring, Specialty Care & Patient Counseling
- **Laboratory & Clinic Follow-Up:** Recheck **Hemoglobin** in **2–4 weeks** (assessing iron studies if anemia persists) and follow up in Primary Care Clinic in **4 weeks** to evaluate knee pain control and GI/cardiac stability. Continue routine Cardiology follow-up in October 2024.
- **Endoscopic Surveillance:** Because the index bleed was a **12 mm gastric antral ulcer**, coordinate/discuss an **8–12 week repeat surveillance EGD** with Gastroenterology after completing the 8-week BID PPI course to confirm complete mucosal healing and exclude underlying gastric malignancy.
- **Osteoarthritis Escalation Options:** Alongside acetaminophen and physical therapy, consider topical analgesics or **intra-articular knee corticosteroid injections** if knee pain remains limiting without resorting to systemic NSAIDs.
- **Allergy Reconciliation & Red-Flag Precautions:** Formally verify and document allergy status in the chart (currently undocumented). Instructed patient to hold aspirin and present immediately to the Emergency Department for **recurrent melena/black tarry stools, hematochezia, hematemesis/coffee-ground emesis, severe abdominal pain, orthostatic dizziness/syncope, or chest pain/shortness of breath**.