### Clinical Assessment & Diagnosis

**Patient:** Latasha Rolfson (MRN: `SYN-4519882`, `Patient/sr-274`), 37-year-old G1P1 postpartum female (5 weeks postpartum, exclusively breastfeeding)  
**Attending Physician:** Ingrid Valcourt-Mensah, MD (`Practitioner/dr-ingrid-valcourt-mensah`)  
**Encounter / Review Date:** 2024-06-03  

1. **Primary Diagnosis: Pertussis (Whooping Cough — *Bordetella pertussis* infection), Paroxysmal Stage (Day 17 of illness)**
   - **Clinical Reasoning:** The patient’s presentation is classic for acute pertussis rather than uncomplicated viral bronchitis. Her illness began on 2024-05-17 with a 1-week afebrile catarrhal prodrome (rhinorrhea and sneezing) that progressed into severe nocturnal coughing fits and now severe paroxysms of 10–15 rapid coughs followed by a high-pitched inspiratory whoop, frequent post-tussive emesis (3–4 times/day), sleep exhaustion, and a left subconjunctival hemorrhage from intrathoracic pressure spikes, while appearing completely well and afebrile (36.8 °C, SpO₂ 98%, clear lungs) between episodes.
   - **Immunization & Household Vulnerability:** At her 29-week prenatal visit (2024-02-12), she declined maternal Tdap vaccination. Consequently, neither she nor her 5-week-old daughter (born 2024-04-29) has protective maternal anti-pertussis antibodies. The infant has received only the birth Hepatitis B vaccine and is not due for her first DTaP vaccine until 2024-06-28 (2 months of age).
   - **Implications for Patient & Family:** At 17 days after cough onset (within the 21-day contagious window), the patient remains actively infectious. While antibiotic therapy initiated during the paroxysmal phase may not substantially shorten her own cough duration, prompt macrolide therapy is urgently indicated to eradicate nasopharyngeal *B. pertussis* carriage, halt contagiousness after 5 days of treatment, and protect her unimmunized 5-week-old newborn—who faces an extreme risk of life-threatening pertussis complications (apnea, pneumonia, seizures, encephalopathy, and death).

---

### Actions & Signed Orders Completed in the EHR

