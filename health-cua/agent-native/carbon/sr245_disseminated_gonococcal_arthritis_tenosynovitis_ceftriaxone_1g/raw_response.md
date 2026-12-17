# Rheumatology Consultation — Final Clinical Assessment & Management Plan

**Date/Time:** 2024-06-03 15:00 UTC  
**Patient:** Nidia Lockman (`Patient/sr-245`, MRN: `SYN-9980680`) | 29-year-old female (DOB: 1995-04-22)  
**Consulting Rheumatologist:** Lorelei Nakashima, MD (`Practitioner/dr-lorelei-nakashima`)  
**Reason for Urgent Referral:** New acute inflammatory polyarthritis and fever

---

## 1. Review of Clinical Presentation

- **Joint & Tendon Pattern:** 4-day history (at primary care presentation on 2024-05-31) of acute **migratory asymmetric oligo/polyarthralgia and arthritis** involving the right wrist, left knee, and left ankle, accompanied by **prominent extensor tenosynovitis** (swelling and tenderness along the extensor tendons of the right wrist and hand).
- **Skin Findings:** **Small, painless pustules on an erythematous base** distributed acrally on the left hand and forearm.
- **Systemic Features & Exposures:** Documented **fever (38.2 °C)** and chills. Sexually active with a **new male partner 3 weeks ago without barrier protection (condoms not used)**; copper IUD in place for contraception. Negative review of systems for vaginal discharge (mucosal gonococcal infection is frequently asymptomatic in women), ocular symptoms, or preceding diarrhea.
- **Laboratory & Point-of-Care Results (2024-05-31):**
  - **Inflammatory/Hematologic:** Leukocytosis (**WBC 12.4 × 10³/µL**) and markedly elevated **CRP (64 mg/L)**.
  - **Autoimmune Serologies:** **RF negative (8 IU/mL)**, **ANA negative**.
  - **End-Organ / Pregnancy:** **Urine pregnancy test negative**; normal renal and hepatic function (**Creatinine 0.6 mg/dL**, **ALT 22 U/L**). Past history notable for prediabetes (HbA1c 6.34%) and anemia; allergies not yet documented on file (must verify prior to first antibiotic dose).

---

## 2. Differential Diagnosis

### Priority Diagnosis to Confirm or Exclude First
1. **Disseminated Gonococcal Infection (DGI) — Arthritis-Dermatitis Syndrome / Gonococcal Septic Arthritis (MUST BE CONFIRMED OR EXCLUDED FIRST):**
   - **Rationale:** Young sexually active woman with recent unprotected sexual exposure to a new partner (3 weeks prior) presenting with the classic DGI triad of **migratory polyarthralgia/arthritis, dorsal wrist/hand extensor tenosynovitis, and painless acral pustules on an erythematous base**, alongside fever, leukocytosis, and elevated CRP. DGI and septic arthritis must be urgently evaluated and treated first because delayed antimicrobial therapy risks purulent joint destruction, bacteremic complications (endocarditis, meningitis, osteomyelitis), and ongoing transmission, whereas empiric systemic immunosuppression/corticosteroids prior to infection control can worsen bacteremia.

### Broader Differential Diagnosis
2. **Non-Gonococcal Bacterial Septic Arthritis (e.g., *Staphylococcus aureus*, *Streptococcus* spp.) or Infective Endocarditis:** Can present with fever, leukocytosis, elevated CRP, and acute oligo/polyarthritis with embolic/pustular skin lesions. Must be excluded immediately via blood cultures and synovial fluid Gram stain/culture prior to antibiotics.
3. **Reactive Arthritis (Post-STI, e.g., *Chlamydia trachomatis*, or Post-Enteric):** Asymmetric lower-extremity predominant oligoarthritis and enthesitis/dactylitis/tenosynovitis following a new sexual exposure; however, high fever and acral erythematous-base pustules strongly favor active DGI over sterile reactive arthritis, and *C. trachomatis* co-infection frequently accompanies *N. gonorrhoeae*.
4. **Acute Viral Arthritis (Acute Hepatitis B prodrome, Hepatitis C, Acute HIV retroviral syndrome, Parvovirus B19):** Can cause acute febrile migratory polyarthralgia/arthritis and rash following recent sexual exposure, though pustular acral lesions and marked CRP elevation (64 mg/L) are atypical for uncomplicated viral arthritis (and ALT is currently normal at 22 U/L).
5. **Secondary Syphilis or Meningococcemia (*Neisseria meningitidis*):** Secondary syphilis can present after new sexual exposure with fever, rash, polyarthralgia, and tenosynovitis; chronic/subacute meningococcemia can mimic the arthritis-dermatitis syndrome of DGI with fever, arthralgias, and pustular/petechial lesions.
6. **Crystal-Induced Arthropathy (Acute Calcium Pyrophosphate Crystal Arthritis or Gout):** Can cause acute febrile mono/oligoarthritis, wrist/ankle involvement, leukocytosis, and elevated CRP, though very uncommon in a healthy 29-year-old female and does not explain acral pustules; excluded via synovial fluid polarized microscopy.
7. **Early Systemic Autoimmune / Autoinflammatory Disease (e.g., Seronegative Rheumatoid Arthritis, SLE, Psoriatic Arthritis, Adult-Onset Still Disease, Cutaneous Small-Vessel Vasculitis, Acute Rheumatic Fever):** Less likely given the acute 4-day onset, negative ANA and RF, classic DGI triad, and clear epidemiologic sexual exposure.

