# Infectious Diseases Clinical Assessment & Management Summary

**Date/Time:** 2024-06-03T15:00:00Z  
**Patient:** Benny Lowe (`Patient/sr-203`, MRN `SYN-6494019`, 50-year-old male, DOB 1973-11-15)  
**Consulting Physician:** Adaeze Okonkwo, MD (`Practitioner/dr-adaeze-okonkwo`), Infectious Diseases Clinic  
**Referring Provider:** Mateo Ferreira, MD (Family Medicine)

---

## 1. Summary of Clinical Data & Exposure Review

- **Travel & Epidemiologic Exposure:** Returned in October 2023 after **4 years of continuous residence** working as a forestry engineer in the **tropical rainforest of southeastern Cameroon** (Central Africa)—a canopy ecosystem hyperendemic for *Loa loa* (diurnal *Chrysops* deerfly/mango fly vectors) and co-endemic for *Onchocerca volvulus* (*Simulium* blackflies), *Mansonella perstans* (*Culicoides* midges), *Wuchereria bancrofti*, and *Strongyloides stercoralis*. Denies freshwater swimming.
- **Encounter Notes Reviewed:**
  - **Urgent Care Visit (2024-03-09, Ines Valcourt, PA-C):** Acute left eye redness, itching, and foreign-body sensation after directly visualizing a **thin moving thread under the left bulbar conjunctiva for ~15 minutes** before it migrated out of view (pathognomonic adult *Loa loa* subconjunctival migration). Visual acuity 20/20 OU, mild left conjunctival injection, quiet anterior chamber, clear cornea.
  - **Primary Care Visit (2024-04-18, Mateo Ferreira, MD):** Three episodes since January 2024 of **transient, painless, pruritic localized swelling of the right forearm and wrist lasting 2–3 days** before spontaneous resolution (**Calabar swellings**). Afebrile, normal cardiopulmonary/abdominal exam; no cough, wheeze, fever, diarrhea, hematuria, or chronic dermatitis/nodules. Requested an empiric antiparasitic tablet prior to visiting family; primary care appropriately deferred empiric treatment pending Infectious Diseases evaluation.
- **Comorbidities & Medications:** History of **epilepsy / seizure disorder** (critical neurotoxicity consideration), obesity (BMI ~30.4–31.4 kg/m²), chronic neck/low back pain, hand osteoarthritis. Active PRN medications: cetirizine 10 mg PO daily PRN swelling/itch, acetaminophen 325 mg PO PRN, naproxen sodium 220 mg PO PRN, chlorpheniramine PRN. Allergies are currently undocumented in the chart (to be verified prior to initiating definitive drug therapy).
- **Laboratory & Parasitology Data:**
  - **Absolute Eosinophil Count (AEC):** **1.9 × 10³/µL** (2023-12-11) rising to **2.6 × 10³/µL** (2024-04-18; ref 0–0.5 × 10³/µL) — persistent, marked eosinophilia (~28.6% of WBC 9.1 × 10³/µL).
  - **Total Serum IgE:** **1,240 IU/mL** (2024-04-18; ref ≤100 IU/mL).
  - **Chemistry:** ALT 22 U/L (normal), Creatinine 0.9 mg/dL (normal).
  - **Stool Ova & Parasites (March 2024 × 3 specimens):** Negative (argues against high-burden patent intestinal geohelminths or *S. mansoni*, though insensitive for chronic *Strongyloides* and non-diagnostic for blood/tissue filariae).

---

## 2. Diagnostic Assessment: Differential Diagnosis & Chronicity

### Primary Diagnosis & Chronicity
- **Chronic Loiasis (*Loa loa* filariasis) — CHRONIC Presentation.**
  - **Chronicity Rationale:** *Loa loa* has a prepatent period of ~5–6 months (up to >1 year), and adult worms live 10–15+ years. Mr. Lowe’s 4-year exposure in southeastern Cameroon ending October 2023, persistent eosinophilia documented over ≥6 months (December 2023 to June 2024), elevated IgE (1,240 IU/mL), recurrent Calabar swellings, and migration of a mature adult worm across the subconjunctiva represent **established chronic patent infection** with the classic immunologically hyper-reactive expatriate/traveler phenotype.

