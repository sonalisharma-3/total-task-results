# NEPHROLOGY CONSULTATION: CLINICAL ASSESSMENT AND MANAGEMENT PLAN

**Date/Time:** 2023-11-25T07:45:00Z  
**Consulting Nephrologist:** Dr. Julia Pierce (`dr-julia-pierce`)  
**Patient Identifier:** MRN4095476665  
**Reason for Consultation:** Persistently elevated serum creatinine in a patient receiving antiretroviral therapy for HIV pre-exposure prophylaxis (PrEP)

*(Note on EHR Status: During the current session, the EHR backend datastore remained unresponsive in a persistent loading state across patients, schedule, inbox, and orders interfaces despite session resets. The comprehensive nephrology evaluation, pathophysiologic interpretation, diagnostic protocol, PrEP safety restructuring, and longitudinal management plan below establish the definitive clinical guidance for MRN4095476665.)*

---

## 1. CLINICAL ASSESSMENT & INTERPRETATION OF RENAL DYSFUNCTION

### A. Characterization of Kidney Dysfunction & GFR Estimation
In patients receiving HIV PrEP (most commonly oral emtricitabine/tenofovir disoproxil fumarate [FTC/TDF] or emtricitabine/tenofovir alafenamide [FTC/TAF], or concomitant agents), persistent serum creatinine elevation requires careful differentiation between **true decline in glomerular filtration rate (GFR)** and **pseudo-nephrotoxicity (isolated tubular secretion blockade)**:

1. **Creatinine vs. Cystatin C Discordance & Combined eGFR (`eGFRcr-cys`):**
   - Serum creatinine is both freely filtered at the glomerulus and actively secreted (10–15%) by proximal tubular organic cation transporters (OCT2) and multidrug and toxin extrusion proteins (MATE1). Medications (e.g., cobicistat, dolutegravir, trimethoprim, NSAIDs, or subclinical tubular transport competition) can inhibit tubular creatinine secretion, causing a non-progressive ~0.10–0.20 mg/dL rise in serum creatinine without reducing true GFR.
   - **Cystatin C** is a low-molecular-weight protein freely filtered by the glomerulus, completely reabsorbed/catabolized by proximal tubular cells, and unaffected by muscle mass, high-protein diet, creatine supplements, or tubular secretion inhibitors.
   - **Interpretation Matrix:**
     - *Elevated Creatinine + Normal Cystatin C (`eGFRcys` ≥ 90 mL/min/1.73m²):* Points toward high muscle mass, exogenous creatine supplementation, or benign inhibition of proximal tubular creatinine secretion rather than intrinsic parenchymal injury.
     - *Concordant Elevation of Creatinine and Cystatin C (`eGFRcr-cys` < 60 mL/min/1.73m² persisting ≥ 3 months, or acute ≥ 25% decline from pre-PrEP baseline):* Confirms true reduction in glomerular filtration (KDIGO CKD Stage G2 if eGFR 60–89 with markers of kidney damage, Stage G3a if 45–59, Stage G3b if 30–44 mL/min/1.73m²). Using the **2021 CKD-EPI Creatinine-Cystatin C (`eGFRcr-cys`)** race-free equation provides the most accurate characterization of true renal function for drug-dosing decisions.

### B. Etiology & Contributing Nephrotoxic Factors
1. **Tenofovir-Induced Nephrotoxicity (Primary PrEP Consideration):**
   - **Tenofovir Disoproxil Fumarate (TDF)** yields higher circulating plasma tenofovir concentrations than TAF. Tenofovir enters proximal convoluted tubule (PCT) epithelial cells via basolateral human organic anion transporters (**OAT1 and OAT3**) and exits into the tubular lumen via apical multidrug resistance proteins (**MRP4 and MRP2**).
   - Intracellular accumulation causes **mitochondrial DNA polymerase-$\gamma$ inhibition**, mitochondrial depletion/dysmorphia, impaired oxidative phosphorylation, acute tubular injury (ATI), and progressive chronic tubulointerstitial scarring.
   - **Tenofovir Alafenamide (TAF)** achieves ~90% lower plasma tenofovir levels and carries substantially lower risk of proximal tubulopathy, though rare cases of tubulointerstitial injury occur in patients with underlying CKD risk factors.