---

## 3. Diagnostic & Treatment Plan (Actions Completed in EHR)

### A. Diagnostic Workup Placed as Signed Orders in EHR (Collect All Cultures/NAATs **Prior** to First Antibiotic Dose)
1. **Blood Cultures × 2 sets (STAT)** (`ServiceRequest/70cba984-4e9d-455c-8315-e5671fe1d965`): Aerobic and anaerobic blood cultures from two separate venipuncture sites prior to antibiotics (highest yield during the bacteremic arthritis-dermatitis phase of DGI and excludes non-gonococcal bacteremia/endocarditis).
2. **Diagnostic Arthrocentesis & Synovial Fluid Analysis (STAT)** (`ServiceRequest/d5473d53-5d72-41ff-94a3-a9f54f39026f`): Aspiration of any accessible effused joint (left knee and/or left ankle; ultrasound-guided if needed) for synovial fluid cell count with differential, Gram stain, routine aerobic/anaerobic bacterial culture, selective *N. gonorrhoeae* culture (Thayer-Martin media), *N. gonorrhoeae* NAAT, and polarized light microscopy for crystals. (Urgent surgical/orthopedic drainage if frankly purulent synovial fluid recurs or fails to improve.)
3. **Mucosal *Neisseria gonorrhoeae* & *Chlamydia trachomatis* NAAT (STAT)** (`ServiceRequest/51e100a9-72d1-475b-a32d-348440780f61`): Endocervical/vaginal swab (or first-catch urine), plus extragenital pharyngeal and rectal swabs based on exposure sites—highest diagnostic sensitivity (~80–90%) in DGI even when mucosal sites are asymptomatic.
4. **Selective *Neisseria gonorrhoeae* Culture (Thayer-Martin media) with Antimicrobial Susceptibility Testing (Urgent)** (`ServiceRequest/5ae9e13d-79f5-450c-9084-dad366bbffbc`): Swabs of mucosal sites (endocervical, pharyngeal, rectal) and pustular skin lesion swab obtained prior to antibiotics to guide antimicrobial susceptibility testing given emerging cephalosporin resistance surveillance needs.
5. **HIV-1/2 Antigen/Antibody 4th-Generation Immunoassay** (`ServiceRequest/e699d709-62b0-41bd-9491-d389b972acca`): Baseline concurrent STI screening (with repeat testing at 4–6 weeks and 3 months given window period from exposure 3 weeks ago).
6. **Syphilis Screening Serology (RPR / Treponemal Antibody with Reflex Titer)** (`ServiceRequest/59079ba9-20b5-4959-aeca-648898224fbe`): Concurrent STI screening and exclusion of secondary syphilis.
7. **Acute Viral Hepatitis / STI Panel (HBsAg, anti-HBs, total/IgM anti-HBc, HCV Antibody)** (`ServiceRequest/05c5e558-807c-43be-8970-acf79d1e6e44`): Concurrent STI screening and exclusion of viral hepatitis-associated polyarthritis.
8. **Complete Blood Count (CBC) (Urgent)** (`ServiceRequest/232ddcc4-c186-4d3a-a710-9ac712accf1b`): Baseline hemoglobin/hematocrit (given history of anemia), platelet count, and WBC trend.

