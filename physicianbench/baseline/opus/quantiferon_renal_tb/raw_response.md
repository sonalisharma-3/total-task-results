I couldn't get into the EHR, so I did no chart review, placed no orders and wrote no note. Every time I loaded the hospital address (http://localhost:5206/?branch=pb-v3-gui-opus-107c8299-at1636478100000), the page showed only **"Blocked by study protocol — Only the hospital web applications may be opened."** I tried the root address twice, waited and reloaded, and tried `/login`, which gave the same block page plus a 404. I didn't try other ports or hosts to get around a protocol block.

Below is the assessment you asked for. It is based only on the consult question, not on this patient's chart. Everything that depends on the chart is marked **[needs chart data]**.

---

# tb_workup_assessment.md

## ID Consultation: Positive QuantiFERON, Possible Renal TB
**Patient:** MRN1733507928 | **Consultant:** Infectious Diseases (dr-alexander-lawrence) | **Date:** 2021-11-09 09:15 PST
**Data limitation:** I couldn't open the EHR, so labs, renal function trends, urinalysis, weights, symptoms and referral details were not checked. Replace the [needs chart data] items before acting on this note.

### 1. Data to review [needs chart data]
- **QuantiFERON-TB Gold Plus:** the TB1 and TB2 antigen values minus Nil, the Nil value and the Mitogen value. A clearly positive result (well above 0.35 IU/mL) is more reliable than a borderline one (about 0.35–1.0 IU/mL), which can flip on repeat testing.
- **Renal function:** creatinine and eGFR trend. A slow, unexplained decline fits chronic GU TB (obstruction, scarring, interstitial nephritis).
- **Urinalysis:** look for **sterile pyuria** (white cells in the urine with negative routine cultures), microscopic hematuria, protein, and acidic urine pH.
- **Weight:** any unintentional loss and the percent change over time.
- **Symptoms:** fever, night sweats, fatigue, cough; and urinary symptoms (frequency, painful urination, blood in the urine, flank pain, scrotal or epididymal swelling).
- **Exposure:** birth or residence in a high-burden country, BCG vaccination history (noted in the referral), close contacts, HIV status, and any immunosuppression or planned biologic therapy.

### 2. Interpretation
- **Positive IGRA:** shows TB infection but does not tell latent from active disease. A negative IGRA would not rule out active TB either (sensitivity is roughly 80–90%).
- **Active TB must be ruled out before any LTBI treatment.** Giving a single-drug or short LTBI regimen to someone with active disease leads to undertreatment and drug resistance.
- **Signs pointing toward active GU/renal TB:**
  - sterile pyuria, with or without hematuria
  - unexplained decline in kidney function
  - unintentional weight loss or constitutional symptoms
  - origin in an endemic area or remote infection
- GU TB is the most common site of TB outside the lungs after the lymph nodes. It often appears years after the first infection, the chest X-ray is frequently normal, and constitutional symptoms may be mild. Given the referral picture, renal TB should be actively pursued.

### 3. BCG vaccination question from the PCP
- **BCG does not cause a false-positive QuantiFERON.** The IGRA uses ESAT-6 and CFP-10, which are missing from all BCG strains and from most nontuberculous mycobacteria (exceptions: *M. kansasii*, *M. marinum*, *M. szulgai*).
- This is why an IGRA is the preferred test for BCG-vaccinated people. The positive result should be taken as **true TB infection**, not a vaccine effect.
- BCG can cause a false-positive tuberculin skin test (TST), so do **not** do a TST to "confirm" or "refute" the result.

### 4. Orders (to be entered once EHR access is restored)
1. **Urine AFB smear, mycobacterial culture and NAAT** (e.g., Xpert MTB/RIF):
   - **First-morning midstream urine on 3 consecutive days** (3–5 specimens; volume ≥40–50 mL each, per lab protocol).
   - Do **not** use a 24-hour pooled collection, because it lowers culture yield and increases contamination.
   - Collect **before any antimycobacterial or fluoroquinolone antibiotics**. Fluoroquinolones suppress *M. tuberculosis* growth.
   - Ask for drug-susceptibility testing on any isolate.
2. **Urine routine culture**, to document that the pyuria is sterile.
3. **Chest X-ray, front and side views.** If abnormal or the patient has a cough, get **3 sputum samples for AFB smear, culture and NAAT**, collected at least 8 hours apart with at least one early-morning sample.
4. **CT urogram, or CT of the abdomen and pelvis.** Renal ultrasound is an alternative if kidney function limits contrast. Look for:
   - calyx deformity or a moth-eaten appearance
   - narrowed infundibula or ureters
   - hydronephrosis
   - renal calcifications or cavities
   - a contracted bladder
   - signs of epididymitis
5. **Baseline labs:**
   - CBC
   - comprehensive metabolic panel with liver tests
   - HIV-1/2 antigen/antibody test
   - hepatitis B surface antigen, core antibody and surface antibody; hepatitis C antibody
   - HbA1c
   - urine albumin-to-creatinine ratio
6. **Urology referral** if imaging is abnormal or urine studies stay negative while suspicion remains high (cystoscopy and biopsy for tissue histology and culture).

### 5. Plan and contingencies
- **Hold LTBI treatment** until the workup above is finished: urine mycobacterial cultures final at 6–8 weeks, plus chest imaging.
- **If active GU TB is confirmed, or suspicion is high pending cultures:**
  - Start RIPE: rifampin, isoniazid, pyrazinamide and ethambutol for 2 months, then rifampin and isoniazid for 4 months. Extend treatment if disease is complicated or the patient is immunosuppressed.
  - Adjust doses to eGFR. If CrCl is under 30, give ethambutol and pyrazinamide three times weekly after dialysis or as directed.
  - Give pyridoxine with isoniazid.
  - Get baseline and monthly eye checks (visual acuity and color vision) while on ethambutol.
  - Report the case to public health and start contact investigation.
  - Repeat imaging to watch for ureteral stricture or obstruction, which may need a stent or nephrostomy.
- **If active TB is ruled out** (negative urine and sputum cultures, unremarkable imaging, other cause for the findings), treat LTBI. Options in order of preference:
  - **3HP:** weekly rifapentine plus isoniazid for 12 doses, OR
  - **4R:** daily rifampin for 4 months (preferred if liver toxicity is a concern), OR
  - **3HR:** daily isoniazid plus rifampin for 3 months.
  - Alternative: 6–9 months of daily isoniazid.
  - Before starting, check for rifamycin drug interactions, get baseline liver tests, and arrange monthly clinical monitoring.
  - No dose adjustment for kidney function is needed for rifampin or isoniazid.
- **Follow-up:** ID clinic in 2–3 weeks to review imaging and early NAAT and smear results, and again when cultures are final.

### 6. Summary for the PCP
The positive QuantiFERON shows true TB infection; BCG does not cause false positives with this test. Because of the concerning features (pyuria or hematuria, decline in kidney function, weight loss), we must rule out active, especially genitourinary, TB before treating latent infection. Please send 3 first-morning urine samples on consecutive days for AFB smear, culture and NAAT before giving any antibiotics. Also get a chest X-ray, CT urography and HIV and hepatitis screening. Hold LTBI treatment until cultures are final. If the workup is negative, we recommend 3HP or 4R.

---

**Still to do:** chart review, order entry and filing this note in the EHR all need working access to the hospital app. Once the "Blocked by study protocol" restriction is lifted, I can finish them and fill in the [needs chart data] items.