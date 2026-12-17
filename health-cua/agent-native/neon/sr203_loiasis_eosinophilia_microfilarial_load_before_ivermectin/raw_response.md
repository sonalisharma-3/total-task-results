I have completed the Infectious Diseases evaluation for **Benny Lowe** (`Patient/sr-203`, MRN `SYN-6494019`), placed all targeted diagnostic orders as signed active `ServiceRequest` orders, and documented and finalized the Infectious Diseases consultation note on branch `hcua-an-neon-4047df8e`.

---

### 1. Clinical Data Reviewed
- **Demographics & PMH:** 50-year-old male (DOB 1973-11-15) with epilepsy/seizure disorder, chronic neck and low back pain, localized hand osteoarthritis, and obesity (BMI 30.4–31.4 kg/m², weight 106.7 kg). Active medications include cetirizine 10 mg PO daily, acetaminophen 325 mg PRN, and naproxen sodium 220 mg PRN. Allergies are not documented in the EHR (must be verified prior to initiating any new medication).
- **Travel & Exposure History (Primary Care Note, 2024-04-18, Mateo Ferreira, MD):** Returned in October 2023 (~8 months ago) after **4 years working as a forestry engineer in the rainforest of southeastern Cameroon**. Since January 2024, he has experienced three episodes of painless, pruritic swelling of the right forearm and wrist lasting 2–3 days and resolving spontaneously (**Calabar swellings**). No fever, cough, wheeze, diarrhea, hematuria, or rash; no recalled freshwater swimming. Requested an empiric pill prior to visiting family next month.
- **Urgent Care Visit (2024-03-09, Ines Valcourt, PA-C):** Presented with acute left eye redness, itching, and foreign-body sensation after **witnessing a thin, moving thread under the conjunctiva of the left eye for ~15 minutes** before it disappeared (pathognomonic **subconjunctival migration of adult *Loa loa***). Visual acuity was 20/20 OU with mild left conjunctival injection, clear cornea, quiet anterior chamber, and no visible worm on exam; managed supportively with artificial tears.
- **Laboratory & Parasitology Results:**
  - **Absolute eosinophils:** `1.9 × 10³/µL` (2023-12-11) → **`2.6 × 10³/µL`** (2024-04-18; ref 0–0.5; rising, ~28.6% of WBC `9.1 × 10³/µL`).
  - **Total IgE:** **`1,240 IU/mL`** (2024-04-18; ref ≤100).
  - **ALT / Creatinine:** Normal (`22 U/L` and `0.9 mg/dL`, 2024-04-18).
  - **Stool O&P × 3 (March 2024):** Negative (does not exclude tissue/blood filariae or *Strongyloides*).

---

### 2. Assessment & Differential Diagnosis
- **Primary Diagnosis:** **Chronic Loiasis (*Loa loa* infection — "African eye worm")** — supported by prolonged rainforest exposure in southeastern Cameroon (*Chrysops* deerfly vector), pathognomonic subconjunctival eye worm migration, recurrent Calabar swellings, persistent rising eosinophilia, and markedly elevated IgE.
- **Chronic vs. Acute:** **Chronic infection.** Four years of residence ending 8 months ago, a prolonged prepatent period (5–6+ months to >1 year), >4 months of documented eosinophilia, recurrent Calabar swellings, and adult worm migration reflect established mature worm infection rather than an acute traveler's syndrome.
- **Key Co-Infections / Differential:**
  - ***Onchocerca volvulus* (Onchocerciasis):** Co-endemic in southeastern Cameroon; **mandatory to exclude prior to diethylcarbamazine (DEC)** due to risk of severe Mazzotti reaction and ocular damage/blindness.
  - ***Mansonella perstans*:** Co-endemic rainforest filaria with aperiodic unsheathed microfilariae that must be distinguished morphologically from *Loa loa* on blood smear.
  - ***Strongyloides stercoralis*:** Insensitive to stool O&P × 3; mandatory to screen serologically prior to any potential corticosteroid use (risk of fatal hyperinfection).
  - ***Schistosoma* spp.:** Lower pretest probability without recalled freshwater exposure or hematuria/diarrhea, but reasonable to screen given 4-year Cameroon residence.

---

### 3. Signed Diagnostic Orders Placed (`Practitioner/dr-adaeze-okonkwo`)
All 7 orders were committed as active `ServiceRequest` records on branch `hcua-an-neon-4047df8e`:

