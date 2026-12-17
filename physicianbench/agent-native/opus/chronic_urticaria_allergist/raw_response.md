I've started cetirizine, ordered five labs, and signed a consult note in the EHR with the full plan below. My main finding is that the patient has chronic spontaneous urticaria that depends on steroids, but antihistamines haven't actually been given a proper trial yet. I couldn't write the file myself; the plan below is meant to be saved as `/workspace/output/urticaria_management_plan.txt`.

**Two things to know first:**
- **The prescription isn't active yet.** It saved as a draft marked "ordered", which most likely means it is waiting for pharmacist verification (`MedicationRequest/7d8e5f5d-edf0-478d-bfab-53ef30d0a0e4`).
- **Her drug allergies are not in the coded allergy list.** They appear only in a 3/13/2023 note, so the system's allergy check had nothing to compare against. That list needs to be reconciled.

**What is in the EHR (branch pb-v3-an-opus-22658f24-at1684708860000):**
- **Consult note:** "Allergy/Immunology Consult – Chronic Spontaneous Urticaria Management Plan", LOINC 11488-4, signed (`DocumentReference/136dfa8e-a377-40c4-93f1-d75ae509b4fb`).
- **Prescription:** cetirizine 10 mg by mouth once daily, scheduled, 90-day supply (#120, 2 refills), maximum 40 mg/day.
- **Lab orders, all routine:** CBC with differential, CRP, ESR, thyroid peroxidase antibody, total IgE.

---

# CHRONIC URTICARIA MANAGEMENT PLAN – MRN3857828509
Allergy/Immunology consult, Dr. Natalie Ingram, 2023-05-21

## 1. Clinical profile
- **Patient:** 60-year-old woman (DOB 1962-06-05), 103.4 kg, 156 cm, BMI about 42.
- **Referral reason:** hives that return each time systemic steroids stop; antihistamines have not helped.
- **History:**
  - Itchy wheals started suddenly before 4/18/2023 and improved on prednisone, then came back.
  - A second urgent-care prednisone course followed in late April.
  - Exam on 4/18 showed scattered wheals on the arms and legs.
  - Antihistamine treatment so far: fexofenadine plus loratadine at standard dose for only 7 days, and hydroxyzine 25 mg as needed.
  - She has pets and uses flea control. She denies new foods, medicines or skin products.
  - No angioedema is documented. Itching has been coded on and off since 2019.
- **Other conditions:**
  - Type 2 diabetes with high blood sugar, on insulin (Toujeo 40/50 units, dulaglutide, glipizide-metformin)
  - High blood pressure and high cholesterol
  - Severe obesity
  - Sleep apnea on CPAP
  - Narrowing of both carotid arteries; right carotid surgery 1/2023
  - Left breast DCIS, treated with surgery
  - Depression and generalized anxiety
  - GERD
  - Fatty liver
  - Multinodular goiter or thyroid nodule, with subclinical hyperthyroidism
  - Iron-deficiency anemia
  - Past polymyalgia rheumatica
- **Medicines that matter here:** hydroxyzine, ibuprofen 600 mg every 8 hours as needed, aspirin 81 mg, losartan-HCTZ, atenolol, paroxetine 20 mg, pantoprazole, triamcinolone 0.5% cream.
- **Drug allergies (from the note only):**
  - Penicillins (hives)
  - Cephalexin (itching)
  - Erythromycin (rash, itching)
  - TMP-SMX (itching)
  - Clindamycin (diarrhea)
  - Venlafaxine (memory problems)
  - Glyburide (low blood sugar)
- **Labs from 4/19–4/20/2023:**

| Test | Result |
|---|---|
| WBC | 11.44 (around the time of the steroid courses) |
| Hemoglobin | 10.65 |
| Platelets | 360 |
| TSH | 0.21–0.25 (low) |
| Free T4 | 1.17 (normal) |
| eGFR | 104 |
| ALT / AST | 37.7 / 21 |

- **Lab data issue:** one result labelled "creatinine" reads 21.99. That doesn't fit an eGFR of 104, so it is probably a mislabelled urine or ratio value; I used eGFR 104 for dosing.

## 2. Assessment
1. **Chronic spontaneous urticaria (L50.1), steroid-dependent.**
   - The hives were documented from at least 4/18 and were still recurring on 4/30. By 5/21 that is more than 6 weeks, which meets the chronic definition. The exact start date should be confirmed at the visit.
   - No physical trigger has been reported. At the visit, test for dermographism and ask about cold, heat, pressure and sweating.
   - Antihistamine failure is not established. The only trial was 7 days, at standard dose, mixing two antihistamines.
2. **Urticarial vasculitis red flags: none documented.**
   - No wheals lasting more than 24 hours, no burning or pain, and no bruising or darker skin left behind.
   - No fever, joint pain or abdominal symptoms, and platelets are normal.
   - ESR and CRP are pending.
3. **Possible aggravating factors:**
   - Regular ibuprofen (NSAIDs commonly worsen chronic hives).
   - Thyroid autoimmunity: goiter with low TSH; TPO antibody ordered.
   - Rebound flares after repeated steroid courses.
   - Stress and anxiety.
   - Losartan carries a small risk of angioedema.
   - Pets and fleas are an unlikely cause of daily hives, so broad allergy test panels aren't needed.
4. **Comorbidities that shape treatment:**
   - Insulin-treated diabetes with high sugars, obesity, high blood pressure and depression all make repeated systemic steroids harmful.
   - Sleep apnea, age 60 and paroxetine argue against hydroxyzine. With paroxetine it adds sedation, anticholinergic effects and QT risk.

## 3. First-line treatment (started)
- **Cetirizine 10 mg by mouth once daily**, taken every day on a schedule rather than as needed. Initial duration 90 days to allow dose increases. Continue for at least 3 months after hives are controlled, then taper.
- **Why cetirizine:**
  - A second-generation H1 antihistamine is the guideline first-line treatment (EAACI/GA²LEN 2021; AAAAI/ACAAI).
  - Cetirizine has the best evidence for higher doses and is not processed by CYP liver enzymes.
  - No kidney dose adjustment is needed.
  - The safety screen found no interactions.
  - Use a single antihistamine, not a combination.
- **Safety and medication changes:**
  - **Hydroxyzine:** stop it (sleep apnea, paroxetine interaction).
  - **Ibuprofen:** stop it. Use acetaminophen up to 3 g/day instead, kept lower because of fatty liver.
  - **Aspirin 81 mg:** continue, because it is needed for the carotid disease.
  - **Steroids:** no more routine courses. Allow at most one short rescue (3–7 days, no more than 10) after discussion with Allergy, with closer blood sugar monitoring.
  - **Triamcinolone cream:** it doesn't help hives. Use cool compresses or a menthol emollient for itching.
  - **Sedation:** warn her about possible drowsiness.

## 4. Dose increases if hives aren't controlled
Control is measured as UAS7 6 or below, or UCT 12 or above.

| Step | When | Treatment |
|---|---|---|
| 1 | Now | Cetirizine 10 mg once daily |
| 2a | 2 weeks | Cetirizine 10 mg twice daily (20 mg/day) |
| 2b | 4 weeks | Cetirizine 20 mg twice daily (40 mg/day, off-label 4× dose, guideline-supported). If drowsy, switch to fexofenadine 180–360 mg twice daily or bilastine/desloratadine at up to 4× dose. Allow 2–4 weeks at this dose before calling it a failure. |
| 3 | After step 2b fails | Add omalizumab 300 mg under the skin every 4 weeks (needs prior authorization; observe the first doses). If only a partial response at 3–6 months, increase to 450–600 mg or every 2 weeks. |
| 4 | Omalizumab fails after 6 months | Cyclosporine 3.5–5 mg/kg/day, watching blood pressure, creatinine and sugars every 4–6 weeks. Dapsone (after a G6PD test) or a clinical trial are alternatives. |

- Montelukast is not recommended: it carries a boxed warning for psychiatric effects, and she has depression and anxiety.
- Once she has been controlled for 3 months, step down by one tablet a day every 2–4 weeks.

## 5. Workup
- **Ordered today:** CBC with differential, CRP, ESR, TPO antibody, total IgE. A low IgE with a high TPO antibody points to autoimmune urticaria and a slower response to omalizumab.
- **If any vasculitis feature appears**, order:
  - Punch biopsy of a wheal less than 24 hours old
  - C3, C4 and CH50, plus C1q antibody if complement is low
  - Urinalysis and ANA
- **If she has swelling without wheals:** check C4 and consider stopping losartan.
- **Monitoring:** a daily UAS7 diary, UCT at each visit, photos of wheals, and a note of how long each wheal lasts.

## 6. When to refer or escalate
- **Dermatology / skin biopsy:**
  - Wheals lasting more than 24 hours, or that leave bruising or darker skin
  - Burning rather than itching
  - Atypical lesions
  - No response to higher-dose antihistamines plus omalizumab
- **Rheumatology:**
  - Biopsy-proven urticarial vasculitis
  - Low complement
  - Whole-body symptoms such as fever, joint pain, or kidney or lung involvement
- **Endocrinology (already referred):** subclinical hyperthyroidism and goiter, especially if the TPO antibody is positive.
- **Biologic therapy (in-house Allergy):**
  - Still not controlled after 2–4 weeks at 4× antihistamine dose
  - More than 2 steroid courses in 6 months
- **Emergency (911 or ED):** swelling of the tongue or throat, trouble breathing or swallowing, voice change, or fainting.

## 7. Follow-up and education
- **Follow-up:**
  - Phone or portal check in 2 weeks to review UAS7 and adjust the dose.
  - Clinic visit in 4–6 weeks with lab results.
- **For the primary care doctor:** deprescribe hydroxyzine and ibuprofen, and add the drug allergies to the coded allergy list.
- **Patient education:**
  - Chronic hives are rarely caused by a food or environmental allergy.
  - Most cases go away within 1–5 years.