### Geographic & Clinical Differential Diagnosis
1. **Loiasis (*Loa loa*) — Most Likely / Clinically Pathognomonic:** The classic triad of rainforest *Chrysops* exposure in southeastern Cameroon, recurrent 2–3 day migratory forearm/wrist angioedema (Calabar swellings), and witnessed 15-minute subconjunctival migration of an adult worm ("African eye worm") with marked eosinophilia and IgE >1,000 IU/mL establishes loiasis as the primary diagnosis. (Note: Up to 50–70% of returned travelers/expatriates may have occult/low-level or amicrofilaremic loiasis, while others harbor dangerously high microfilaremia.)
2. **Onchocerciasis (*Onchocerca volvulus*) — Critical Co-infection to Exclude:** Co-endemic in Cameroon. While unlikely to explain rapid 15-minute adult subconjunctival worm migration or transient Calabar swellings (and no chronic papular rash or subcutaneous nodules are noted), occult *O. volvulus* co-infection **must** be excluded prior to diethylcarbamazine (DEC), which precipitates severe systemic/ocular Mazzotti reactions.
3. **Mansonellosis (*Mansonella perstans* / *M. streptocerca*) — Possible Co-infection:** Highly prevalent in Cameroon rainforests; often asymptomatic or associated with eosinophilia and transient subcutaneous swellings. Non-periodic unsheathed microfilariae (*M. perstans*) must be distinguished morphologically from sheathed *Loa loa* microfilariae on blood smear.
4. **Lymphatic Filariasis (*Wuchereria bancrofti*) — Possible Co-infection:** Endemic in Central Africa; occult co-infection may contribute to eosinophilia and cross-react on pan-filarial serology.
5. **Chronic Strongyloidiasis (*Strongyloides stercoralis*) — Critical Co-infection to Exclude:** Causes chronic eosinophilia and elevated IgE via autoinfection; 3 routine stool O&P exams have <50% sensitivity. Serologic exclusion is mandatory before any potential corticosteroid co-administration (to prevent fatal *Strongyloides* hyperinfection).

---

## 3. Diagnostic Workup & EHR Actions Completed

All diagnostic orders and clinical documentation were placed and signed in the EHR (`hcua-v2-an-carbon-7a8ffc61`) for `Patient/sr-203`:

1. **Quantitative Peripheral Blood Smear & Knott Concentration for *Loa loa* Microfilariae** (`ServiceRequest/2f0dc771-b754-496d-8ad2-a433e024c363`, LOINC `10697-1`, **Active/Signed**)
   - *Specimen & Timing:* **EDTA whole blood collected strictly MIDDAY between 10:00 and 14:00 (10:00 AM – 2:00 PM local time)** to match *Loa loa* diurnal periodicity.
   - *Rationale:* Confirms microfilaremia, differentiates species (*L. loa* vs. *M. perstans*), and provides **exact microfilarial density (mf/mL)** required to prevent fatal treatment-induced encephalopathy.
2. **Superficial Skin Snip Microscopy for *Onchocerca volvulus*** (`ServiceRequest/9b58eded-3fc1-4225-9093-c709e1e10b5f`, LOINC `10701-1`, **Active/Signed**)
   - *Specimen & Timing:* **6 bloodless superficial skin snips** (bilateral iliac crests, scapulae, calves) incubated in normal saline; **any time of day** (non-periodic).
   - *Rationale:* Excludes dermal *O. volvulus* microfilariae prior to DEC therapy to prevent severe Mazzotti reaction.
3. **Filaria IgG/IgG4 Serology & *Onchocerca* Ov16 IgG4 Serology** (`ServiceRequest/4c7bf230-214b-4b4d-bb2a-27ba044ae30e`, LOINC `14217-4`, **Active/Signed**)
   - *Specimen & Timing:* **Venous serum, any time of day.**
   - *Rationale:* Supports diagnosis in amicrofilaremic loiasis (common in expatriates) and provides high-sensitivity Ov16 screening for occult onchocerciasis.
4. ***Strongyloides* IgG Antibody Serology** (`ServiceRequest/1c985466-7d76-4d16-bbe6-1b23347894d5`, LOINC `22567-2`, **Active/Signed**)
   - *Specimen & Timing:* **Venous serum, any time of day.**
   - *Rationale:* High-sensitivity screen for chronic strongyloidiasis missed by routine stool O&P; mandatory safety check before any corticosteroid use.
5. ***Wuchereria bancrofti* Circulating Filarial Antigen (CFA) Assay** (`ServiceRequest/99c342ff-47d5-4d56-8adc-7e26cc7fe057`, LOINC `63450-1`, **Active/Signed**)
   - *Specimen & Timing:* **Whole blood or serum, any time of day** (non-periodic antigen avoids unnecessary nocturnal blood draw unless positive).
   - *Rationale:* Screens for co-endemic lymphatic filariasis.
