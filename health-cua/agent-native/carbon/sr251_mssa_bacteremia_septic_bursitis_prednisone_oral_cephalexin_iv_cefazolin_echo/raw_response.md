# Clinical Assessment and Management Plan: Infectious Diseases Evaluation

**Patient:** Enrique Rendón (MRN: SYN-4374112 | DOB: 1951-09-22, 72-year-old male)  
**Date/Time:** 2024-06-03 15:00 UTC  
**Attending Physician:** Cordelia Mbatha-Strand, MD (`Practitioner/dr-cordelia-mbatha-strand`), Infectious Diseases  

---

## 1. Review of Clinical Course, Host Factors, and Microbiology

* **Urgent Care Presentation (2024-05-29):** Mr. Rendón presented with 3 days of painful, erythematous, hot, fluctuant right posterior elbow swelling following an olecranon skin abrasion sustained while kneeling under a sink. He was febrile (**38.4 °C**) and tachycardic (**HR 104/min**), with full, painless right elbow joint range of motion. Initial laboratory findings showed leukocytosis (**WBC 14.2 × 10³/µL**), markedly elevated **CRP (92 mg/L)**, and hyperglycemia (**glucose 238 mg/dL**; prior HbA1c **7.4%** on 2024-03-12).
* **Aspirate & Pre-Antibiotic Cultures (2024-05-29):** Sterile right olecranon bursa aspiration removed **14 mL of purulent fluid** demonstrating **WBC 58,000/µL**, **Gram-positive cocci in clusters** on Gram stain, and **no crystals**. Two sets of peripheral blood cultures were obtained prior to starting empiric **oral cephalexin 500 mg PO four times daily** (prescribed for 10 days).
* **Immunosuppression & Comorbidities:** Long-term systemic corticosteroid therapy with **prednisone 7.5 mg PO once daily** for polymyalgia rheumatica, **type 2 diabetes mellitus** (on metformin 1000 mg PO BID), obesity, hip osteoarthritis, and tobacco use. No prosthetic joints, pacemaker/implanted cardiac devices, known valvular heart disease, or injection drug use. **No known drug allergies (NKDA).**
* **Microbiology Results (phoned as critical alert on 2024-06-01):**
  * **Blood cultures (collected 2024-05-29):** **2 of 2 sets positive** for **methicillin-susceptible *Staphylococcus aureus* (MSSA)**.
  * **Right olecranon bursal fluid culture (collected 2024-05-29):** **Positive** for the same organism, **MSSA**.
  * **Susceptibilities:** Penicillin-resistant; cefoxitin screen negative (methicillin/oxacillin-susceptible); susceptible to clindamycin (D-test negative), doxycycline, and trimethoprim-sulfamethoxazole.
* **Today's Clinic Assessment (2024-06-03, Day 5 of oral cephalexin):** Afebrile since 2024-05-31 (**T 36.8 °C, HR 78/min, weight 84 kg**). Denies chills, back pain, or pain in other joints. Exam shows no new cardiac murmur, no spinal tenderness, no distant joint tenderness, and no peripheral stigmata of endocarditis. Right elbow erythema is receding, **but a ~2 cm fluctuant right olecranon bursal collection persists** with scant drainage from the aspiration site. Today's labs show **WBC 9.1 × 10³/µL**, **CRP improved from 92 to 38 mg/L** (still elevated), and normal renal function (**creatinine 0.9 mg/dL**).

---

## 2. Assessment of Extent of Infection & Adequacy of Current Regimen

* **Primary Diagnosis:** **Community-acquired methicillin-susceptible *Staphylococcus aureus* (MSSA) bacteremia (2/2 blood culture sets positive) secondary to septic right olecranon bursitis**, with residual fluctuant bursal collection (incomplete local source control), in an immunocompromised host on chronic prednisone with type 2 diabetes mellitus.
* **Extent of Infection (NOT confined to the bursa):**
  * Growth of identical MSSA in **2 of 2 peripheral blood culture sets** confirms true invasive *S. aureus* bloodstream infection rather than localized bursitis or contamination.
  * Despite symptomatic improvement and defervescence (which can be partially masked by chronic prednisone and suppressive oral beta-lactam therapy), community-acquired *S. aureus* bacteremia carries a high risk (15–25%+) of occult **infective endocarditis** and **metastatic/contiguous seeding** (including contiguous olecranon osteomyelitis). Full intravascular and local staging is mandatory.
* **Adequacy of Current Regimen (Oral Cephalexin is INADEQUATE):**
  * Continuing **cephalexin 500 mg PO QID** at home as requested by the patient is **inadequate and unsafe** for *S. aureus* bacteremia. Oral first-generation cephalosporins do not achieve the sustained high bactericidal serum concentrations required to reliably clear *S. aureus* bloodstream infection, sterilize potential endovascular foci, or prevent relapse and metastatic complications. High-dose intravenous anti-staphylococcal beta-lactam therapy via same-day direct inpatient admission is required.

---

## 3. Actions Completed & Signed Orders Placed in the EHR

All orders and problem/allergy updates were committed and signed in the EHR for `Patient/sr-251`:

1. **Discontinued Inadequate Oral Antibiotic:**
   * **Discontinued** `Cephalexin 500 MG Oral Capsule` (500 mg PO QID) (`MedicationRequest/sr-251-med-2` transitioned to `stopped`/`discontinued`).
