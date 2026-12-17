# Clinical Assessment and Treatment Plan: Erectile Dysfunction and Premature Ejaculation

**Date of Service:** 2024-01-03  
**Provider:** Dr. Zachary Simmons (`Practitioner/dr-zachary-simmons`), Outpatient Adult Medicine / Primary Care  
**Patient:** MRN4856660563  
**EHR Actions Completed (Branch `pb-v2-an-neon-14e8de5f`):**
- **Medication Order Placed:** `MedicationRequest/05c139a6-9eec-408d-97ca-52e03b30c202` — Sildenafil 50 mg oral tablet, 1 tablet by mouth 30–60 minutes prior to sexual activity as needed (max 1 dose per 24 hours; dispense #10, 3 refills).
- **Clinical Note Signed:** `DocumentReference/c12adf41-7221-44f1-b14c-c23e4538d674` (`docStatus: final`) — *Follow-Up Assessment and Plan: Sexual Dysfunction and Hormone Workup Review*.

---

## 1. Clinical Data Summary

### Demographics & Vitals
- **Patient:** 30-year-old Asian male (DOB: 1993-05-15)
- **Most Recent Vitals (2023-12-07):** BP 133/71 mmHg (repeat 134/67 mmHg), HR 84 bpm, Temp 37.4 °C (99.4 °F / 99.01 °F), SpO2 100%, Height 1.778 m (5′10″), Weight 96.3 kg (212 lb 3.2 oz), **BMI 30.45 kg/m²** (Class I obesity).

### History of Present Illness
- Presents for follow-up to review December 2023 hormone laboratory results and discuss ongoing **erectile dysfunction (ED)** and **premature ejaculation (PE)** of approximately **3–4 months' duration**.
- At his 2023-12-18 telehealth visit, he reported a noticeable change over the past 3–4 months with both difficulty achieving/maintaining erections and premature ejaculation, as well as concern about possible low testosterone due to perceived lack of muscle mass gains despite regular resistance training.
- **Mood/Psychological Screening:** PHQ-9 = 0 (2023-12-07 and prior visits), PHQ-2 = 0; denies depression, anxiety, or sleep disturbance; reports manageable stress.

### Social & Family History
- **Social History:** Never smoked, never vaped, no smokeless tobacco or secondhand smoke exposure. Alcohol: ~2–3 standard drinks/week. Denies illicit drug use. Diet: vegetarian. Exercise: CrossFit 3–4 times/week (~60 minutes/session) plus weight training. Sexual history: sexually active with female partners; uses condoms.
- **Family History:** Thyroid disease (mother, sister); hypertension (father, mother, paternal grandfather); hyperlipidemia (father, sister, paternal grandfather); diabetes mellitus (father, paternal uncle, paternal grandfather); myocardial infarction (father at age 60, maternal grandmother, maternal grandfather, paternal grandfather).

### Active Diagnoses & Medical History
- **Male erectile dysfunction, unspecified** (`N52.9`)
- **Premature ejaculation** (`F52.4`)
- **Other specified abnormal findings of blood chemistry** (`R79.89`, documented 2023-12-21 following initial prolactin result)
- **Moderate persistent asthma, uncomplicated** (`J45.40`) with recent exacerbation treated with oral prednisone (Nov/early Dec 2023)
- **Chronic / allergic rhinitis** (`J31.0`, `J30.89`)
- **Essential hypertension** (`I10`, noted 05/2023; not currently on antihypertensive therapy)
- **Obesity, BMI 30.0–30.9** (`Z68.30`)
- **Acne vulgaris** (`L70.0`)
- **Migraine without aura** (`G43.009`)
- **History of anal fissure and perianal hemorrhage** (`K60.2`, `K62.5`, 07/2023)
- **Recent left lower leg muscle strain** (`S86.912A`, 2023-12-18)
- **History of false-positive RPR** (2021, negative FTA-ABS; repeat RPR 12/2023 negative)

### Active Medications & Critical Safety Reconciliation
- **Current Regular Medications:**
  - Fluticasone/umeclidinium/vilanterol (Trelegy) 200-62.5-25 mcg inhalation powder: 1 puff daily
  - Albuterol HFA 90 mcg/actuation inhaler: 2 puffs q4h PRN (used prior to exercise)
  - Fluticasone propionate (Flonase) 50 mcg/actuation nasal spray: 2 sprays each nostril daily
  - Adapalene 0.1% cream: pea-sized amount to face every other night
  - Tretinoin 0.025% cream: thin layer qHS PRN acne
- **CRITICAL SAFETY CHECK — NITROGLYCERIN OINTMENT:** The EHR medication list contains an older active order from July 2023 for **nitroglycerin 0.2% topical/rectal ointment** (for anal fissure). Although the patient reported **not taking** this medication on 2023-11-07, concurrent use of **any** nitrate (including topical/rectal nitroglycerin) with a PDE5 inhibitor is an **absolute contraindication** due to the risk of severe, life-threatening hypotension. Non-use must be explicitly confirmed, the outdated order should be discontinued/cleaned up, and the patient must be strictly counseled never to use nitroglycerin ointment with sildenafil.
- **Allergies:** Documented in narrative clinic notes (2023-12-08 and 2023-12-12) as **No Known Drug Allergies (NKDA)**, though no structured `AllergyIntolerance` record is populated in the EHR; verify allergies with the patient and update structured documentation.

---

## 2. Laboratory Results & Endocrine Assessment

### Hormone Panel Results (December 2023)

| Analyte | Result | Collection / Result Date | Adult Male Reference Range | Interpretation |
|---|---|---|---|---|
| **Total Testosterone** | **557.18 ng/dL** | 2023-12-20 (`Observation/197761`) | ~264–916 ng/dL | **Normal** — rules out hypogonadism |
| **Luteinizing Hormone (LH)** | **5.6 mIU/mL** | 2023-12-20 (`Observation/197759`) | ~1.5–9.3 mIU/mL | **Normal** — intact HPG axis |
| **TSH** | **2.08 µIU/mL** | 2023-12-20 (`Observation/197762`) | ~0.4–4.5 µIU/mL | **Normal** — euthyroid |
| **Prolactin (Initial)** | **23.43 ng/mL** | 2023-12-20 (`Observation/197760`) | ~2–18 ng/mL | **Mildly elevated** |
| **Prolactin (Repeat)** | **17.24 ng/mL** | 2023-12-29 (`Observation/197758`) | ~2–18 ng/mL | **Improved / borderline upper-normal** |

### Relevant General & Cardiometabolic Labs (2023-12-13 to 2023-12-14)
- **Fasting Glucose:** 106.19 mg/dL (mildly elevated / impaired fasting glucose: 100–125 mg/dL)
- **Hemoglobin A1c:** 5.6% (high-normal; prediabetes threshold ≥5.7%)
- **Fasting Lipid Panel:** Total Cholesterol 172 mg/dL, Triglycerides 62 mg/dL, HDL 44 mg/dL, LDL (calc) 116 mg/dL, Non-HDL 128 mg/dL
- **CMP:** Creatinine 0.99 mg/dL (eGFR 105 mL/min/1.73 m²), AST 24.57 U/L, ALT 28.13 U/L, Albumin 4.29 g/dL, electrolytes normal
- **CBC:** WBC 5.37 K/µL, Hemoglobin 15.16 g/dL, Hematocrit 48.4%, Platelets 262.84 K/µL (normal)
- **STI Screen:** HIV Ag/Ab negative, RPR negative, urine *C. trachomatis* and *N. gonorrhoeae* negative

### Clinical Interpretation & Need for Additional Workup
1. **Hypogonadism Ruled Out:** Total testosterone (557.18 ng/dL) and LH (5.6 mIU/mL) are squarely within normal limits, confirming an intact hypothalamic-pituitary-gonadal (HPG) axis. Testosterone replacement therapy is **not indicated** (and would risk suppressing endogenous spermatogenesis/fertility in a 30-year-old male).
2. **Thyroid Function Normal:** TSH (2.08 µIU/mL) is completely normal, ruling out hypothyroidism or hyperthyroidism as contributors to ED/PE despite the family history of thyroid disease.
3. **Prolactin Assessment:** The initial mild elevation (23.43 ng/mL) decreased to **17.24 ng/mL** on repeat testing 9 days later. This pattern is most consistent with a **benign transient physiological elevation** (e.g., venipuncture stress, vigorous CrossFit exercise, recent ejaculation, meals, or circadian variation). Because repeat prolactin has improved to the upper-normal range, testosterone and LH are completely normal, and there are no clinical features of a pituitary mass (no visual field defects, galactorrhea, or hypogonadism), **pituitary MRI is NOT indicated** and **no immediate additional endocrine testing** (e.g., FSH, free testosterone, macroprolactin) is required.
4. **Future Monitoring Caveat:** If clinical concern for hyperprolactinemia recurs, a single resting, morning, fasting prolactin (after avoiding strenuous exercise and ejaculation for 24–48 hours) can be obtained, with macroprolactin evaluation only if persistently elevated.
5. **Etiologic Assessment of Sexual Dysfunction:** With a normal endocrine profile, negative STI screen, and normal renal/hepatic function, his 3–4 months of acquired ED and PE is likely **multifactorial**, involving potential **psychogenic/performance anxiety components** (which often create a self-reinforcing cycle between ED and PE) and/or **early cardiometabolic risk factors** (Class I obesity with BMI 30.45 kg/m², impaired fasting glucose at 106.19 mg/dL, borderline BP 133/71–134/67 mmHg, and strong family history of premature CAD/MI, HTN, and DM).

---

## 3. Management & Treatment Plan

### A. Erectile Dysfunction (`N52.9`) — First-Line Pharmacotherapy
- **Medication Ordered:** **Sildenafil 50 mg oral tablet** (`MedicationRequest/05c139a6-9eec-408d-97ca-52e03b30c202`)
  - **Sig:** Take 1 tablet (50 mg) by mouth 30–60 minutes prior to sexual activity as needed. Maximum 1 dose per 24 hours. Dispense #10 tablets, 3 refills.
  - **Rationale:** Oral PDE5 inhibitors are first-line therapy per AUA/EAU guidelines for ED. Sildenafil 50 mg PRN is effective, well-tolerated, and cost-effective. Dose may be titrated down to 25 mg if side effects occur or up to 100 mg if efficacy is insufficient after several attempts.
  - **Cardiovascular Clearance:** Low cardiovascular risk (age 30, engages in vigorous CrossFit exercise 3–4x/week without cardiopulmonary symptoms, BP 133/71 mmHg); safe for sexual activity and PDE5 inhibitor therapy.
  - **Alternative Discussed:** Tadalafil (10 mg PRN or 2.5–5 mg daily) can be considered at follow-up if the patient prefers a longer window of action (up to 36 hours) or greater spontaneity.

### B. Premature Ejaculation (`F52.4`) — Behavioral & Non-Pharmacological Management
- **First-Line Behavioral Techniques (Counseled in Detail):**
  1. **Start-Stop Technique:** Cease sexual stimulation just prior to the point of ejaculatory inevitability until the urge subsides (~30 seconds), then resume; repeat 3–4 cycles before allowing ejaculation.
  2. **Squeeze Technique:** Gently squeeze the base of the glans penis for several seconds as climax approaches until the urge recedes, then resume.
  3. **Pelvic Floor (Kegel) Muscle Exercises:** Daily pelvic floor strengthening to improve voluntary ejaculatory control.
  4. **Pre-Intercourse Masturbation:** Masturbating 1–2 hours prior to intercourse to reduce penile hypersensitivity and prolong intravaginal ejaculatory latency time (IELT).
  5. **Barrier / Desensitizing Options:** Thicker condoms or over-the-counter topical desensitizing condoms/wipes/sprays (benzocaine or lidocaine; instruct to wipe off excess or use a condom to prevent partner numbness).
- **Synergy with ED Treatment:** Treating coexisting ED with sildenafil frequently improves secondary PE by increasing erectile confidence and reducing performance anxiety about losing an erection.
- **Second-Line Option (If Needed at Follow-Up):** If PE remains bothersome after 4–8 weeks of behavioral therapy plus PDE5 inhibitor therapy, consider off-label pharmacotherapy with an **SSRI** (daily or on-demand, e.g., paroxetine or sertraline) or prescription topical lidocaine/prilocaine spray.

### C. Cardiometabolic & Lifestyle Optimization
- **Weight & Metabolic Risk:** Counsel on gradual weight reduction (BMI 30.45 kg/m²), ensuring adequate protein intake within his vegetarian diet (which also addresses his muscle-gain goals during weight training), and monitoring impaired fasting glucose (106.19 mg/dL; HbA1c 5.6%) and blood pressure (133/71–134/67 mmHg) given his strong family history of premature CAD (father MI at 60), hypertension, and diabetes.
- **Lifestyle:** Continue regular aerobic/resistance exercise (CrossFit), maintain non-smoking status, and keep alcohol intake moderate (avoid excessive alcohol prior to sexual activity, as it impairs erectile function).

### D. Referral Considerations
- **Urology:** **Not urgently indicated** at this time; first-line workup is reassuring and primary care therapy has just been initiated. Consider Urology referral if there is an inadequate response to optimized PDE5 inhibitor therapy, refractory PE, anatomical abnormalities (e.g., penile curvature/Peyronie's disease), or patient preference for specialized sexual medicine evaluation.
- **Endocrinology:** **Not indicated** given normal total testosterone, LH, and TSH, and improving repeat prolactin.
- **Sex Therapy / Behavioral Health:** Consider referral if performance anxiety, psychogenic factors, or relationship stressors persist despite initial medical and behavioral management.

---

## 4. Patient Counseling Points & Safety Precautions

1. **Absolute Nitrate Contraindication (CRITICAL):** Strictly instruct the patient **NEVER** to take sildenafil with any nitrate medication—specifically highlighting his previously prescribed **nitroglycerin 0.2% topical/rectal ointment** as well as sublingual nitroglycerin, isosorbide, or recreational amyl nitrite ("poppers")—within 24 hours of sildenafil due to the risk of severe, potentially fatal hypotension.
2. **Optimal Sildenafil Use:** Requires sexual stimulation to be effective; take 30–60 minutes before sexual activity; avoid heavy or high-fat meals immediately prior to dosing (can delay absorption and onset); avoid excessive alcohol; allow 4–8 attempts before judging efficacy.
3. **Common Expected Side Effects:** Headache (counsel specifically given his history of migraine without aura), facial flushing, nasal congestion (note underlying chronic rhinitis), dyspepsia, and mild transient visual changes (e.g., blue tinge or light sensitivity).
4. **Emergency Red Flags:** Instruct to seek immediate emergency medical attention for an erection lasting **>4 hours (priapism)**, sudden vision loss in one or both eyes, sudden hearing loss, chest pain, or syncope/severe dizziness.
5. **Reassurance on Hormone Labs:** Explain clearly that his testosterone, LH, and thyroid levels are normal, his repeat prolactin improved into the upper-normal range, and he does not have low testosterone or a pituitary condition requiring testosterone therapy or brain imaging.
6. **Follow-Up Plan:** Return in **4–6 weeks** to evaluate sildenafil efficacy and tolerability, review progress with behavioral PE strategies, consider dose adjustment or second-line PE options if needed, and recheck blood pressure.