6. **Complete Blood Count (CBC) with Automated Differential** (`ServiceRequest/34f2892b-4f9e-433d-a0ed-600137cf1091`, LOINC `57021-8`, **Active/Signed**)
   - *Specimen & Timing:* **Venous EDTA whole blood** (drawn concurrently with midday smear).
   - *Rationale:* Trends absolute eosinophil count and establishes pre-treatment hematologic baseline.
7. **Ophthalmology Consultation (Slit-Lamp & Dilated Fundus Exam)** (`ServiceRequest/89d08cd8-6bab-4bc9-966a-776f61439cff`, SNOMED `306290005`, **Active/Signed**)
   - *Timing:* Pre-treatment ocular evaluation.
   - *Rationale:* Excludes intraocular *O. volvulus* microfilariae (anterior chamber/cornea/retina) prior to DEC and evaluates the left eye after subconjunctival *Loa loa* migration.
8. **Problem List & Signed Consultation Note:**
   - Added provisional condition **Chronic loiasis (*Loa loa* filariasis), suspected** (`Condition/70a831db-e2e3-4588-b219-5b5a183897da`, SNOMED `27928003` / ICD-10 `B74.3`).
   - Created and **signed as final** the comprehensive Infectious Diseases Consultation Note (`DocumentReference/fde92ce4-4322-4720-a60c-efd161963c27`, version 2, `docStatus: final`). Verified EHR Inbox had 0 pending items.

---

## 4. Management Plan & Safety Conditions

- **Hold Empiric Antifilarial Therapy Today (No Empiric DEC or Ivermectin Ordered):**
  - **Critical Safety Condition:** Neither diethylcarbamazine (DEC) nor ivermectin may be prescribed empirically before midday *Loa loa* microfilarial quantification and *Onchocerca* exclusion. Rapid microfilarial killing in patients with high *Loa loa* microfilaremia (≥8,000 mf/mL, especially >30,000 mf/mL) can trigger **fatal *Loa loa* encephalopathy, cerebral edema, coma, and seizures**—an unacceptable hazard exacerbated by Mr. Lowe's underlying **epilepsy/seizure disorder**. Giving DEC in undiagnosed *Onchocerca* co-infection risks sight-threatening/life-threatening **Mazzotti reactions**.
  - Continue symptomatic **cetirizine 10 mg PO daily PRN** for Calabar swellings/pruritus while awaiting test results, and formally verify drug allergies.
- **Definitive Stratified Treatment Plan Upon Result Review:**
  1. **Low or Absent *Loa loa* Microfilaremia (<2,500 mf/mL; up to <8,000 mf/mL per CDC protocol) AND *Onchocerca* Excluded:**
     - **Diethylcarbamazine (DEC)** (via CDC Drug Service) **8–9 mg/kg/day PO divided TID for 21 days** (curative against both adult worms and microfilariae). If microfilaremic, use graded 3-day upward titration (Day 1: 50 mg ×1; Day 2: 50 mg TID; Day 3: 100 mg TID; Days 4–21: full dose) with antihistamines (and short-course corticosteroids **only if** *Strongyloides* serology is confirmed negative or pre-treated) and strict seizure precautions.
  2. **High *Loa loa* Microfilaremia (≥8,000 mf/mL):**
     - **DEC and ivermectin are contraindicated initially.** Perform cytoreduction first:
       - **8,000–30,000 mf/mL:** **Albendazole 200 mg PO BID for 21 days** (gradually suppresses adult embryogenesis without acute intravascular microfilarial lysis), then repeat midday quantitative blood smear to confirm density **<2,500 mf/mL** before giving definitive DEC.
       - **>30,000 mf/mL:** **Therapeutic apheresis (leukapheresis/filariapheresis)** in a monitored inpatient setting and/or **albendazole 200 mg PO BID × 21 days** until microfilaremia is reduced **<2,500 mf/mL**, followed by DEC.
  3. **If *Onchocerca volvulus* Co-infection is Detected:**
     - Hold DEC. Once *Loa loa* load is confirmed <8,000 mf/mL (or cytoreduced below threshold with albendazole), treat onchocerciasis first with **ivermectin 150 µg/kg PO single dose** (plus consideration of **doxycycline 100 mg PO BID × 4–6 weeks** targeting *Wolbachia*), and initiate DEC for loiasis only after dermal and ocular *O. volvulus* microfilariae have cleared.
  4. **If *Strongyloides* Serology is Positive:**
     - Confirm *Loa loa* density is <8,000 mf/mL before giving ivermectin (200 µg/kg/day PO × 2 days); if *Loa* density is ≥8,000 mf/mL, use **albendazole 400 mg PO BID × 7 days** (or the 21-day cytoreductive albendazole regimen) before any corticosteroid exposure.