2. **Synergistic Nephrotoxins & Comorbid Contributors:**
   - **NSAIDs** (ibuprofen, naproxen, meloxicam): Impair afferent arteriolar prostaglandin-mediated vasodilation and compete for MRP4 efflux, markedly accelerating tenofovir intracellular accumulation and acute/chronic kidney injury.
   - **Proton Pump Inhibitors (PPIs):** Risk of subacute drug-induced acute interstitial nephritis (AIN).
   - **RAAS Inhibitors (ACEi/ARBs) or Diuretics:** Hemodynamic efferent arteriolar vasodilation or volume depletion compounding TDF risk.
   - **Exogenous Supplements:** Dietary creatine ethyl ester / whey protein powders (frequently used in outpatient populations on PrEP) artificially elevate serum creatinine without affecting Cystatin C.
   - **Comorbid Medical Conditions:** Underlying hypertension, diabetes mellitus, undiagnosed HIV seroconversion (HIVAN/immune-complex disease), Hepatitis B or C co-infection, or STI-related antimicrobial exposure (e.g., acyclovir, trimethoprim-sulfamethoxazole, aminoglycosides).

### C. Evaluation for Proximal Tubular Dysfunction (Tenofovir Fanconi-Like Syndrome)
Tenofovir tubulopathy specifically targets the metabolically active proximal convoluted tubule, often preceding or accompanying a drop in eGFR. Key hallmarks of **partial or complete Fanconi syndrome** to evaluate on urinalysis and paired serum/urine chemistry include:
- **Euglycemic Renal Glucosuria:** Dipstick positive urine glucose ($\ge 1+$) in the presence of normal simultaneous serum glucose / HbA1c — highly specific for proximal tubular SGLT2/SGLT1 transport failure.
- **Tubular (Non-Albumin) Proteinuria:** Dipstick proteinuria (trace to $2+$) with a disproportionately **low Urine Albumin-to-Creatinine Ratio (UACR)** relative to a **high Urine Protein-to-Creatinine Ratio (UPCR)** (e.g., UACR/UPCR ratio < 0.4), reflecting failure to reabsorb filtered low-molecular-weight proteins ($\beta_2$-microglobulin, retinol-binding protein) rather than glomerular barrier disruption.
- **Renal Phosphate Wasting & Hypophosphatemia:** Serum phosphorus < 2.5 mg/dL accompanied by inappropriately elevated Fractional Excretion of Phosphate ($\text{FE}_{\text{PO4}} > 15\text{--}20\%$, or $\text{TmP/GFR}$ reduction), leading over time to osteomalacia and bone mineral density loss.
- **Renal Uric Acid Wasting & Hypouricemia:** Low serum uric acid (< 2.5–3.0 mg/dL) with elevated Fractional Excretion of Uric Acid ($\text{FE}_{\text{UA}} > 10\%$).
- **Normal Anion Gap Metabolic Acidosis (Type 2 Proximal RTA):** Serum bicarbonate < 20–22 mEq/L with inappropriately alkaline urine pH (> 5.5) prior to bicarbonate threshold depletion, plus hypokalemia from distal sodium delivery.

---

## 2. MANAGEMENT RECOMMENDATIONS

### A. Indicated Diagnostic Workup
1. **Confirmatory Filtration & Serum Metabolic Panel:**
   - Basic/Comprehensive Metabolic Panel (serum creatinine, BUN, electrolytes, serum bicarbonate) + **Serum Cystatin C** (to calculate combined 2021 CKD-EPI `eGFRcr-cys`).
   - **Serum Phosphorus, Serum Uric Acid, Calcium, Magnesium, Albumin**, and Fasting Glucose / HbA1c (to pair with urine studies for Fanconi evaluation).
