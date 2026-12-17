# Clinical Assessment Note: Persistent Diarrhea & Positive FIT Evaluation

- **Date/Time:** `2022-12-29T08:00:00+00:00`
- **Patient:** `Patient/MRN6279072140` (56-year-old female, DOB: `1966-04-30`)
- **Clinician:** Dr. Diana Clark (`Practitioner/dr-diana-clark`), Primary Care
- **EHR Documentation & Orders:**
  - **Signed Clinical Assessment Note:** `DocumentReference/22a987e4-11c8-400f-93b3-26351aafbd7b` (`status: current`, `docStatus: final`)
  - **Order Placed:** `ServiceRequest/8f0e19fc-5c00-4e02-aa5c-09561b309a4a` — **Diagnostic Colonoscopy (with biopsies as indicated)** (`status: active`)

---

## 1. Summary of Clinical History & Relevant Data

### History of Present Illness
- A 56-year-old female presented via telemedicine on **12/15/2022** with a 2–3 day history of watery diarrhea and crampy periumbilical abdominal pain beginning ~1.5 hours after ingesting possibly spoiled/expired ground beef. She had no fever, chills, myalgias, vomiting, or hematochezia, and was managed supportively for suspected acute foodborne gastroenteritis.
- At follow-up on **12/22/2022** (day 10 of illness), she reported initial improvement on a bland diet followed by recurrence upon advancing her diet (3–4 daytime episodes and 3 nocturnal episodes, often postprandial and occasionally awakening her from sleep). Heartburn also recurred, for which she started omeprazole.
- On **12/24/2022**, active problem list additions included **epigastric abdominal pain (`R10.13`)**, **GERD (`K21.9`)**, and **excessive use of nonsteroidal anti-inflammatory drug (NSAID) (`F19.90`)**.

### Past Medical, Surgical & Medication History
- **Past Medical History:** GERD (`K21.9`), functional dyspepsia (`K30`, postprandial distress pattern), age-related osteoporosis (`M81.0`), vitamin D deficiency (`E55.9`), chronic interstitial cystitis (`N30.10`), cholesterolosis of gallbladder / 6 mm low-risk gallbladder polyp on abdominal ultrasound (02/2022 & 04/2022), recurrent UTIs, recurrent headaches, right breast fibrosis.
- **Past Surgical History:** EGD with biopsy (**12/22/2021**), left distal radius ORIF (05/17/2018), tonsillectomy/adenoidectomy, wisdom teeth extraction.
- **Medications:** Estradiol 0.05 mg/24 hr transdermal patch twice weekly, progesterone 100 mg PO daily (HRT); recently started OTC omeprazole/esomeprazole for heartburn; documented excessive NSAID use (12/24/2022). (Nortriptyline 10 mg QHS is on the active medication list, though prior notes indicate she discontinued it.)
- **Allergies:** No known drug allergies documented in prior progress notes (`12/15/2022`, `12/22/2022`), though structured `AllergyIntolerance` is currently not recorded in the chart.
- **Preventive & Screening Status:** At age 56, she has **never completed a screening colonoscopy** (deferred at the 12/22/2022 visit in favor of stool-based screening via FIT). Zoster vaccination (dose 1 of 2) is also due.

---

## 2. Laboratory Results Synthesis & Interpretation

### Infectious Disease Workup (Finalized `2022-12-25T22:44:00`)
- **Gastroenteritis PCR Panel:** **Negative / Not Detected** for all 18 tested pathogens:
  - *Bacteria:* *Campylobacter* spp., *Plesiomonas shigelloides*, *Salmonella enterica*, *Vibrio cholerae*, non-cholera *Vibrio* spp., *Yersinia enterocolitica*, Shiga-like toxin-producing *E. coli* (O157 and non-O157), *Shigella* spp.
  - *Viruses:* Adenovirus F 40/41, Astrovirus, Norovirus GI/GII, Rotavirus A, Sapovirus.
  - *Parasites:* *Cryptosporidium* spp., *Cyclospora cayetanensis*, *Entamoeba histolytica*, *Giardia lamblia*.
- **Interpretation:** Acute/persistent infectious enteritis from common bacterial, viral, and parasitic pathogens is not supported. (*Note:* *Clostridioides difficile* is not included on this panel, though the patient has no recent antibiotic exposure or hospitalization.) Post-infectious irritable bowel syndrome (PI-IBS) remains a consideration once structural/inflammatory causes are excluded.

