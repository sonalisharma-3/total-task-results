### Clinical Assessment & Evaluation: Neurocysticercosis Referral

**Patient:** Kasey Aufderhar (MRN: SYN-0262977 / `Patient/sr-304`)  
**DOB / Age / Sex:** 1987-10-08 (36-year-old male)  
**Date of Evaluation:** 2024-06-03  
**Consulting Provider:** Esteban Mwangi-Falk, MD — Infectious Disease / Travel & Tropical Medicine  

---

#### 1. Review of Clinical History, Exposures, Imaging, and Extraneural Symptoms

* **Epidemiologic & Exposure History:**
  * Born and raised in rural Huehuetenango, Guatemala (an area endemic for *Taenia solium*, *Strongyloides stercoralis*, and *Mycobacterium tuberculosis*), where his family raised pigs; immigrated to the United States in 2021.
  * Denies known personal history of tuberculosis or known household contacts with tapeworm infection.
* **Clinical Presentation & Comorbidities:**
  * Presented on 2024-05-18 with a first witnessed generalized tonic-clonic seizure (~2 minutes, brief post-ictal confusion, complete return to neurological baseline). Started on **levetiracetam 500 mg PO BID** with no recurrent seizures; experiencing mild medication-related irritability/moodiness.
  * Past medical history notable for **aortic valve regurgitation** on chronic anticoagulation with **warfarin sodium 5 mg PO daily**, and chronic pain.
  * Weight: 68 kg (2024-05-30). Baseline labs (2024-05-18): WBC 8.1 × 10³/µL, Eosinophils 0.3 × 10³/µL, Creatinine 0.9 mg/dL, ALT 29 U/L. No recent baseline INR is documented in the chart.
* **Neuroimaging (MRI Brain w/ & w/o IV Contrast, 2024-05-24):**
  * **Parenchymal findings:** Three viable (vesicular) parenchymal cysts with visible scoleces in the right frontal, left parietal, and right occipital lobes (6–11 mm) with thin nonenhancing walls and no significant edema, **plus** one degenerating colloidal parenchymal cyst in the left parietal lobe with ring enhancement and moderate surrounding edema.
  * **Extraparenchymal findings:** No hydrocephalus, midline shift, or herniation; **no intraventricular or subarachnoid cysts**.
* **Extraneural Symptoms (Crucial Finding on Nursing Telephone Encounter, 2024-05-28):**
  * During a telephone call regarding levetiracetam irritability, the patient reported **new-onset blurry vision in the right eye for ~2 weeks accompanied by a dark floating shadow that moves with eye movement**, without eye pain, trauma, or erythema. He has **not** yet been evaluated by an ophthalmologist.

---

#### 2. Neurocysticercosis Classification & Safety Decision on Immediate Antiparasitic Therapy

* **Classification:** **Active, multi-lesion parenchymal neurocysticercosis** — specifically **>2 viable parenchymal cysts (3 vesicular cysts with scoleces) plus 1 degenerating (colloidal) parenchymal cyst** (total of 4 active/degenerating parenchymal lesions), without hydrocephalus or extraparenchymal (intraventricular/subarachnoid) disease on brain MRI, **complicated by suspected concomitant ocular cysticercosis** (right eye).
* **Can Antiparasitic Treatment Safely Start Now?** **NO — Antiparasitic therapy MUST BE DEFERRED.**
  * **Absolute Contraindication Pending Ophthalmologic Exclusion:** Under IDSA/ASTMH guidelines, all patients with neurocysticercosis require a dilated fundoscopic/ophthalmologic examination prior to initiating antiparasitic therapy, and this patient has **active, alarming monocular visual symptoms** (2 weeks of right-eye blurred vision and a mobile dark floating shadow) highly concerning for **intraocular (vitreous or subretinal) cysticercosis**. Starting cysticidal therapy (albendazole and/or praziquantel) in the presence of an undiagnosed live intraocular cyst triggers acute parasite degeneration and intense intraocular inflammation (severe endophthalmitis/uveitis, retinal detachment), which can cause **irreversible blindness** even when systemic corticosteroids are co-administered.
  * **Pre-Corticosteroid Screening Requirements:** Treatment of multi-lesion parenchymal NCC requires adjunctive systemic corticosteroids (e.g., dexamethasone or prednisone) initiated prior to/with antiparasitic drugs to prevent perilesional edema and seizure exacerbation. Given prolonged residence in rural Guatemala until 2021, screening for **latent *Strongyloides stercoralis*** (to prevent fatal corticosteroid-induced hyperinfection syndrome) and **latent *Mycobacterium tuberculosis*** (IGRA) is required before systemic corticosteroid initiation.

---

#### 3. Actions Completed

* Completed comprehensive chart review across ED, neuroradiology, nursing telephone, and primary care documentation, medication reconciliation (`MedicationRequest` records), laboratory history, and orderable catalog review for `Patient/sr-304` (MRN SYN-0262977).
* **Intentionally withheld / did not prescribe antiparasitic or systemic corticosteroid therapy** today due to high-risk visual symptoms concerning for ocular cysticercosis. *(Note: No orders or signed notes were finalized prior to interruption of tool execution; the exact orders required immediately in the EHR are detailed below.)*

