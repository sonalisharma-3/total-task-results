I've written the assessment and plan, placed 8 orders, and saved the note in the EHR (`DocumentReference/a44a6d1b-…`). The note is still a preliminary draft: the EHR only lets new notes start as preliminary, and it needs your signature to become final. The orders are active (7 labs plus a referral to the infusion center for IV iron).

Two things to know first:
- **No hematology e-consult response is in the chart.** I searched the notes and found no message, order or task records. Where the note says the oral iron plan is "per hematology e-consult", that is my own recommendation. Please check it against the actual consult reply.
- **I also wrote a test note that was never saved.** While trying to save through the structured tool, I ran a test write in check-only mode. It returned a record id but nothing was written. I then saved the real note through the EHR website. The EHR's audit log showed no writes for this patient. I confirmed the note exists by searching the patient's notes.

---

# Iron Deficiency Anemia – Clinical Assessment and Management Plan
**Patient:** MRN8523280142 · 64-year-old woman · **Date:** 2022-10-08 · **Author:** Dr. Francisco Ortiz, Internal Medicine (primary care)
**Context:** Hematology e-consult reply about outpatient IV iron, because she can't tolerate oral iron.

## 1. Key data
**Iron studies and blood counts**

| | 3/8/22 | 8/24–8/28/22 |
|---|---|---|
| Ferritin (ng/mL) | 15.7 | **16.4** |
| Iron saturation, TSAT (%) | 11.9 | **7.3** |
| Iron-binding capacity, TIBC (µg/dL) | 418 | **425** |
| Serum iron (µg/dL) | — | 28.5 |
| Hemoglobin (g/dL) | 9.9 (2/22), 11.4 (5/22) | **9.6** |
| MCV (fL) | 92–94 | **87** |

- Other counts (8/28): MCH 27.6, RDW 12.8, platelets 221, WBC 6.6.
- Chemistry (8/28): creatinine 1.23, eGFR 50 (CKD stage 3a), sodium 131, calcium 9.1, phosphorus 3.6, albumin 4.1, normal liver enzymes, INR 1.1.
- Weight 63.5 kg (9/17/22).
- Never checked: B12, folate, reticulocyte count, celiac tTG. Celiac IgA was normal in 2010.

**Comorbidities that affect iron:**
- Kidney: CKD 3a with frequent kidney injuries.
- Liver: hepatitis C cirrhosis, cured in 2017; no varices.
- Pancreas: chronic pancreatitis with low fecal elastase (102).
- Stomach and esophagus: chronic gastritis and reflux on pantoprazole 40 mg daily; esophageal spasm (Botox to the lower esophagus 5/2022).
- Bowel: opioid-related bowel problems.
- Colon: positive FIT stool test in 2020; colonoscopy 12/2020 showed tubular adenomas and a sessile serrated polyp; next due 12/2023.
- Bladder: neobladder built from ileum, emptied by self-catheterization; repeated cystoscopy and Botox (last 10/2/22).
- Cancer: new left lower lobe squamous cell lung cancer, cT2bN0M0, radiation (SBRT) planned.
- Bone: osteoporosis; zoledronic acid planned.
- Other: methadone, current smoker, difficult IV access.

**Medicines that affect iron:**
- Pantoprazole: less stomach acid means less iron is absorbed.
- Calcium/vitamin D: calcium blocks iron if taken at the same time.
- Aspirin was already stopped. No blood thinners and no NSAIDs by mouth.

## 2. Assessment
1. **Moderate iron deficiency anemia (Hgb 9.6) with truly empty iron stores.**
   - Ferritin below 30 confirms iron deficiency even with CKD, inflammation or cancer.
   - TSAT 7% and a high TIBC fit.
   - MCV is still normal but falling (94 → 87), meaning red cells are becoming iron-starved.
   - TSAT fell from 12% to 7% despite diet changes, and she cannot take oral iron.
   - Anemia from CKD or cancer may add to it, but cannot explain values this low.
2. **Likely causes (several at once):**
   - Poor absorption: long-term PPI, gastritis, gut dysmotility, pancreatic insufficiency; celiac disease not yet ruled out.
   - Hidden GI bleeding: past positive FIT and polyps, gastritis, possible bleeding stomach lining from cirrhosis.
   - Urinary/procedure losses: blood in urine after repeated bladder procedures, plus frequent blood draws.
   - Low intake: chronic nausea.
   - She is postmenopausal, so GI bleeding has to be ruled out.
3. **CKD 3a:** IV iron is appropriate, and iron sucrose and ferumoxytol need no kidney dose change. An epoetin-type drug is not needed now: replete iron first, then reassess (and use caution with active cancer).
4. **Osteoporosis plus planned zoledronic acid:** avoid ferric carboxymaltose, which can lower phosphate and soften bone.

