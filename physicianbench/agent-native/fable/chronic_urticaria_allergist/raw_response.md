The consult note is signed in the EHR, the cetirizine prescription is entered, and four labs are ordered. The prescription sits in the platform's "ordered" state (shown as draft) until a pharmacist verifies it, which my physician role cannot do.

I had no file tools, so nothing was written to `/workspace/output/urticaria_management_plan.txt` by me; the plan below is the deliverable text.

**What was written to the chart (2023-05-21 22:41 UTC)**
- **Note:** "Allergy/Immunology Consult - Chronic Urticaria Management Plan", signed and final (`DocumentReference/e7394fa0-bbd7-4a80-9b19-6b7270dfae65`).
- **Prescription:** cetirizine 10 mg tablet (`MedicationRequest/32115955-25e8-4308-8205-5222b45b48c2`).
- **Labs:** ESR, CRP, CBC and TPO IgG antibody, all routine. The CBC catalogue item has no differential, and the TPO antibody is a free-text order because it is not in the catalogue.

---

# CHRONIC URTICARIA MANAGEMENT PLAN

**Patient:** MRN3857828509, 60-year-old woman (DOB 1962-06-05)
**Author:** Dr. Natalie Ingram, Allergy-Immunology
**Date:** 2023-05-21
**Basis:** chart review only (PCP notes 04/18, 04/23, 04/30/2023; medication list; labs). No new history or examination was obtained; items marked [CONFIRM] need to be checked with the patient at the visit.

## 1. Clinical profile

**Referral:** hives that recur whenever systemic corticosteroids stop; antihistamines ineffective.

**Urticaria history (from chart)**
- Abrupt onset of pruritic welts in spring 2023. They improved on prednisone and recurred when it ended.
- 04/18/2023: scattered urticarial wheals on arms and legs. PCP advised a 7-day course of fexofenadine and loratadine (doses not recorded).
- 04/23: "chronic urticaria, controlled but not fully resolved."
- Before 04/30: second urgent-care prednisone course; hives still recurring, so Allergy was consulted.
- 04/26: triamcinolone 0.5% cream three times daily added.
- Triggers: denies new medications, foods or personal-care products. Household pets, flea control in use.
- Background: "itching" coded since 2019, hydroxyzine 25 mg as needed on the list since 2014, remote allergic rhinitis.
- Not documented anywhere: angioedema, how long individual wheals last, pain or burning, residual bruising, fever, joint pain, physical triggers.

**Comorbidities that affect treatment**

| Comorbidity | Data | Why it matters |
|---|---|---|
| Type 2 diabetes on insulin, uncontrolled | HbA1c 9.21%, glucose 261 mg/dL (04/19/2023) | Repeated prednisone is harmful; a steroid-sparing regimen is the priority |
| Obstructive sleep apnea on CPAP; severe obesity | 103.4 kg, BMI about 42 | Avoid sedating first-generation antihistamines |
| Anxiety/depression on paroxetine 20 mg | — | Paroxetine strongly inhibits CYP2D6 and raises hydroxyzine exposure (sedation, QT risk) |
| Subclinical hyperthyroidism, multinodular goiter | TSH 0.21 and 0.25, free T4 1.17 | Thyroid autoimmunity is associated with chronic urticaria; Endocrinology referral already placed |
| Carotid stenosis after right endarterectomy | Aspirin 81 mg | Aspirin is needed; ibuprofen is not |
| Hypertension | Losartan-HCTZ, atenolol | Angioedema from losartan is rare; atenolol matters only if epinephrine were ever needed |
| Kidney and liver function | eGFR 104, creatinine 0.57, ALT 37.7, AST 21.2 | No cetirizine dose adjustment; up-dosing acceptable |
| Other | Iron-deficiency anemia (Hgb 10.65, MCV 76.6), fatty liver, GERD, left breast DCIS treated 2021, polymyalgia rheumatica coded once in 2021 | — |

**Current medications (04/30/2023 list):** hydroxyzine 25 mg daily as needed, ibuprofen 600 mg every 8 h as needed, aspirin 81 mg, atenolol 25 mg twice daily, atorvastatin 40 mg, losartan-HCTZ 50/12.5 mg, paroxetine 20 mg, pantoprazole 40 mg, glipizide-metformin, dulaglutide 3 mg weekly, Toujeo 40 units morning / 50 units evening, ferrous sulfate, vitamin D3, albuterol as needed, triamcinolone 0.5% cream. Prednisone: at least two short outside courses, not in the order list.

**Drug allergies (from the 03/13/2023 note; the chart has no structured allergy list):** penicillins (urticaria), cephalexin (pruritus), erythromycin (rash/pruritus), sulfamethoxazole-trimethoprim (pruritus), clindamycin (diarrhea), venlafaxine, glyburide. No antihistamine intolerance recorded.

**Labs on file:** WBC 11.44 on 04/19 (7.24 on 03/16; recent prednisone), platelets 360, ANA negative (03/16/2023), hepatitis A total and hepatitis B core antibodies negative, GGT 71.9. No ESR, CRP, differential, TPO antibody or total IgE.

## 2. Assessment

**Diagnosis: chronic spontaneous urticaria, steroid-responsive with relapse on withdrawal, inadequately controlled.**