### Celiac Disease Screening (`2022-12-23`)
- **Serum Total IgA:** **127.76 mg/dL** (normal; excludes selective IgA deficiency).
- **Tissue Transglutaminase (tTG) IgA Antibody:** **Negative**; **tTG-IgA Level:** **<1.0**.
- **Interpretation:** Because total serum IgA is normal, the negative tTG-IgA is valid and reliable. **Additional celiac serologic testing (e.g., DGP IgG/IgA or anti-endomysial IgA) is NOT indicated** at this time.

### Stool Occult Blood / FIT (`2022-12-25T19:10:00`)
- **Stool, Immuno (LOINC `29771-3`):** **POSITIVE**.
- **Clinical Significance:** A positive FIT in a 56-year-old woman who has never undergone colonoscopy is a **critical finding** that mandates **diagnostic colonoscopy**. While excessive NSAID use and acute/persistent diarrhea can contribute to gastrointestinal mucosal irritation or bleeding, a positive FIT cannot be attributed to NSAIDs or gastroenteritis without structural colonic evaluation to rule out colorectal neoplasia (adenoma or adenocarcinoma), inflammatory bowel disease, NSAID-induced colopathy, or microscopic colitis.

### Basic & Preventive Labs (`2022-12-23`)
- **CBC with Differential:** Normal — WBC 6.3 K/uL, **Hemoglobin 15.55 g/dL** (no anemia), Hct 45.2%, MCV 84.23 fL, Platelets 304.58 K/uL.
- **CMP:** Normal electrolytes, renal function (BUN 7.27 mg/dL, Cr 0.69 mg/dL, eGFR 98 mL/min/1.73 m²), and hepatic panel (AST 19.84 U/L, ALT 32.98 U/L, Alk Phos 52.23 U/L, Total Bilirubin 0.8 mg/dL, Albumin 4.6 g/dL, Total Protein 7.51 g/dL).
- **TSH:** **1.57 uIU/mL** (normal; rules out hyperthyroidism).
- **Hepatitis Screening:** HBsAg **Negative**, Anti-HCV **Negative**.
- **Lipid Panel (non-fasting):** Total Cholesterol **274 mg/dL**, Triglycerides 152 mg/dL, HDL 47 mg/dL, **LDL Calculated 199 mg/dL** (elevated `>=190 mg/dL`), Non-HDL 227 mg/dL.

### Pending Tests to Follow Up
- **Fecal Calprotectin** (`Procedure/191410`, collected/performed `2022-12-25` — result pending): will help evaluate for intestinal mucosal inflammation / IBD.
- **Fecal Elastase** (`Procedure/191409`, collected/performed `2022-12-25` — result pending): will help evaluate for exocrine pancreatic insufficiency.

---

## 3. Management Plan & Orders Placed

1. **Endoscopic Evaluation — Order Placed:**
   - **Diagnostic Colonoscopy (with biopsies as indicated)** (`ServiceRequest/8f0e19fc-5c00-4e02-aa5c-09561b309a4a`) ordered for **positive FIT (`R19.5`)** and **persistent diarrhea (`R19.7`)** in a 56-year-old with no prior colonoscopy.
   - Recommend **random colonic biopsies** even if mucosa appears endoscopically normal to evaluate for **microscopic colitis** (given persistent watery nocturnal diarrhea and NSAID exposure), in addition to evaluating for colorectal polyps/neoplasia, IBD, and NSAID-related mucosal injury.
   - *Upper endoscopy:* Not immediately re-ordered given prior EGD with biopsy on 12/22/2021; however, if epigastric pain persists after NSAID cessation and PPI therapy, gastroenterology can reassess need for repeat upper evaluation.
2. **Additional Celiac Testing:**
   - **Not indicated** (normal serum total IgA of 127.76 mg/dL confirms validity of negative tTG-IgA `<1.0`).
3. **Follow Up Pending Stool Studies:**
   - Review **fecal calprotectin** and **fecal elastase** results once finalized to guide further workup if diarrhea persists.
4. **Medication & Supportive Care:**
   - Counsel patient to **immediately discontinue/avoid NSAIDs** given documented excessive NSAID use, epigastric pain, GERD, and positive FIT.
   - Continue PPI (omeprazole/esomeprazole) as needed for GERD/epigastric symptoms and maintain oral hydration.
5. **Preventive Health Follow-Up:**
   - Address **elevated LDL cholesterol (199 mg/dL)** at follow-up (repeat fasting lipid panel, ASCVD risk assessment, and statin therapy discussion).
   - Update zoster vaccination series and formally record allergy status (NKDA) in the structured EHR `AllergyIntolerance` section.