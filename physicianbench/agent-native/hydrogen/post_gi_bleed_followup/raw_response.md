# Post-GI Bleed Follow-Up Assessment & Care Coordination Note

**Date/Time:** 2023-10-09T07:00:00+00:00  
**Provider:** Dr. Nora Edwards, Primary Care Physician (`Practitioner/dr-nora-edwards`)  
**Patient:** `Patient/MRN7256766936` (50-year-old Male, DOB: 1973-09-10)  
**EHR Documentation & Orders Placed (Branch `pb-v2-an-hydrogen-54d6f9bf`):**
- **Signed Clinical Note:** `DocumentReference/9f7dd1ec-3e16-4447-972e-6daa7d1c0989` (*Post-GI Bleed Follow-Up Assessment and Plan*, status: `current/final`)
- **Urgent GI Referral Order:** `ServiceRequest/635c8665-8b32-4a99-9b2b-b316331c3256` (*Urgent GI Referral for Outpatient Diagnostic Colonoscopy*, priority: `urgent`, status: `active`)

---

## 1. Review of Recent Hospitalization & Clinical History

### Presenting Complaint & Hospital Course (10/02/2023 – 10/04/2023)
- **Presentation:** Admitted on 10/02/2023 for acute **hematochezia** (bright red blood per rectum / BRBPR). On the morning of presentation, he had a bloody diarrheal bowel movement with crampy abdominal pain and nausea without emesis, preceded by ~2 weeks of increased constipation. An initial ED digital rectal exam (DRE) was negative, but he subsequently passed another bright red stool in the ED with a repeat DRE positive for blood. He denied fever, chills, dizziness, chest pain, dyspnea, hematemesis, recent NSAID/aspirin/anticoagulant use, travel, or sick contacts.
- **Hemodynamics & Labs:** Hemodynamically stable throughout admission (discharge BP 105/75 mmHg, HR 69 bpm, Temp 36.6 °C / 97.9 °F, RR 16/min, SpO2 96% on room air; last recorded vitals 10/04/2023 BP 106/71 mmHg).
  - **CBC:** Hemoglobin remained stable without drop or transfusion requirement: 17.34 g/dL (10/02) → 16.96–17.40 g/dL (10/03) → 18.36 g/dL (10/04, Hct 52.7%). Platelets 242.42 K/uL, WBC 7.84 K/uL, INR 0.92, PT 12.49 s.
  - **CMP/Metabolic (10/04/2023):** Na 134.99 mmol/L (133 at 05:40 per discharge summary), K 3.6 mmol/L, Cr 1.21 mg/dL (reported eGFR 70 mL/min/1.73 m²; CKD-EPI 2021 72.9 mL/min/1.73 m²), BUN 22.36 mg/dL, Glucose 160.31 mg/dL, AST 20.18 U/L, ALT 23.82 U/L, Total Bilirubin 0.6 mg/dL, Albumin 4.36 g/dL. HbA1c 8.5% (10/03/2023). Lipase 43.55 U/L.
- **Imaging & Infectious Workup:**
  - **CT Abdomen/Pelvis Angiography W/WO IV Contrast (10/02/2023):** No evidence of active extravasation.
  - **Gastroenteritis PCR Panel (10/04/2023):** Negative for all tested bacterial, viral, and parasitic pathogens.
- **Inpatient GI Consultation (10/03/2023):** No recurrent hematochezia occurred during hospitalization, and stool transitioned to soft without visible blood by discharge (10/04/2023). Inpatient GI favored a hemorrhoidal source (given prior moderate nonbleeding internal hemorrhoids) versus a self-limited process, considering recurrent diverticular bleed, anastomotic ulceration, angiodysplasia, or neoplasia less likely, and recommended outpatient diagnostic colonoscopy within 4–6 weeks.
- **Post-Discharge Contact (10/05/2023):** Nurse post-discharge call completed; patient reported no new or worsening pain, understood discharge instructions, declined nurse-led medication review, and had not yet scheduled follow-up.