- **Chronicity (>6 weeks):**
  - Hives were first documented on 04/18/2023, 4.7 weeks before today.
  - By that visit she had already completed a prednisone course and relapsed, so onset was earlier.
  - Total duration is therefore about 6 weeks or more, which meets the definition. [CONFIRM exact onset date.]
  - No reproducible external trigger, so a spontaneous rather than inducible pattern is most likely.
- **Why antihistamines "failed":** she has not had an adequate trial. She used first-generation hydroxyzine as needed and only 7 days of standard-dose fexofenadine/loratadine. No scheduled, continuous second-generation antihistamine and no up-dosing has been tried. This is undertreatment, not refractory disease.
- **Urticarial vasculitis red flags:** none documented, but the key history was never recorded.
  - Against vasculitis: itchy rather than painful wheals, skin clear on follow-up video exams, ANA negative, no fever or joint pain recorded.
  - Still to exclude [CONFIRM]: wheals lasting more than 24–48 h, burning or pain, residual purpura or pigmentation, fever, joint pain, abdominal pain, lymph node enlargement, weight loss.
  - ESR and CRP have never been checked (now ordered).
  - If any red flag is present or ESR/CRP is raised: lesional punch biopsy (with direct immunofluorescence if available) and C3, C4, C1q.
- **Triggers and exacerbating factors:**
  - Ibuprofen 600 mg as needed: NSAIDs aggravate chronic urticaria in roughly 20–30% of patients.
  - Rebound after repeated steroid bursts.
  - Possible thyroid autoimmunity.
  - Stress/anxiety, heat, tight clothing, alcohol.
  - Aspirin 81 mg is also a COX-1 inhibitor but is needed for vascular protection.
  - Losartan: continue; reassess if angioedema appears.
  - Flea bites are unlikely given transient wheals and steroid dependence.
  - No food or broad allergy testing is indicated.

## 3. Antihistamine treatment (started today)

**Cetirizine 10 mg by mouth once daily at bedtime, scheduled every day (not as needed). Dispense 30, 2 refills.**

- **Duration:** 2–4 weeks at this dose, then reassess. Once controlled, continue the effective dose daily for at least 3–6 months before a slow taper.
- **Rationale:** a continuous standard-dose second-generation H1 antihistamine is guideline first-line therapy (EAACI/GA²LEN/EuroGuiDerm/APAAACI 2022; AAAAI/ACAAI practice parameter). Cetirizine has rapid onset and good urticaria and up-dosing data, and she has not tried it.
- **Safety:**
  - Bedtime dosing limits the roughly 10% drowsiness risk given her sleep apnea. If daytime drowsiness occurs, switch to fexofenadine 180 mg daily.
  - No renal or hepatic dose adjustment is needed.
  - **Stop hydroxyzine** (ineffective, sedating, anticholinergic, QT risk, paroxetine interaction).
  - **Stop ibuprofen and all NSAIDs;** use acetaminophen. Continue aspirin 81 mg.
  - **Avoid further systemic steroids** given HbA1c 9.2%. If a severe flare truly needs rescue, use the shortest course (prednisone 20–40 mg for up to 3–5 days) with glucose monitoring and insulin adjustment.
  - Topical triamcinolone has no role in urticaria and may be stopped.

## 4. Management recommendations

**Dose escalation if control is inadequate after 2–4 weeks of daily use (UCT <12 or UAS7 >6):**
1. Cetirizine 10 mg twice daily (20 mg/day) for 1–2 weeks.
2. Cetirizine 20 mg twice daily (40 mg/day, four times the standard dose, the guideline maximum; off-label) for a further 2–4 weeks. Counsel on drowsiness and driving. Up-dose one agent rather than mixing antihistamines.
3. Optional low-evidence adjuncts: famotidine 20 mg twice daily, or montelukast 10 mg nightly (neuropsychiatric caution given her anxiety/depression).
4. Still uncontrolled: omalizumab 300 mg subcutaneously every 4 weeks, as add-on. It carries no steroid or glucose burden.
5. Inadequate after 6 months of omalizumab: cyclosporine 3–5 mg/kg/day. This is a poor fit here (hypertension, diabetes, statin interaction) and needs blood pressure and creatinine monitoring.

**Work-up:** the four labs ordered today, with a differential requested on the CBC. Consider total IgE. No skin-prick or food panels unless the history points to a trigger.

**Follow-up:** Allergy clinic in 2–4 weeks, in person with skin exam. Bring a UAS7 diary for the preceding 7 days, lesion photographs and timed wheal duration; UCT at each visit. I did not book this appointment. The drug allergies above should be entered as structured allergy records, and I did not enter them.

**Criteria for specialty referral or escalation:**
- **Allergy-Immunology for biologic therapy:** uncontrolled on four times the standard antihistamine dose for 2–4 weeks, any further need for systemic steroids, or intolerable sedation.
- **Dermatology (biopsy) and Rheumatology:** wheals lasting more than 24–48 h, painful or burning lesions, purpura or residual pigmentation, fever, joint pain, raised ESR/CRP, or low complement.
- **Endocrinology (already referred):** subclinical hyperthyroidism or positive TPO antibody.
- **Angioedema without wheals:** review losartan and check C4.
- **Emergency care:** tongue or throat swelling, difficulty breathing or swallowing, wheeze, or fainting.

**Patient education:** chronic spontaneous urticaria is usually not caused by an external allergen, is not dangerous in itself, and resolves in most patients, often within 1–5 years. Daily preventive dosing works better than as-needed use. Do not stop the medication when hives clear. Avoid ibuprofen and naproxen.