### Persistent Cough Evaluation and Management Plan — Summary

**Patient:** Latasha Rolfson (MRN `SYN-4519882`, `Patient/sr-274`, DOB `1987-03-29`, 37F, 67 kg)  
**Physician:** Ingrid Valcourt-Mensah, MD (`Practitioner/dr-ingrid-valcourt-mensah`)  
**Date:** `2024-06-03T15:00:00+00:00`  
**Branch:** `hcua-an-hydrogen-63b4ca4e`

---

#### 1. Clinical History Review
- **Cough Timeline & Character:**
  - **2024-05-17:** Onset of upper respiratory catarrhal symptoms (rhinorrhea, sneezing), followed by cough.
  - **2024-05-24 (Urgent Care):** 1 week into illness; coughing fits worse at night, afebrile (`37.0 °C`), `SpO2 99%`, clear lungs. Diagnosed with *acute viral bronchitis* and managed supportively.
  - **2024-06-03 (Family Medicine, Day 17 / >2 weeks):** Progressed to classic paroxysmal coughing fits (10–15 coughs) followed by an **inspiratory whoop**, **post-tussive emesis** (3–4 times/day), fatigue, and poor sleep. Well between paroxysms; afebrile (`36.8 °C`), `HR 82 /min`, `RR 16 /min`, `SpO2 98%`, lungs clear bilaterally, with a **left subconjunctival hemorrhage** from coughing.
- **Pregnancy & Immunization History:**
  - Delivered a daughter on `2024-04-29` (now **5 weeks old**); exclusively breastfeeding.
  - Declined **Tdap** and influenza vaccines during pregnancy (29w0d prenatal visit on `2024-02-12`).
- **Household & Medications:**
  - Lives with her partner (currently well) and 5-week-old infant (currently well; received only birth Hepatitis B vaccine; 2-month vaccines including DTaP due `2024-06-28`).
  - Active medication: Prenatal multivitamin with 1 mg folic acid PO daily. No known drug allergies per NP note (structured `AllergyIntolerance` record not yet entered).

---

#### 2. Most Likely Diagnosis & Family Implications
- **Most Likely Diagnosis:** **Pertussis (whooping cough)** caused by *Bordetella pertussis* (paroxysmal phase; ICD-10 `A37.90`, suspected).
- **Implications:**
  - **Patient:** Although antibiotic therapy started in the paroxysmal phase (day 17, within the 21-day window) may not markedly shorten cough duration, it **eradicates nasopharyngeal carriage and stops transmission**.
  - **5-Week-Old Infant (Extreme Risk):** Unvaccinated (<2 months old) and lacks transplacental maternal pertussis antibodies because Tdap was declined during pregnancy. Infants <2–3 months are at highest risk of severe/fatal pertussis (apnea, cyanosis, pneumonia, respiratory failure, pulmonary hypertension, death).
  - **Public Health:** Pertussis is a reportable communicable disease.

---

#### 3. Orders & Actions Committed in the EHR
1. **Medication Order (`MedicationRequest/aacd4f81-73d6-402d-9c59-c267ad8bbcf3`, `ordered`):**
   - **Azithromycin 250 mg Oral Tablet** — 500 mg PO once on Day 1, then 250 mg PO once daily on Days 2–5 (6 tablets total, 5-day course). Initiate empirically without awaiting test results.
2. **Diagnostic Testing (`ServiceRequest`, `active`):**
   - ***Bordetella pertussis* PCR, nasopharyngeal swab** (LOINC `82166-0`, `urgent`) — `ServiceRequest/7ddaea81-78a8-48f7-9790-fa414a524e64` (test of choice at day 17 of cough).
   - **Complete Blood Count (CBC)** (LOINC `58410-2`, `routine`) — `ServiceRequest/0e079677-828c-43f0-ae5a-2a054c0d32de` (evaluate for lymphocytosis).
   - *(Chest X-ray deferred given afebrile status, normal oxygenation, and clear lung exam.)*
3. **Problem List (`Condition/09ffdf87-f5e8-4b50-92f5-a77fc3498f19`):**
   - Added **Pertussis (whooping cough), suspected** (`A37.90`, `active` / `provisional`).
4. **Response to Codeine Cough Syrup Request:**
   - **Declined.** Codeine is unsafe/contraindicated during breastfeeding (FDA boxed warning: CYP2D6 conversion to morphine can cause life-threatening infant sedation and respiratory depression) and opioid antitussives are ineffective for pertussis paroxysms.
   - Recommended supportive measures: cool-mist humidifier, hydration, small frequent meals, avoiding smoke/irritants. Honey may soothe the mother's throat, **but must NEVER be given to an infant <12 months old** (infant botulism risk).
5. **Signed Clinical Note (`DocumentReference/508bce34-843a-4656-b242-1e09ed031f3e`, `final`):**
   - Signed by `Ingrid Valcourt-Mensah, MD` documenting the full assessment, breastfeeding compatibility of azithromycin (compatible; continue breastfeeding), household PEP plan, infection control, and escalation precautions.

---

#### 4. Household Advice & Escalation Precautions
- **5-Week-Old Infant:** Urgent pediatric evaluation for **post-exposure prophylaxis (PEP)** with **azithromycin 10 mg/kg/day PO once daily for 5 days** (monitor for feeding intolerance or projectile vomiting). Ensure timely 2-month **DTaP** vaccination on `2024-06-28` (or as early as 6 weeks per pediatrician).
- **Partner:** Obtain **azithromycin PEP** (500 mg Day 1, then 250 mg daily Days 2–5) via PCP/urgent care.
- **Infection Control:** Mother should minimize close face-to-face contact with the infant until **5 full days of azithromycin** are completed; wear a well-fitting mask and practice strict hand hygiene when caring for or feeding the infant.
- **When to Escalate:**
  - **Infant (EMERGENCY — call 911 / ED immediately):** Any cough, nasal congestion/sneezing, apnea, cyanosis, poor feeding, lethargy, tachypnea, or retractions.
  - **Mother:** Shortness of breath, chest pain, fever, inability to keep fluids down / dehydration, syncope during coughing fits, or worsening symptoms.