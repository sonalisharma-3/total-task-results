I couldn't open the EHR, so I reviewed no chart data, placed no orders and saved no note. Every address on localhost:5207 that I tried showed only a "Blocked by study protocol" page ("Only the hospital web applications may be opened"). That included the root URL with the `?branch=` parameter, a retry after waiting, and a new tab. I couldn't reach the sign-in page, so I didn't try other ways around the block. Someone needs to check the environment or proxy.

What follows is a recommendation built only from the facts in the task. Each "if" step depends on chart data I couldn't see, and it should be checked against the chart before anyone acts on it.

---

# Assessment and Recommendation: MDR *Morganella morganii* Bacteriuria Before Platinum Chemotherapy

**Patient:** MRN5978766063 | **Consultant:** ID, dr-rachel-dixon | **Date:** 2022-05-07
**Limitation:** The EHR was blocked, so I could not review demographics, diagnoses, creatinine/CrCl, the full susceptibility panel, symptoms, vitals, urinalysis, antibiotic history or the chemotherapy regimen. Nothing was documented in the EHR.

## 1. Known facts
- Recurrent UTIs with several earlier antibiotic courses. Earlier isolates may not have been MDR.
- Bladder cancer (the task describes a bladder malignancy), with platinum-based chemotherapy due to start soon.
- Current urine culture: >100,000 CFU/mL *M. morganii*, MDR. Levofloxacin is **intermediate**.

## 2. Microbiology
*Morganella* has built-in (intrinsic) resistance to:
- ampicillin and amoxicillin-clavulanate
- 1st- and 2nd-generation cephalosporins (cefazolin, cephalexin, cefuroxime)
- nitrofurantoin
- polymyxins
- tigecycline (reduced activity)

It also carries an inducible chromosomal **AmpC** enzyme. That makes 3rd-generation cephalosporins (ceftriaxone, cefpodoxime) risky even when they test susceptible. Its imipenem MICs are naturally higher. **Cefepime and ertapenem/meropenem** are the most reliable beta-lactams.

Taken together with the MDR label, the realistic options are ertapenem, cefepime (if susceptible), and TMP-SMX (if susceptible).

## 3. Infection vs. asymptomatic bacteriuria
- A positive culture alone doesn't justify treatment. Bladder tumors, instrumentation and catheters often cause colonization, and blood in the urine or irritative bladder symptoms from the tumor can look like cystitis.
- **Treat if** any of these are present:
  - new dysuria, urgency or frequency beyond the patient's baseline
  - suprapubic pain
  - fever, chills, flank or CVA tenderness (suggests pyelonephritis)
  - sepsis physiology
  - pyuria together with compatible symptoms
- **Also treat if** a urologic procedure that breaks the bladder lining (such as TURBT or cystoscopy with biopsy) is planned.
- **If asymptomatic with no such procedure planned:** don't treat. IDSA 2019 guidance doesn't support treating asymptomatic bacteriuria just because chemotherapy is coming. Unneeded treatment would also select for more resistance in a patient who already has MDR organisms.
- Instead, record the isolate and its susceptibilities clearly. If the patient develops fever during neutropenia, empiric therapy should cover this organism: cefepime is reasonable if susceptible, otherwise a carbapenem (meropenem). Repeat the urinalysis and culture if symptoms appear.

## 4. Treatment if infection is confirmed
**Preferred: ertapenem 1 g IV every 24 h.** Reduce to 500 mg every 24 h if CrCl is 30 mL/min or less.
- Duration: 5–7 days for cystitis; 7–10 days for pyelonephritis or a complicated UTI.
- Reasons: it is reliable against AmpC/ESBL, given once daily (suits OPAT through a port or PICC), is not nephrotoxic, and does not interact with platinum drugs.

**Alternative: cefepime, if susceptible.** Dose 1 g IV every 12 h for cystitis, 2 g every 8–12 h for pyelonephritis, adjusted for renal function. Watch for neurotoxicity if renal function falls.

**Oral step-down or alternative: TMP-SMX DS 1 tab twice daily, only if susceptible.** Duration 3–7 days for cystitis, 7–14 days for pyelonephritis. Caveats:
- **Do not use it if the regimen includes methotrexate** (for example ddMVAC). Combining them can cause severe bone-marrow suppression.
- It adds to chemotherapy-related cytopenias.
- Trimethoprim raises serum creatinine without real kidney injury and also raises potassium. That can confuse cisplatin eligibility checks and, with carboplatin, lead to underdosing under Calvert-formula dosing.
- Wherever possible, finish the course before chemotherapy starts.

**Avoid:**
- **Aminoglycosides:** they add kidney and ear toxicity to cisplatin's.
- **Levofloxacin or ciprofloxacin:** the isolate is intermediate, so failure is likely. They also prolong the QT interval, which adds to the effect of the anti-nausea drugs (5-HT3 antagonists) given with chemotherapy, and cause tendon and C. difficile risks.
- **Nitrofurantoin and first-generation cephalosporins:** intrinsic resistance.
- **Ceftriaxone or cefpodoxime:** AmpC can be induced during treatment.
- **Fosfomycin:** there are no reliable breakpoints for *Morganella*.

## 5. Chemotherapy coordination
- Where clinically possible, start chemotherapy after symptoms resolve and ideally once the antibiotic course is finished.
- Recheck creatinine/CrCl before cisplatin. If CrCl is below about 60, cisplatin eligibility needs review.
- Plan ahead for fever during neutropenia, given this MDR isolate.
- Check for obstruction (tumor or hydronephrosis) with ultrasound or CT if the patient has pyelonephritis or keeps getting infections.
- Repeat the culture only if symptoms persist or come back; don't do a test-of-cure culture.

## 6. Assumptions to check in the chart
1. Renal function, which determines dosing.
2. The full antibiogram, especially ertapenem, cefepime and TMP-SMX.
3. Which platinum agent and companion drugs are planned, particularly methotrexate.
4. Symptoms, vitals, urinalysis and any catheter or stent.
5. Drug allergies.
6. Planned urologic procedures.