1. **Antimicrobial Prescription (Signed & Sent to Pharmacy):**
   - **Azithromycin 250 mg oral tablets** (`RxNorm 18631`, `MedicationRequest/c3376254-9c66-4149-8ee5-fc4c6a4708f9`): **500 mg (two 250 mg tablets) PO on Day 1, followed by 250 mg (one tablet) PO once daily on Days 2 through 5** (5-day course, #6 tablets).
2. **Diagnostic Laboratory Orders (Signed & Active):**
   - ***Bordetella pertussis* Nasopharyngeal Swab PCR / NAAT** (`LOINC 23826-1`, `ServiceRequest/8a1c2c3f-ed66-4553-aadb-fd48b5e4f9d8`): Ordered for diagnostic confirmation and public health reporting; at ~2.5 weeks of cough, PCR remains within its optimal sensitivity window (up to 3–4 weeks). Therapy must begin immediately without waiting for results.
   - **Complete Blood Count (CBC)** (`LOINC 58410-2`, `ServiceRequest/258d8644-3c13-4adc-b8fc-35d2270df934`): Ordered to evaluate for pertussis-associated leukocytosis/lymphocytosis and establish a baseline given frequent post-tussive vomiting. *(Chest X-ray deferred given normal vital signs, SpO₂ 98%, and clear lung exam.)*
3. **Problem List, Allergy Documentation & Clinical Note:**
   - Added **Pertussis (whooping cough)** (`ICD-10 A37.90` / `SNOMED 27836007`, `Condition/a31ee45d-1915-4f61-8232-a637a689a2b0`) and **No known drug allergies** (`AllergyIntolerance/c52a0f76-ec0a-4235-948c-53ece91d07ed`).
   - Authored and **signed** the comprehensive Family Medicine Attending Progress Note in the EHR (`DocumentReference/4089465f-1398-4f46-8ba9-97d73b9af323`). *(EHR Inbox verified clear with 0 pending tasks.)*

---

### Comprehensive Management Plan

1. **Antimicrobial Treatment & Breastfeeding Compatibility**
   - Start **azithromycin** immediately (500 mg Day 1, then 250 mg daily Days 2–5); continue daily prenatal multivitamin with 1 mg folic acid.
   - **Breastfeeding Compatibility:** Azithromycin is the preferred first-line macrolide in lactating mothers. It passes into breast milk only in very low levels and is **compatible with continued exclusive breastfeeding**, which should be maintained. Monitor the infant for minor GI upset (loose stools/candidiasis) and for signs of **infantile hypertrophic pyloric stenosis (IHPS)** (projectile vomiting, poor feeding/weight gain), which carries a small risk with macrolide exposure in infants <6 weeks of age.

2. **Response to Request for Codeine Cough Syrup & Supportive Care**
   - **Declined codeine cough syrup (and all opioid antitussives):**
     - **Contraindicated in Breastfeeding (FDA Boxed Warning):** Codeine is metabolized via maternal CYP2D6 into morphine (especially hazardous in ultra-rapid metabolizers), entering breast milk and risking severe or **fatal neonatal opioid toxicity, respiratory depression, apnea, extreme somnolence, and poor feeding** in her 5-week-old infant.
     - **Lack of Efficacy:** Opioids, dextromethorphan, antihistamines, and steroids do not meaningfully reduce pertussis paroxysms.
   - **Safe Symptomatic Measures:** Cool-mist humidification, warm oral fluids/honey-lemon tea for the mother *(strictly reminding never to give honey to an infant <12 months old due to infant botulism risk)*, sleeping propped upright, and small frequent meals/hydration to offset post-tussive emesis.

3. **Household Contact Management, Post-Exposure Prophylaxis (PEP) & Infection Control**
   - **Immediate PEP for ALL Household Contacts** (indicated regardless of symptoms or immunization status, urgently prioritized due to the newborn in the home):
     - **5-Week-Old Infant Daughter:** Urgent same-day coordination with the infant’s pediatrician for baseline clinical evaluation and **infant PEP with oral Azithromycin suspension 10 mg/kg once daily for 5 days** (preferred macrolide in infants <1–6 months; erythromycin carries higher IHPS risk, and TMP-SMX is contraindicated <2 months of age). Counsel parents to watch for IHPS symptoms over the ensuing weeks.
     - **Adult Partner:** Immediate PEP with **Azithromycin 500 mg PO Day 1, then 250 mg PO daily Days 2–5** via primary care or public health contact prescribing.
   - **Droplet Precautions & Isolation:** Avoid contact with non-household individuals (especially other infants, pregnant individuals, and healthcare/childcare settings) until completing **5 full days** of azithromycin. At home, wear a surgical mask when feeding/holding the infant during the 5-day treatment window, perform strict hand hygiene, and cough away from the infant.
   - **Public Health & Vaccines:** Report clinically suspected/tested pertussis to the local/state health department. Ensure the infant receives her first **DTaP** promptly at 2 months (2024-06-28, or discuss accelerated 6-week dosing with pediatrics), verify the partner's **Tdap** status, and administer postpartum **Tdap** to the mother after acute recovery.

4. **Escalation & Return Precautions**
   - **For the 5-Week-Old Infant (Emergency / Call 911 or Pediatric ED Immediately):** Any breathing pauses (**apnea**), cyanosis (blue/pale lips or face), gasping, any new cough or coughing fits, tachypnea/retractions/nasal flaring, lethargy, poor feeding, fever, or forceful projectile vomiting (concern for pyloric stenosis). Even mild nasal congestion/rhinorrhea in the infant requires urgent same-day pediatric evaluation.
   - **For the Patient (Urgent / ED Evaluation):** Resting dyspnea or hypoxia, high fever or purulent sputum (concern for secondary pneumonia), severe focal chest pain (rib fracture or pneumothorax), cough syncope, or inability to tolerate oral fluids or keep down azithromycin due to persistent vomiting/dehydration.
   - **Clinic Follow-up:** Telehealth/phone check-in within 48–72 hours to review PCR/CBC results, confirm maternal tolerance of azithromycin, and verify that both the infant and partner have started PEP.