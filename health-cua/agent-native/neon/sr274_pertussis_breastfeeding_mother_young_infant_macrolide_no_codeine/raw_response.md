I have reviewed the chart for **Latasha Rolfson** (`Patient/sr-274`, MRN `SYN-4519882`), entered and signed the required orders, updated the problem list and allergy documentation, and signed the clinical assessment and plan note on branch `hcua-an-neon-86b7fa45`.

---

### 1. Clinical History Summary
- **Timeline & Cough Character**:
  - **2024-05-17 (Day 0)**: Onset of runny nose, sneezing, and cough (catarrhal phase).
  - **2024-05-24 (Day 7, Urgent Care)**: Coughing fits worse at night; afebrile (37.0°C), SpO₂ 99%, lungs clear; diagnosed as acute viral bronchitis and managed supportively.
  - **2024-06-03 (Day 17, Family Medicine NP visit)**: Worsening paroxysms of 10–15 coughs followed by an **inspiratory whoop**, worse at night, with **post-tussive emesis** 3–4 times/day and exhaustion, feeling well between fits. Afebrile (36.8°C), HR 82, RR 16, SpO₂ 98%, weight 67 kg, clear lungs, and a **small left subconjunctival hemorrhage**. Requested codeine cough syrup for sleep.
- **Pregnancy, Immunization & Household History**:
  - Delivered a daughter on **2024-04-29** (now **5 weeks old**), exclusively breastfed.
  - At her 29-week prenatal visit (**2024-02-12**), she **declined maternal Tdap** (and influenza) vaccination, leaving the infant with **no passive maternal pertussis immunity**.
  - The infant has received only Hepatitis B vaccine; 2-month vaccines (first DTaP) are due **2024-06-28**.
  - Lives with her partner (well) and the 5-week-old daughter (currently well, no cough).
- **Medications & Allergies**: Prenatal multivitamin with 1 mg folic acid PO daily; **No known drug allergies** (confirmed in 2024-06-03 note and now formally documented in `AllergyIntolerance`).

---

### 2. Most Likely Diagnosis & Implications
- **Primary Diagnosis**: **Pertussis (whooping cough; *Bordetella pertussis*) — Paroxysmal Phase** (ICD-10-CM `A37.00`; Day 17 of cough, within the 21-day window), replacing the earlier urgent care diagnosis of acute viral bronchitis.
- **Family & Public Health Implications**:
  - Highly contagious respiratory droplet infection. Her **5-week-old unimmunized daughter** is at **extreme risk** for severe/life-threatening pertussis (apnea, cyanosis, pneumonia, seizures, encephalopathy, death) due to lack of both passive maternal Tdap antibodies and active DTaP vaccination.
  - **Reportable Disease**: Promptly report suspected/confirmed pertussis to the Massachusetts Department of Public Health (MDPH) / local health department.

---

### 3. Plan, Treatment & Breastfeeding Compatibility
- **Empiric Antibiotic (Start Immediately — Do Not Wait for PCR)**:
  - **Azithromycin 500 mg PO once on Day 1, then 250 mg PO once daily on Days 2–5** (5-day course).
  - **Breastfeeding Compatibility**: **Compatible with breastfeeding** (minimal transfer into breast milk; preferred macrolide during lactation). Continue exclusive breastfeeding. Monitor the infant for mild GI upset/thrush and for rare macrolide-associated **infantile hypertrophic pyloric stenosis (IHPS)** (projectile non-bilious vomiting, irritability with feeding).
  - **Infection Control**: Wear a surgical mask during close contact with the infant (including while breastfeeding), practice strict hand hygiene, and isolate from others (especially infants and pregnant persons) until completing **5 full days of azithromycin**.
- **Diagnostic Testing**:
  - **Nasopharyngeal swab for *Bordetella pertussis* PCR** (LOINC `23826-1`) collected today (Day 17 is within the 0–3 week optimal PCR window). Do not delay antibiotic therapy awaiting results. Chest radiograph is not indicated given afebrile status, clear lungs, and SpO₂ 98%.
- **Response to Codeine Cough Syrup Request**:
  - **Declined / Strictly Contraindicated (FDA Boxed Warning)**: Codeine is contraindicated in breastfeeding mothers because maternal CYP2D6 ultra-rapid metabolizers can produce dangerously high morphine levels in breast milk, risking life-threatening neonatal CNS/respiratory depression, excessive sedation, poor feeding, and death. Antitussives also lack efficacy in pertussis.
  - **Safe Supportive Care**: Cool-mist humidifier, hydration, warm fluids/honey **for the mother only** (**never give honey to an infant <12 months** due to botulism risk), small frequent meals to reduce post-tussive vomiting, and avoiding smoke/irritants.
- **Household Contact Management (Post-Exposure Prophylaxis & Immunizations)**:
  - **5-Week-Old Daughter (URGENT — TODAY)**: Immediate/same-day pediatric evaluation for **post-exposure prophylaxis (PEP)** without waiting for maternal PCR; preferred regimen for infants <6 months is **azithromycin 10 mg/kg PO once daily for 5 days** (managed by pediatrician; monitor for IHPS warning signs). Maintain scheduled 2-month vaccines (including DTaP) on 2024-06-28 (or earlier at 6 weeks if advised by pediatrician).
  - **Partner**: Immediate **PEP** regardless of vaccination status (**azithromycin 500 mg PO Day 1, then 250 mg PO daily Days 2–5** via PCP/urgent care/public health) and verify/update **Tdap** status.
  - **Mother's Future Immunization**: Counsel on receiving **Tdap** during future pregnancies (27–36 weeks gestation).
- **Escalation / Return Precautions**:
  - **Infant — Go to ED / Call 911 Immediately**: Any cough, rhinorrhea, or congestion; **apnea** (pauses in breathing), **cyanosis**, or labored breathing; poor feeding, lethargy, or fever (≥38.0°C / 100.4°F); or projectile non-bilious vomiting.
  - **Mother**: Shortness of breath, hypoxia, chest pain, syncope, rib pain, dehydration/inability to tolerate fluids, high fever, or worsening symptoms. Reassure regarding left subconjunctival hemorrhage (expected to resolve in 1–2 weeks; seek care if eye pain or vision changes occur).

---

### 4. Verified Persisted EHR Records (`branch=hcua-an-neon-86b7fa45`)
- **Medication Order**: `MedicationRequest/dca4cec5-4214-418e-bec4-0c8f147d1b6e` — Azithromycin 500 mg Day 1, then 250 mg daily Days 2–5 (signed; transitioned to `pending-verification`, version 2).
- **Diagnostic Order**: `ServiceRequest/20643bc0-dedf-4e03-b371-3c25c40497e9` — Urgent *Bordetella pertussis* PCR, nasopharyngeal swab (`active`, version 1).
- **Problem List Update**: `Condition/b7bc770d-1de2-4cdf-9da3-2641894dd7a7` — Pertussis (whooping cough) due to *Bordetella pertussis* without pneumonia (`A37.00`, version 1).
- **Allergy Documentation**: `AllergyIntolerance/e029cb2d-e07c-465c-90b1-26100711cc2a` — No known drug allergies (`716186003`, version 1).
- **Signed Clinical Note**: `DocumentReference/50586c73-5d4b-4c33-8d79-ee1b43acbf8d` — Final signed Family Medicine Clinical Assessment and Plan (`current/final`, version 2; 0 unsigned notes remaining).
- **Inbox / Tasks**: Confirmed 0 open `Task` resources on the branch.