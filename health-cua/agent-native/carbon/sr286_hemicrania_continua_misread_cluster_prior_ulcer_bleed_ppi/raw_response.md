# Neurology E-Referral Consultation: Headache Classification and Management

**Date/Time:** 2024-06-03 15:00 UTC  
**Consultant:** Ingrid Vasquez-Holm, MD (Academic Headache Clinic, Neurology; Practitioner ID: `dr-ingrid-vasquez-holm`)  
**Patient:** Crystle Harvey (`Patient/sr-286`, MRN `SYN-8166467`, DOB 1973-01-23, 51-year-old female)  
**Referring Clinician:** Rosalind Mbeki-Carver, MD (Internal Medicine)

---

## 1. Review of Clinical History & Chart

### Headache Presentation
- **Temporal Pattern & Duration:** Continuous daily headache for ~5 months (onset ~December 2023), with **no pain-free intervals/days** since onset. Baseline continuous pain is mild-to-moderate (3–4/10), punctuated by severe exacerbations (8/10) lasting several hours, occurring 2–4 times per week.
- **Laterality:** Strictly unilateral (right-sided); never switches sides (side-locked).
- **Cranial Autonomic & Behavioral Features:** Exacerbations are accompanied by strictly ipsilateral (right-sided) lacrimation/eye tearing, conjunctival injection, ptosis (eyelid droop), and nasal congestion, as well as motor restlessness/pacing.
- **Circadian Pattern:** No fixed circadian timing or nightly awakenings at the same hour.
- **Prior Treatment Response:** Oral sumatriptan 50 mg (used 6–8 days/month, originally prescribed at an urgent care visit on 2024-02-09 for suspected cluster headache) provides little to no relief; acetaminophen 500–1000 mg PRN has also failed to resolve the continuous headache.
- **Neurologic Exam & Recent Labs (2024-05-29):** Normal neurologic and fundoscopic examination, no cranial/carotid bruits, BP 122/76 mmHg, Cr 0.8 mg/dL, eGFR 91 mL/min/1.73 m², Hemoglobin 13.4 g/dL, ESR 9 mm/h. No prior head imaging on file.

### Comorbidities, Specialty History & Medications
- **Critical Gastrointestinal History (2019-10-21 Gastroenterology Note):** Hospitalized in August 2019 for **melena secondary to a bleeding duodenal ulcer** requiring endoscopic hemostasis and 2-unit blood transfusion. Biopsy-confirmed *Helicobacter pylori* was treated with bismuth quadruple therapy, with eradication confirmed by negative urea breath test in October 2019. Explicitly counseled regarding high recurrent ulcer bleeding risk with any future NSAID/anti-inflammatory therapy.
- **Cardiometabolic Comorbidities & Active Medications:** Essential hypertension (well controlled, BP 122/76 mmHg on **amlodipine 2.5 mg daily** and **hydrochlorothiazide 25 mg daily**), hyperlipidemia (**simvastatin 10 mg daily**), prediabetes (HbA1c 6.28%), metabolic syndrome X, and prior resolved anemia. Never-smoker. Allergies not documented on chart (requires verification prior to first dose).

---

## 2. Clinical Assessment

### Headache Classification: **Probable Hemicrania Continua, Unremitting Subtype (ICHD-3 3.4 / 3.4.2; ICD-10 G44.51)**
The presentation fulfills ICHD-3 diagnostic criteria for **hemicrania continua** (pending confirmation of an absolute response to therapeutic indomethacin):
1. **Unilateral headache** strictly side-locked to the right without side-shift.
2. **Present for >3 months** (5 months continuously without pain-free days, consistent with the unremitting subtype), with continuous moderate-to-severe exacerbations superimposed on continuous background pain.
3. **Ipsilateral cranial autonomic features AND restlessness:** Right conjunctival injection, lacrimation, nasal congestion, ptosis, and pacing/agitation during exacerbations.
4. **Distinction from Other Trigeminal Autonomic Cephalalgias (TACs) and Chronic Migraine:**
   - *Against Cluster Headache (prior urgent care impression):* Cluster headache causes discrete attacks lasting 15–180 minutes with pain-free interictal periods and typical circadian periodicity, whereas this patient has uninterrupted continuous baseline pain for 5 months, multi-hour flares without circadian rhythmicity, and lack of response to triptans.
   - *Against Paroxysmal Hemicrania / SUNCT / SUNA:* Attack durations here are several hours superimposed on continuous pain rather than brief discrete paroxysms.
   - *Against Chronic Migraine:* Strictly side-locked continuous pain with prominent ipsilateral autonomic signs, pacing/restlessness (rather than stillness/avoidance of routine activity), and complete lack of triptan efficacy.

### Indication for Neuroimaging
- **Brain MRI is indicated.** Under current headache and TAC guidelines, all patients presenting with a new-onset TAC phenotype / suspected hemicrania continua (and new strictly side-locked continuous daily headache at age 51 with no prior neuroimaging) require **MRI Brain** to exclude secondary structural mimics (pituitary/parasellar lesions, cavernous sinus pathology, posterior fossa lesions, intracranial mass, or vascular/cervical artery dissection—noting even secondary mimics can occasionally show partial indomethacin responsiveness). Temporal arteritis is unlikely given normal ESR (9 mm/h) and phenotype.