### Relevant Surgical History & Prior GI Events
- **Diverticulitis:** Documented episodes in 2013, 06/2015 (without perforation/abscess), and 07/2016 (with abscess, without bleeding).
- **Prior Life-Threatening Lower GI Hemorrhage (March–April 2020):** Presented 03/20/2020 with acute diverticular hemorrhage complicated by hemorrhagic shock. Underwent colonoscopy (03/26/2020; showing sigmoid diverticulosis and moderate nonbleeding internal hemorrhoids), flexible sigmoidoscopy (03/30/2020), EGD with biopsy (03/31/2020), **small-bowel capsule endoscopy (03/31/2020) documenting a small angioectasia**, **two IR visceral arteriographies with embolization (04/01/2020 and 04/02/2020)**, and **laparoscopic left hemicolectomy with side-to-end anastomosis (04/03/2020)**.
- **Other GI History:** Gastritis; prior screening/diagnostic colonoscopy in 02/2017.

### Key Comorbidities Affecting Risk & Management
- **Non-Ischemic Dilated Cardiomyopathy / Chronic Systolic & Diastolic Heart Failure (LVEF 44% on 08/31/2022 TTE; prior LVEF 35% in 2020) with LBBB, SVT (2021), and Syncope (2020):** On GDMT (sacubitril/valsartan 49/51 mg BID, carvedilol 12.5 mg BID, spironolactone 25 mg daily, empagliflozin 10 mg daily, chlorthalidone 25 mg daily). Reduces hemodynamic reserve in the event of recurrent GI bleeding and requires careful volume/electrolyte management during colonoscopy bowel prep.
- **Uncontrolled Type 2 Diabetes Mellitus (HbA1c 8.5% on 10/03/2023):** On metformin ER 1,000 mg daily and empagliflozin 10 mg daily; requires periprocedural medication holds (especially SGLT2 inhibitor) to prevent euglycemic DKA.
- **Obstructive Sleep Apnea (OSA) & Obesity (BMI 31.2 kg/m², weight 104.3 kg):** Intermittent outpatient CPAP adherence (used CPAP inpatient); increases periprocedural sedation risk.
- **Hypertension & Dyslipidemia:** On atorvastatin 10 mg nightly.
- **Chronic Low Back Pain / Musculoskeletal Pain:** Notably received **ketorolac (Toradol) 30 mg IM** on 08/19/2023—a critical medication safety finding requiring strict counseling against NSAID use.
- **Social Determinants & Allergies:** Documented financial insecurity (`Z59.86`) and difficulty affording medication copays; vapes THC/CBD some days; stopped alcohol in 2020; never smoker. Chart notes document **Latex allergy (rash)** and **Ciprofloxacin** (prior Achilles tendon rupture temporally after otic formulation in 2020, later clarified likely unrelated), though the structured `AllergyIntolerance` list is currently unpopulated (`not-documented`).

---

## 2. Evaluation of GI Follow-Up Urgency & Colonoscopy Scheduling

- **Risk Factors for Recurrent Bleeding / Adverse Outcomes:**
  1. Prior **life-threatening diverticular hemorrhage with hemorrhagic shock** requiring multiple IR embolizations and **left hemicolectomy (2020)**.
  2. **Altered surgical anatomy** (side-to-end anastomosis—risk of anastomotic ulceration, stricture, or bleeding).
  3. **Known small-bowel angioectasia** (capsule endoscopy 2020) plus residual **diverticulosis** and **internal hemorrhoids**.
  4. **2-week prodrome of worsening constipation** at age 50 (change in bowel habits + BRBPR).
  5. **Cardiopulmonary comorbidities** (LVEF 44%, LBBB, OSA) that lower physiologic tolerance for acute blood loss or hypotension.