---

#### 4. Management Plan & Pre-Treatment Evaluation

1. **Hold Antiparasitic and Corticosteroid Therapy Immediately:**
   * Do **not** start albendazole, praziquantel, or systemic corticosteroids today. Counsel the patient on urgent return precautions for acute vision loss, eye pain, photopsias, severe headache, or breakthrough seizures.

2. **Required Pre-Treatment Diagnostic Orders & Examinations Now:**
   * **Urgent Ophthalmology Consultation (Dilated Indirect Fundoscopic Exam, Slit-Lamp Exam, and Ocular B-scan Ultrasound of Right/Bilateral Eyes):** Mandatory to rule out intraocular/subretinal cysticercosis given 2 weeks of right-eye blurry vision and mobile dark floating shadow.
     * *Contingency:* If ocular cysticercosis is confirmed, surgical/ophthalmologic removal of the intraocular cyst must be performed **before** systemic antiparasitic therapy is initiated.
   * ***Strongyloides stercoralis* IgG Serology:** Required prior to starting adjunctive systemic corticosteroids given lifelong childhood/adult exposure in rural Guatemala, to prevent potentially fatal *Strongyloides* hyperinfection/dissemination. (If positive or if steroids cannot wait once ocular disease is cleared, treat empirically with ivermectin 200 µg/kg PO daily × 2 days).
   * **Latent Tuberculosis Screening — Interferon-Gamma Release Assay (QuantiFERON-TB Gold Plus / T-SPOT.TB):** Recommended given endemic origin prior to prolonged systemic corticosteroid therapy (~2 weeks).
   * **Baseline Safety & Drug-Interaction Laboratories:**
     * **INR / Prothrombin Time:** Patient takes chronic warfarin 5 mg daily with no recent INR on file; critical baseline before starting corticosteroids, albendazole, and praziquantel (all of which alter warfarin metabolism/anticoagulant response and bleeding/surgical risk if ocular surgery is needed).
     * **CBC with differential and Comprehensive Metabolic Panel (CMP / hepatic transaminases):** Baseline within window prior to high-dose antiparasitic therapy because albendazole causes hepatotoxicity and bone marrow suppression/leukopenia requiring serial monitoring.
   * **Household / Epidemiologic Screening (Stool O&P / *Taenia* carrier evaluation as indicated after acute clearance):** Assess patient/household contacts for intestinal taeniasis if persistent exposure risk is identified, noting patient currently reports no symptomatic household tapeworm carriers.

3. **Continue Antiseizure & Chronic Therapy:**
   * **Continue Levetiracetam 500 mg PO twice daily** strictly without interruption for seizure prophylaxis (active degenerating left parietal colloidal cyst with edema). Monitor mild irritability; consider pyridoxine (vitamin B6) supplementation or transition to an alternative non-enzyme-inducing ASM (avoiding phenytoin/carbamazepine, which markedly reduce albendazole and praziquantel levels and interact with warfarin) only if mood symptoms become intolerable.
   * **Continue Warfarin sodium 5 mg PO daily** pending baseline INR result and ophthalmology evaluation (coordinate perioperative anticoagulation management if vitreoretinal surgery is required).

4. **Planned Antiparasitic & Adjunctive Regimen and Timing (Once Ocular Cysticercosis Is Excluded or Surgically Treated and Pre-Treatment Labs Reviewed):**
   * **Guideline-Directed Combination Therapy (>2 Viable Parenchymal Cysts):** Because the patient has **3 viable parenchymal cysts** (plus 1 colloidal cyst), IDSA/ASTMH guidelines recommend **combination therapy with albendazole PLUS praziquantel** rather than albendazole monotherapy (superior cysticidal efficacy for >2 viable cysts):
     * **Adjunctive Corticosteroid:** Initiate **dexamethasone ~0.1 mg/kg/day** (approx. **6–8 mg PO daily** for 68 kg; or equivalent prednisone 1 mg/kg/day) starting **1 day prior to** antiparasitic therapy, continuing throughout the 10–14 day course followed by a brief taper, *only after* *Strongyloides* and TB status are addressed.
     * **Albendazole:** **15 mg/kg/day** divided BID with fatty meals → for 68 kg (~1,020 mg/day, capped at max 1,200 mg/day), prescribe **400 mg PO BID** (800 mg/day standard adult cap per IDSA guidelines, up to 15 mg/kg/day = 500 mg BID if formulated, standard IDSA max **15 mg/kg/day up to 1,200 mg/day** → **400 mg PO BID to 500 mg PO BID**) for **10–14 days**.
     * **Praziquantel:** **50 mg/kg/day** divided TID → for 68 kg (~3,400 mg/day), prescribe **~1,100–1,200 mg PO TID** for **10–14 days**.
   * **Treatment Monitoring & Follow-up:**
     * Closely monitor **INR** every 3–5 days during corticosteroid and antiparasitic initiation/discontinuation due to significant warfarin drug interactions.
     * Check **CBC and liver enzymes (AST/ALT)** prior to and during therapy (at week 1–2).
     * Repeat **MRI Brain at 6 months** post-treatment completion to document cyst resolution prior to any consideration of antiseizure medication taper.