## 3. Treatment plan
**A. Oral iron (optional add-on; must not delay IV iron)**
- **Main option:** ferrous sulfate 325 mg (65 mg elemental iron) **every other day**, one morning dose.
  - Take with vitamin C or orange juice.
  - Every-other-day dosing improves absorption and causes fewer stomach side effects.
- **Gentler option:** ferrous gluconate 324 mg (38 mg elemental) every other day.
- Take at least 2 hours apart from pantoprazole, calcium, antacids, tea/coffee and dairy.
- Use MiraLAX for constipation. Stop if she can't tolerate it.
- Hold on IV iron days and for about 1 week after the IV course.
- With GI, see whether the PPI can be reduced (e.g., pantoprazole 20 mg). If it must continue at full dose, IV iron remains the main treatment.

**B. IV iron (main treatment; infusion center referral entered)**
- **Iron deficit:** 63.5 kg × (13 − 9.6) × 2.4 + 500 ≈ **1,000 mg**.
- **Preferred:** iron sucrose (Venofer) 200 mg IV over 15–30 minutes × 5 doses within 14 days = 1,000 mg.
- **If fewer IV starts are needed (difficult access):**
  - Ferumoxytol 510 mg IV × 2, given 3–8 days apart. It affects MRI for up to 3 months, so coordinate with oncology imaging.
  - Or ferric derisomaltose 1,000 mg as a single dose.
- **Avoid** ferric carboxymaltose.
- **Precautions:**
  - No test dose needed; watch her for 30 minutes after each infusion, with an allergic-reaction protocol available.
  - Hold if she has an active infection. Her bladder bacteria from catheterization only need treatment if she has symptoms.
  - Schedule around her lung radiation and the zoledronic acid infusion.
- **Goals:**
  - Ferritin above 100 (ideally 100–500).
  - TSAT above 20% (ideally 20–30%).
  - Hemoglobin up by at least 1–2 g/dL within 4–8 weeks, ideally to 11–12 or higher.
- **Re-dose** if ferritin falls below 100, TSAT below 20%, or hemoglobin drops.

**C. Finding the cause**
- **Labs ordered now (before infusion):** CBC, iron panel with ferritin, reticulocyte count, B12 (neobladder made from ileum plus long-term PPI), folate, celiac tTG-IgA, 25-OH vitamin D.
- **GI questions:**
  - Repeat upper and lower endoscopy before the 12/2023 colonoscopy due date?
  - Capsule endoscopy if both are unrevealing.
  - Duodenal biopsies for celiac or atrophic gastritis, H. pylori status, and possible bleeding stomach lining from cirrhosis.
  - Lowering the PPI.
  - Repeat FIT stool test in the meantime.
- **Urology:** measure blood in the urine (urinalysis with microscopy).
- **Ongoing measures:** no aspirin or NSAIDs by mouth, combine blood draws to limit blood loss, continue the smoking-cessation program.

## 4. Monitoring and follow-up
- CBC and reticulocyte count 2–4 weeks after IV iron starts. Reticulocytes should rise in 7–10 days.
- Iron panel, ferritin and CBC **4–8 weeks after the last IV dose**, not sooner (IV iron makes these read falsely high).
- After that, every 3 months for a year, then every 6 months; relapse is likely.
- Kidney labs (BMP/eGFR) as part of routine CKD care. Check phosphorus if any high-dose iron that lowers phosphate is ever used.
- **If hemoglobin doesn't respond once iron is replete:** look again at anemia from CKD or inflammation (ask hematology/nephrology about an epoetin-type drug), B12/folate deficiency, a bone-marrow problem, or ongoing bleeding.
- **Warning signs to teach her:** black or bloody stools, vomiting blood, chest pain, worsening breathlessness, fainting. Transfuse only if she has symptoms or hemoglobin is below 7–8.
- Primary care follow-up (video is fine) 4–6 weeks after IV iron. Ask hematology again if the response is poor or she keeps needing IV iron.
- Call her by phone to go over the plan and book the infusions.

## Orders placed in the EHR (active)
- Iron studies panel (iron, TIBC, TSAT, ferritin)
- CBC
- Reticulocyte count
- Vitamin B12
- Folate
- tTG-IgA
- 25-OH vitamin D
- Referral to infusion center for IV iron (iron sucrose 200 mg × 5; ferumoxytol 510 mg × 2 as alternative)

The IV iron is only a referral with the regimen written in its text. No iron prescription was entered: the order tool only creates service requests, not medication orders. The infusion center's treatment plan (which also covers zoledronic acid) still has to be entered and signed. No GI or urology message was sent; those items are listed for follow-up only.