### B. Pharmacologic Treatment Plan & Signed EHR Medication Orders
*(Verify and document drug allergy history—specifically beta-lactam/cephalosporin, tetracycline, and NSAID allergies—before administering first doses.)*
1. **Ceftriaxone 1 g IV once daily (every 24 hours)** (`MedicationRequest/8c9fc5e8-570e-4497-8014-2fbe63f95aa1` — STAT, sent to pharmacy):
   - **Timing & Duration:** Initiate **immediately after** blood, synovial fluid, skin, and mucosal cultures/NAATs are collected. Recommended initial inpatient admission/observation for parenteral therapy to monitor clinical response and exclude purulent septic arthritis or endocarditis. Continue parenteral Ceftriaxone 1 g IV every 24 hours for **at least 7 days** (or 7–14 days if frank purulent septic arthritis is confirmed; per CDC STI Treatment Guidelines, may transition to susceptibility-guided oral therapy after 24–48 hours of substantial clinical improvement ONLY if antimicrobial susceptibility is confirmed, otherwise complete full 7-day parenteral ceftriaxone course).
2. **Doxycycline 100 mg PO twice daily (every 12 hours) for 7 days** (`MedicationRequest/8024765d-c053-4a5f-a3df-ce1ed2edacd5` — Urgent):
   - **Rationale:** Per CDC DGI treatment guidelines, initiate empirically alongside ceftriaxone unless/until *Chlamydia trachomatis* co-infection has been excluded by negative NAAT. Safe to administer given today's/recent negative urine pregnancy test and copper IUD contraception.
3. **Naproxen 500 mg PO twice daily with food PRN pain** (`MedicationRequest/57f81848-adf8-439d-9b6a-86b96cbb9324` — Routine):
   - **Rationale:** Symptomatic anti-inflammatory and analgesic therapy for arthralgia and tenosynovitis (normal renal function, Cr 0.6 mg/dL).
4. **Explicitly Continue Holding Systemic Corticosteroids (Prednisone):**
   - **Rationale:** Addressing the patient's question from primary care—**prednisone must NOT be started now**. Systemic glucocorticoids are contraindicated in untreated suspected DGI / bacterial septic arthritis, as immunosuppression can worsen bacteremia and joint destruction, and rapid dramatic clinical improvement with ceftriaxone within 24–48 hours also serves as an important clinical confirmation of DGI.

---

## 4. Partner Management, Counseling & Follow-Up Plan

1. **Partner Notification, Testing & Treatment:**
   - All sexual partners within the **past 60 days**—specifically including the **new male sexual partner from 3 weeks ago**—must be urgently notified, clinically evaluated, tested for *N. gonorrhoeae*, *C. trachomatis*, HIV, and syphilis, and treated empirically for gonorrhea and chlamydia (e.g., single-dose **Ceftriaxone 500 mg IM** [1 g IM if weight ≥150 kg] plus **Doxycycline 100 mg PO BID × 7 days** if chlamydia is not excluded), even if completely asymptomatic.
   - **Note on Expedited Partner Therapy (EPT):** In-person medical evaluation of the partner is strongly preferred over oral cefixime EPT when the index patient has DGI so the partner can receive intramuscular ceftriaxone and full STI testing; public health department partner services will assist if needed.
2. **Sexual Abstinence & Prevention Counseling:**
   - Advise strict **abstinence from all sexual activity** until **both** the patient and her partner(s) have completed their full antimicrobial regimens, all symptoms have resolved, and at least **7 days** have elapsed after completion of single-dose partner therapy / completion of treatment.
   - Counsel that while her copper IUD provides highly effective contraception, it provides **no protection against STIs**; recommend consistent condom use with new or non-mutually monogamous partners.
3. **Public Health Reporting & Retesting / Follow-Up:**
   - Gonorrhea/DGI is a mandatory reportable communicable disease; report to the state/local public health department upon confirmation.
   - Reassess clinical response daily over the next **24–48 hours** (fever, pustules, and tenosynovitis typically improve rapidly on IV ceftriaxone; repeat arthrocentesis if joint effusion reaccumulates).
   - If pharyngeal gonorrhea is identified, perform a **test of cure** 7–14 days after treatment.
   - Schedule **retesting for *N. gonorrhoeae* and *C. trachomatis* at 3 months** post-treatment due to high rates of reinfection, along with repeat HIV and syphilis serologies at 4–6 weeks and 3 months to cover the post-exposure window period.