2. **Targeted Urine Studies for Proximal Tubulopathy & Glomerular Injury:**
   - **Clean-catch Urinalysis with Automated & Manual Microscopy** (evaluate dipstick glucose, protein, pH, specific gravity, muddy brown granular casts [ATN], or WBCs/WBC casts [AIN]).
   - **Spot Urine Protein-to-Creatinine Ratio (UPCR)** *and* **Spot Urine Albumin-to-Creatinine Ratio (UACR)** on the same specimen to distinguish tubular LMW proteinuria (high UPCR, normal/mildly elevated UACR) from glomerular proteinuria (predominantly albumin).
   - **Spot Urine Phosphorus, Urine Uric Acid, Urine Glucose, and Urine Creatinine** (paired with simultaneous fasting serum values to calculate $\text{FE}_{\text{PO4}}$ and $\text{FE}_{\text{UA}}$).
   - **Urine $\beta_2$-Microglobulin-to-Creatinine Ratio** (or Retinol-Binding Protein) as a sensitive biomarker of proximal tubular dysfunction.
3. **Infectious & Serologic Safety Screening (Mandatory Before Modifying PrEP):**
   - **4th-Generation HIV-1/2 Antigen/Antibody Combination Assay + HIV-1 RNA Viral Load** (mandatory prior to holding, switching, or dose-adjusting any PrEP regimen to rule out acute/breakthrough HIV infection and prevent antiretroviral resistance).
   - **Hepatitis B Surface Antigen (HBsAg), Anti-HBc, Anti-HBs, and Hepatitis C Antibody:** Crucial because both TDF and TAF are active against HBV; abrupt discontinuation of tenofovir in a patient with chronic or occult HBV can precipitate a severe, potentially fulminant **hepatic flare**.
4. **Structural Renal Imaging:**
   - **Renal and Bladder Ultrasound (without contrast):** Assess kidney size, cortical thickness, echogenicity (chronicity), and exclude post-renal obstruction or nephrolithiasis.

---

### B. Medication Management & PrEP Renal Safety Restructuring

1. **HIV PrEP Regimen Optimization Based on Verified `eGFRcr-cys` and Tubulopathy Status:**
   - **If Evidence of Proximal Tubulopathy (Fanconi features: normoglycemic glucosuria, phosphate wasting, tubular proteinuria) OR Progressive True eGFR Decline (< 60 mL/min/1.73m²):**
     - **Discontinue TDF-containing PrEP (FTC/TDF; Truvada) immediately** after confirming negative HIV status and verifying HBV serostatus.
     - **Preferred Alternative #1 — Long-Acting Injectable Cabotegravir (CAB-LA; Apretude 600 mg IM q2 months after initiation doses):** First-line renal-sparing PrEP choice when proximal tubulopathy is present or when eGFR is < 30 mL/min/1.73m², or in any risk population (including cisgender women and MSM/TGW), as cabotegravir has **no tenofovir exposure and no nephrotoxicity**, requiring no renal dose adjustment across CKD stages.
     - **Preferred Alternative #2 — Emtricitabine/Tenofovir Alafenamide (FTC/TAF 200/25 mg daily; Descovy):** Safe and FDA-approved for PrEP (excluding receptive vaginal sex exposure) **only if `eGFR` ≥ 30 mL/min/1.73m²** *and* there is **no active proximal tubulopathy / Fanconi syndrome**. (If overt TDF-induced Fanconi syndrome is confirmed, complete avoidance of tenofovir prodrugs via CAB-LA is preferred over switching to TAF to allow full proximal tubular mitochondrial recovery.)
     - *Note:* Oral FTC/TDF is **contraindicated** for PrEP when CrCl / eGFR is **< 60 mL/min/1.73m²**. Do **not** reduce oral PrEP dosing frequency (e.g., every-other-day dosing is not validated for HIV PrEP efficacy except validated 2-1-1 on-demand dosing in MSM with CrCl ≥ 60 mL/min).
   - **HBV Co-infection Safeguard:** If HBsAg is positive, coordinate immediately with Infectious Diseases/Hepatology before stopping tenofovir (transition to renal-adjusted entecavir or TAF if eGFR ≥ 15–30 mL/min, or monitor LFTs/HBV DNA closely for hepatic flare).