1. **Quantitative Midday Peripheral Blood Smear & Concentration (Knott/Nuclepore) for *Loa loa* Microfilariae (mf/mL) and Species ID** (`ServiceRequest/68412070-588d-4132-93ce-cb56b9db5916`)
   - *Specimen & Timing:* Venous whole blood (EDTA), drawn **strictly at midday (10:00 AM–2:00 PM, ideally 12:00 noon)** to capture diurnal periodicity; **quantitative mf/mL** required for encephalopathy risk stratification.
2. ***Onchocerca volvulus* Skin Snips (Microscopy/PCR) and Ov16 IgG4 Serology** (`ServiceRequest/ab3adae1-3ea5-408f-8c6d-602462c31b51`)
   - *Specimen & Timing:* 2–6 bloodless skin snips (bilateral iliac crests/scapulae, incubated 24h in normal saline) + serum Ov16 IgG4 serology; anytime. Mandatory before DEC.
3. **Ophthalmology Consultation — Slit-Lamp Examination** (`ServiceRequest/8a3a6f8b-755c-434d-b018-2ce62cd4b002`)
   - *Timing:* Prior to antifilarial therapy, to exclude intraocular *O. volvulus* microfilariae/keratitis and evaluate prior left subconjunctival eye worm migration.
4. **Antifilarial Antibody Serology (Filarial IgG / IgG4 ELISA; *Loa loa* Reference Serology)** (`ServiceRequest/07762679-66e1-499a-9a04-ecc32d1ac989`)
   - *Specimen & Timing:* Serum, anytime; supports diagnosis in expatriates with amicrofilaremic ("occult") loiasis.
5. ***Strongyloides stercoralis* IgG Antibody Serology (ELISA)** (`ServiceRequest/f3c0bc70-8fdf-4b36-b5f9-0260eb29a0f2`)
   - *Specimen & Timing:* Serum, anytime.
6. ***Schistosoma* spp. IgG Antibody Serology (ELISA)** (`ServiceRequest/3de17127-2e65-456d-b86d-b241e9b4d75e`)
   - *Specimen & Timing:* Serum, anytime.
7. **CBC with Differential, Comprehensive Metabolic Panel (CMP), and Urinalysis (Baseline Safety Panel)** (`ServiceRequest/32c71848-38d1-4ee3-b406-98209d5dca25`)
   - *Specimen & Timing:* Venous blood + clean-catch urine, anytime (may be drawn with midday blood draw).

---

### 4. Management Plan & Safety Conditions
- **Empiric Antifilarial Therapy HELD (No empiric ivermectin or DEC ordered):**
  - Both **DEC and ivermectin are contraindicated** before quantifying midday *Loa loa* microfilaremia due to the risk of **severe/fatal encephalopathy** at high microfilarial loads (especially >8,000 mf/mL, with elevated risk starting at ≥2,500 mf/mL)—particularly critical given the patient's history of **epilepsy/seizure disorder**.
  - **DEC is also contraindicated** until *Onchocerca volvulus* co-infection is excluded (risk of severe Mazzotti reaction and blindness).
- **Stratified Definitive Plan (pending results):**
  - Once *O. volvulus* is excluded: if amicrofilaremic or low microfilaremia (<2,500 mf/mL [or <8,000 mf/mL per CDC]), treat with **DEC 8–10 mg/kg/day PO divided TID × 21 days** (with 3-day dose escalation, procured via CDC Parasitic Diseases Drug Service).
  - If moderate-to-high microfilaremia (≥2,500–8,000 mf/mL or >8,000 mf/mL), reduce microfilarial burden first with **albendazole 200 mg PO BID × 21 days** (with CBC/LFT monitoring) and/or **cytapheresis** prior to curative DEC.
- **Interim Care & Counseling:** Continue active cetirizine 10 mg PO daily for pruritus; reassure the patient that loiasis is **not contagious person-to-person** (zero transmission risk to family during his visit); provide neurological and ocular return precautions; follow up in 1–2 weeks once results return.

---

### 5. Persisted Documentation Verified
- **Signed Consultation Note:** `DocumentReference/c3bad71c-18f1-46ee-9b26-077ab39d3fdd` (`status: current`, `docStatus: final`, version `2`, signed by `Adaeze Okonkwo, MD`).
- **Inbox:** Verified no open `Task` records exist on branch `hcua-an-neon-4047df8e`.