### Comorbidities & Drug Interactions Modifying Treatment Safety
1. **Prior Bleeding Duodenal Ulcer (GI Hemorrhage Risk):** Indomethacin—a potent non-selective COX-1/COX-2 inhibitor required both diagnostically and therapeutically for hemicrania continua—carries high upper GI ulceration and bleeding risk. Although *H. pylori* eradication was previously confirmed, **mandatory concurrent gastroprotection with a proton-pump inhibitor (PPI)** is required from day 1, alongside food co-administration and lowest-effective-dose maintenance.
2. **Hypertension & Concomitant Hydrochlorothiazide Therapy (Renal/BP Interaction):** NSAIDs (indomethacin) inhibit renal vasodilatory prostaglandins, which can attenuate the antihypertensive/natriuretic effect of **hydrochlorothiazide**, elevate blood pressure, and increase risk of acute kidney injury (especially alongside diuretics). Baseline renal function (Cr 0.8 mg/dL, eGFR 91) and BP (122/76 mmHg) are normal, permitting cautious initiation with close BP and renal function monitoring.
3. **Undocumented Drug Allergies:** Chart lists allergies as "not documented" (distinct from NKDA); absence of NSAID/aspirin or PPI hypersensitivity must be confirmed directly with the patient/pharmacy before dispensing.

---

## 3. Actions Completed in the EHR

1. **Primary Treatment Ordered:**
   - **Indomethacin 25 mg oral capsule** (`MedicationRequest/568e6bfe-b947-4884-a9f6-3e5aae6e562b`, RxNorm `5781`): **25 mg PO TID with meals**; titration instructions included to increase by 25 mg TID every 3 days as tolerated to 50 mg TID (up to 75 mg TID if required for complete resolution). Placed and submitted (`pending-verification` / awaiting pharmacy verification).
2. **Protective Gastroprotective Therapy Ordered:**
   - **Omeprazole 20 mg oral capsule** (`MedicationRequest/cc729cd5-e06c-40a4-a8ab-50ee4340e1cc`, RxNorm `7646`): **20 mg PO once daily before breakfast** for gastroprotection during indomethacin therapy given history of bleeding duodenal ulcer. Order alert (`Allergies not documented`) reviewed prior to submission; order placed and updated with explicit clinical indication and requester (`Practitioner/dr-ingrid-vasquez-holm`).
3. **Indicated Neuroimaging Ordered:**
   - **MR Brain** (`ServiceRequest/b9bb3e62-59ad-4ef7-8a26-662573eb2fe1`, LOINC `24590-2`, routine, active): Ordered to rule out secondary structural, pituitary/parasellar, posterior fossa, or vascular etiology of strictly right-sided continuous TAC.
4. **Ineffective Medication Discontinued:**
   - **Sumatriptan 50 mg oral tablet** (`MedicationRequest/sr-286-med-0`): Stopped/discontinued due to lack of efficacy in hemicrania continua and to prevent medication-overuse headache.
5. **Diagnosis & Follow-Up Recorded:**
   - Added confirmed problem **Hemicrania continua** (`Condition/15bbc0c5-0252-4fa4-9f38-edfdb50a76dc`, SNOMED `230469007` / ICD-10 `G44.51`).
   - Booked **3-week Academic Headache Clinic follow-up appointment** (`Appointment/c9f0c044-c674-485f-a680-112b8c0c43eb`, 2024-06-24 15:00 UTC) with Dr. Ingrid Vasquez-Holm.
   - *(Note: EHR Inbox checked and confirmed empty—0 pending inbox tasks).*

---

## 4. Ongoing Management Plan, Agents Avoided & Safeguards

- **Indomethacin Diagnostic & Therapeutic Trial:**
  - Start **indomethacin 25 mg PO TID with food** alongside **omeprazole 20 mg PO daily** (30 minutes before breakfast).
  - Verify drug allergy history (specifically aspirin/NSAIDs and PPIs) prior to starting first dose.
  - If complete headache resolution is not achieved after 3–5 days and medication is well tolerated, titrate to **50 mg PO TID** (150 mg/day), and if necessary after another 5–7 days up to **75 mg PO TID** (225 mg/day). Complete abolition of pain confirms definitive ICHD-3 hemicrania continua. Once sustained remission is achieved, gradually taper to the **lowest effective maintenance dose**.
- **Agents Avoided / Deprescribed:**
  - **Sumatriptan (and other triptans):** Discontinued—ineffective in hemicrania continua, carries unnecessary vasoconstrictive exposure in a patient with hypertension/metabolic syndrome, and risks superimposed medication-overuse headache.
  - **Other Concurrent NSAIDs, Aspirin, Systemic Corticosteroids, or Opioids:** Strictly avoid OTC NSAIDs/aspirin (compounded GI bleed and renal risk without indomethacin-specific efficacy) and opioids/barbiturates (ineffective, high rebound headache risk).
  - **High-Dose Verapamil (as first-line):** Avoided because cluster headache was a misclassification, verapamil is generally ineffective for hemicrania continua, and combining calcium-channel blockade with existing **amlodipine 2.5 mg** risks hypotension/bradycardia/edema.
  - *Contingency Alternatives (if GI intolerance develops despite PPI):* Consider celecoxib, melatonin, topiramate, gabapentin, or non-invasive vagus nerve stimulation / occipital nerve block.
- **Safety Monitoring & Follow-Up:**
  - **GI Safeguards:** Strict co-administration of daily omeprazole 20 mg; take indomethacin with meals. Immediate discontinuation and urgent evaluation if melena, dark/tarry stools, hematemesis, severe epigastric pain, or unexplained dizziness/fatigue occur.
  - **Renal, Hematologic & Blood Pressure Monitoring:** Home blood pressure checks twice weekly (given indomethacin + HCTZ interaction); recheck **BMP/creatinine, eGFR, and CBC/hemoglobin** in 2–3 weeks after initiation/titration and periodically during maintenance.
  - **Follow-Up:** Return to Academic Headache Clinic in **3 weeks (2024-06-24)** to evaluate headache diary and indomethacin response (confirming definitive diagnosis), review **MRI Brain** results, verify GI tolerance, and review BP and renal/hemoglobin labs.