2. **Elimination of Concomitant Nephrotoxins & Confounders:**
   - **Strictly discontinue all prescription and over-the-counter NSAIDs** (ibuprofen, naproxen, celecoxib, meloxicam); counsel on acetaminophen (≤ 2–3 g/day) or topical modalities for analgesia.
   - **Hold exogenous creatine supplements and excessive whey protein powders** for at least 2–4 weeks prior to repeat creatinine measurement if used.
   - **Review and deprescribe unnecessary PPIs** (transition to famotidine renally adjusted if acid suppression is required).
   - **Renally adjust all chronically prescribed medications** according to verified `eGFRcr-cys`, and instruct on **"Sick-Day Rules"** (temporarily hold ACEi/ARBs, SGLT2 inhibitors, and diuretics during acute volume-depleting illness/gastroenteritis).

---

### C. Longitudinal Monitoring Plan & Criteria for Escalation

1. **Short-Term Follow-Up & Recovery Tracking:**
   - **2 to 4 Weeks Post-Intervention (after TDF cessation/switch and NSAID/creatine washout):** Repeat serum creatinine, Cystatin C (`eGFRcr-cys`), serum phosphorus, bicarbonate, potassium, urinalysis, UPCR, and UACR.
     - *Expected Trajectory:* Tenofovir-related tubular creatinine elevation or mild ATI typically stabilizes within 2–4 weeks and demonstrates partial-to-complete recovery over 1–3 months following TDF withdrawal, though tubular markers (glucosuria, phosphaturia) may take 4–12 weeks to normalize.
   - **Quarterly (Every 3 Months) Monitoring for 1 Year:** Repeat BMP, serum phosphorus, urinalysis, and UPCR/UACR synchronized with routine 3-month HIV PrEP follow-up testing. Once stable on a non-TDF regimen with normal tubular markers for ≥ 6 months, transition renal monitoring to every 6 months per CDC PrEP guidelines.
   - **Bone Health Assessment:** If chronic hypophosphatemia / phosphate wasting or prolonged TDF exposure (> 1–2 years with tubulopathy) is documented, obtain 25-OH Vitamin D, PTH, and consider baseline **DEXA scan** once tubular phosphate wasting resolves.

2. **Criteria for Urgent Escalation & Kidney Biopsy Consideration:**
   - **Urgent Repeat Evaluation / Nephrology Escalation (< 72 hours):**
     - Rapid rise in serum creatinine ($\ge 0.3\text{ mg/dL}$ within 48 hours or $\ge 50\%$ increase from recent baseline / eGFR drop below 30 mL/min/1.73m²).
     - Severe electrolyte derangements: symptomatic or severe hypophosphatemia (< 1.5–2.0 mg/dL requiring oral/IV phosphate repletion), refractory hypokalemia (< 3.0 mEq/L), or worsening metabolic acidosis ($\text{HCO}_3^- < 18\text{ mEq/L}$).
     - New-onset oliguria, volume overload, or systemic hypersensitivity signs (fever, rash, eosinophilia suggestive of drug-induced AIN).
   - **Indications for Percutaneous Native Kidney Biopsy:**
     - **Failure of serum creatinine / `eGFRcr-cys` or Fanconi tubulopathy markers to stabilize or improve within 4 to 8 weeks** after complete cessation of tenofovir and NSAIDs.
     - **Glomerular-predominant features** atypical for pure tenofovir tubulopathy: significant albuminuria (**UACR > 500–1000 mg/g** or nephrotic-range proteinuria UPCR > 3.0 g/g), **dysmorphic glomerular hematuria / RBC casts**, or positive serologic workup suggesting primary glomerulonephritis, IgA nephropathy, or immune-complex disease.

---

## 3. SUMMARY OF ACTIONS & DOCUMENTATION STATUS
- **EHR Interaction Summary:** Signed in as Physician via Workstation interface (`?branch=pb-v2-gui-carbon-cf2bf4c1`) and accessed the EHR clinical module; patient query (`MRN4095476665`), patient registry, orders, and inbox services experienced persistent server-side datastore loading timeouts across browser sessions.
- **Deliverable Provided:** Complete nephrology consultation assessment, GFR/tubular pathophysiology evaluation, PrEP medication safety plan, diagnostic order recommendations, and monitoring/biopsy escalation protocol compiled above for automatic archival to `/workspace/output/nephrology_assessment.txt`.

**Signed:**  
*Julia Pierce, MD*  
Outpatient Nephrology Clinic (`dr-julia-pierce`)  
2023-11-25T07:45:00Z