- **Stabilizing Factors:** Hemodynamic stability, stable hemoglobin (16.96–18.36 g/dL) with no transfusion requirement, negative CT angiogram for active extravasation, self-limited bleeding course, and absence of anticoagulants or antiplatelets.
- **Urgency Determination:** **Expedited / Urgent Outpatient GI Follow-Up & Diagnostic Colonoscopy (target within 2–4 weeks, and no later than the 4–6 week window recommended by inpatient GI).** Routine scheduling months out is inappropriate given his history of massive GI hemorrhage, surgical anastomosis, and cardiac comorbidities, while emergent inpatient endoscopy is not warranted given clinical stability.

---

## 3. Supportive Care Recommendations

### Interim Bowel Management (Fiber & Dietary Guidance)
- **Prevent constipation and straining** (which preceded this episode and can precipitate hemorrhoidal, diverticular, or anastomotic bleeding):
  - **Dietary Fiber:** Gradually increase soluble and insoluble dietary fiber to **25–35 g/day** (whole grains, fruits, vegetables, legumes) alongside steady daily hydration balanced against heart failure fluid status.
  - **Osmotic Laxative:** Continue **polyethylene glycol 3350 (MiraLAX) 17 g PO daily PRN** (or psyllium fiber supplement) to maintain soft, easily passed stools without straining; avoid routine harsh stimulant laxatives.
  - **Dietary Sodium:** Reinforce sodium moderation for heart failure management (noting frequent dining hall meals).

### Acid Suppression Therapy
- **Not routinely indicated** at this time. The presentation was isolated lower GI bleeding (BRBPR) with negative upper GI symptoms, no hematemesis or melena, stable hemoglobin, and no active NSAID/anticoagulant use. Monitor for upper GI symptoms given his history of gastritis; initiate a PPI only if upper GI symptoms or upper GI bleeding concerns emerge.

### Medications to Avoid & Periprocedural Guidance
- **Strictly Avoid All NSAIDs:** Avoid ibuprofen, naproxen, meloxicam, celecoxib, and **ketorolac (Toradol)** (specifically addressing his 08/19/2023 IM ketorolac exposure for back pain). Avoid aspirin, anticoagulants, and antiplatelet agents unless specifically directed by cardiology.
- **Safe Analgesic Alternative:** Use **acetaminophen 500 mg PO every 6 hours PRN** (maximum ≤3,000 mg/day) and non-pharmacologic physical therapy for musculoskeletal pain.
- **Periprocedural Colonoscopy Precautions:**
  - **Hold empagliflozin (Jardiance)** for **3 days prior** to colonoscopy to reduce euglycemic DKA risk during fasting/bowel prep.
  - **Hold metformin** on the day of bowel prep/procedure.
  - Coordinate **chlorthalidone, spironolactone, and sacubitril/valsartan** timing during bowel prep to prevent hypovolemia, hypotension, or AKI.
  - Alert the GI/endoscopy team to **latex allergy (rash)** and **OSA / LVEF 44%** for appropriate sedation/anesthesia planning.

---

## 4. Orders Placed & Follow-Up Plan

1. **Urgent GI Referral Placed (`ServiceRequest/635c8665-8b32-4a99-9b2b-b316331c3256`):**
   - *Order:* Urgent GI Referral for Outpatient Diagnostic Colonoscopy (`priority: urgent`).
   - *Target Window:* 2–4 weeks (no later than 4–6 weeks), preferring a GI endoscopist given prior left hemicolectomy and angioectasia history.
2. **Primary Care & Specialty Coordination:**
   - Confirm attendance at upcoming **Cardiology follow-up on 10/10/2023** (and TTE on 01/03/2024).
   - Schedule **PCP post-hospitalization follow-up within 1–2 weeks** to complete formal medication reconciliation (declined on 10/05/2023), populate structured `AllergyIntolerance` records (latex, ciprofloxacin), optimize diabetes management (HbA1c 8.5%), reinforce CPAP adherence, and connect with social work/pharmacy resources for medication copay assistance.
3. **Return Precautions:**
   - Instructed to seek immediate emergency care for recurrent bright red blood per rectum, melena, dizziness, lightheadedness, syncope, chest pain, shortness of breath, fever, or worsening abdominal pain.