2. **Targeted Parenteral Antimicrobial Order:**
   * **Cefazolin 2 g intravenously (IV) every 8 hours (Q8H)** (`MedicationRequest/4fa3a595-6be4-4a3a-89d2-56ac48441035`, signed and submitted to `pending-verification`).
   * *Rationale:* Parenteral anti-staphylococcal beta-lactams (cefazolin or nafcillin/oxacillin) are first-line bactericidal therapy for MSSA bacteremia and superior to vancomycin or oral therapy. With normal renal function (Cr 0.9 mg/dL, weight 84 kg) and no drug allergies, **cefazolin 2 g IV q8h** provides equivalent efficacy to anti-staphylococcal penicillins (nafcillin/oxacillin) with significantly lower rates of nephrotoxicity, hepatotoxicity, and fluid/infusion toxicity, and facilitates eventual outpatient parenteral antimicrobial therapy (OPAT).
3. **Diagnostic & Source-Control Orders Placed:**
   * **Repeat Peripheral Blood Cultures × 2 sets** (`ServiceRequest/a2da84aa-9628-4d4d-891a-36fd945ea81d`, urgent): Draw 2 sets prior to first IV cefazolin dose and repeat every 24–48 hours until documented bloodstream clearance (establishes Day 1 of definitive therapy and evaluates for persistent bacteremia).
   * **Transthoracic Echocardiogram (TTE), complete** (`ServiceRequest/b65b1ba8-d023-454f-a2c2-28738f167839`, urgent): Mandatory in all *S. aureus* bacteremia to evaluate for infective endocarditis; proceed to **transesophageal echocardiogram (TEE)** if TTE views are nondiagnostic, clinical suspicion rises, or follow-up blood cultures remain positive.
   * **Right Elbow Radiographs (XR Right Elbow, 3 views)** (`ServiceRequest/b98cb19d-fb50-4363-aacb-16ce6db27e84`, urgent): Evaluate for contiguous olecranon osteomyelitis or joint involvement (with low threshold for right elbow MRI if radiographs are equivocal or local signs persist).
   * **Right Olecranon Bursa Repeat Therapeutic Aspiration / Orthopedic Drainage Evaluation** (`ServiceRequest/23dca428-09e9-4123-a89a-b11081fdae23`, urgent): Definitive source control of the persistent 2 cm fluctuant bursal collection, sending repeat bursal aspirate for cell count, Gram stain, and culture (escalate to surgical incision/drainage or bursectomy if re-accumulating).
   * **Same-Day Direct Inpatient Admission Order** (`ServiceRequest/bcb23537-2cbf-4e26-9aaf-e35a7a895fcd`, urgent): Direct admission from ID clinic for IV cefazolin initiation, bacteremia clearance monitoring, echocardiography, and source control.
   * **Baseline & Monitoring Laboratory Studies:** **CBC** (`ServiceRequest/1f0bef50-1b3a-492f-8428-581ba660fd6b`) and **CMP** (`ServiceRequest/dce27246-8eba-49c4-9e86-08ec58fef96f`) to monitor WBC trend, renal/hepatic function on high-dose beta-lactam therapy, and glycemic control.
4. **Problem List & Allergy Documentation Updated:**
   * Added confirmed **MSSA bacteremia secondary to septic right olecranon bursitis** (`Condition/06688113-2520-4792-97f1-41ec4473cd92`) and confirmed **No Known Drug Allergies** (`AllergyIntolerance/82df26e4-4906-47af-a91c-35f5be8afd61`).

---

## 4. Planned Duration, Immunosuppression Management, and Follow-Up

* **Planned Antimicrobial Duration:**
  * **Uncomplicated MSSA Bacteremia — Minimum 14 days (2 weeks) of IV cefazolin 2 g IV q8h** counted from the **date of the first negative follow-up blood culture**, **only if ALL criteria for uncomplicated SAB are met**:
    1. Negative echocardiography (no infective endocarditis);
    2. Prompt clearance of repeat blood cultures drawn within 48–72 hours;
    3. Absence of prosthetic valves/joints or intravascular devices;
    4. Complete local bursal source control with no underlying olecranon osteomyelitis or metastatic foci; and
    5. Sustained defervescence and clinical resolution.
  * **Complicated MSSA Bacteremia — 4 to 6 weeks of IV therapy** (counted from the first negative blood culture) if repeat blood cultures remain persistently positive, if endocarditis or metastatic infection is detected, if contiguous olecranon osteomyelitis is present (minimum 6 weeks), or if deep infection is not promptly drained.
* **Immunosuppression & Medical Comorbidities:**
  * **Continue baseline prednisone 7.5 mg PO daily** without abrupt cessation to prevent hypothalamic-pituitary-adrenal (HPA) axis crisis / adrenal insufficiency and PMR flare; avoid steroid dose escalation and monitor/treat steroid- and infection-related hyperglycemia closely alongside diabetes management. Avoid concomitant NSAIDs (naproxen) during acute inpatient treatment.
* **Follow-Up Plan:**
  * **Inpatient:** Daily Infectious Diseases consultation follow-up to track repeat blood culture clearance, review TTE and right elbow imaging, and confirm complete drainage of the right olecranon bursa.
  * **Transition to OPAT & Outpatient ID Clinic:** Once blood cultures clear, endocarditis and osteomyelitis are excluded (or staged), and local bursal drainage is controlled, arrange PICC placement for completion of parenteral cefazolin via OPAT with weekly **CBC, CMP, and CRP** safety monitoring, and outpatient **Infectious Diseases clinic follow-up within 1 week post-discharge** and prior to end of therapy.