# Chronic Urticaria Management Plan
Patient MRN3857828509 · Allergy/Immunology consult · 2023-05-21 · Dr. Natalie Ingram

## What was saved in the EHR
- **Prescription:** fexofenadine 180 mg, saved as MedicationRequest/a7c4ffff-… The system only accepts new prescriptions as draft/"ordered", so it still needs verification or activation.
- **Labs ordered (routine):** CBC with differential, CRP, anti-TPO antibody, and total IgE.
- **Consult note:** DocumentReference/9572a411-…, saved as preliminary. It holds a short version of this plan, so this document is the complete one.
- **Output file:** I have no file tools, so `/workspace/output/urticaria_management_plan.txt` was not written by me. This response is the deliverable.

## 1. Clinical profile
- **Patient:** 60-year-old woman (born 1962-06-05; the notes call her 60).
- **Allergies:** not documented in the chart. This is not the same as NKDA. I need to confirm allergies and drug-trigger history with her.
- **Urticaria on the problem list:** L50.9 first appears 2023-04-18.
- **Referral note (2023-04-30):** hives keep recurring despite "anti-allergy therapy". She went to urgent care and got another prednisone course. A prednisone order is not in the chart.
- **Antihistamines in the chart:**
  - On 2023-04-18 the plan was a 7-day course of fexofenadine plus loratadine, with no dose or follow-up documented.
  - Hydroxyzine 25 mg daily as needed has been on the medication list since 2014.
  - Triamcinolone 0.5% cream was ordered 2023-04-26.
- **Active conditions that affect treatment:**
  - Type 2 diabetes on Toujeo, glipizide-metformin, and dulaglutide. A1c was 9.21% on 2023-04-19, 10.63% in February 2023, and 10.04% in July 2022. Repeated steroid courses worsen this.
  - Obstructive sleep apnea on CPAP, which makes sedating drugs a concern.
  - Morbid obesity.
  - Generalized anxiety disorder and major depressive disorder, on paroxetine 20 mg.
  - Hypertension, on atenolol and losartan-HCTZ.
  - GERD, on pantoprazole.
  - Left breast DCIS, hepatic steatosis, bilateral carotid stenosis, and hyperlipidemia.
  - Subclinical hyperthyroidism: TSH 0.21–0.25 with normal free T4 (1.17), and TSH 0.39 in February 2023.
- **Other medications that matter:**
  - Ibuprofen 600 mg as needed. NSAIDs can trigger or worsen urticaria.
  - Aspirin 81 mg daily.
  - Atenolol, a beta-blocker, which complicates epinephrine treatment if she ever has anaphylaxis.
  - Ferrous sulfate.
  - Albuterol as needed.
- **Labs:**
  - ANA negative (2023-03-16).
  - Eosinophils 2.6%, absolute 0.22 K/µL.
  - WBC 11.44 on 2023-04-19. That draw was around her steroid courses, so I can't read it as meaningful.
  - Hemoglobin 10.65 g/dL (mild anemia).
- **Renal function:** the chart is internally inconsistent. The creatinine value reads 21.99 with no unit, while the reported eGFR is 104 and BUN is 11.4. The creatinine looks like a data or unit error. I'll treat renal function as normal for now and repeat a BMP. The antihistamine doses below assume normal renal function.
- **Weight and vitals:** no weight is on file. Vitals are sparse and some are implausible (respiratory rate 0, heart rate 99.97 recorded as one value).

## 2. Assessment of the urticaria
**Does it meet criteria for chronic urticaria?**
- The chart documents hives only from 2023-04-18 to 04-30. That is under 6 weeks of recorded care, so the 6-week mark is not yet proven from the chart.
- Today is 2023-05-21, which is day 33, or about 4.7 weeks, from the first entry.
- The phrase "chronic urticaria" appears in the 04-23 note and the pattern is recurrent and steroid-dependent. I still need to confirm onset from the history.
- If daily or near-daily wheals have lasted at least 6 weeks, this is chronic spontaneous urticaria (CSU). Until that is confirmed, I'm treating it as probable CSU.
- A steroid-dependent rebound pattern is typical of undertreated CSU. It is not evidence of a different diagnosis.

**Red flags for urticarial vasculitis.** None are documented, but the skin was only seen by video and I need to ask about each one:
- Individual wheals lasting more than 24 hours.
- Burning or pain more than itch.
- Bruising or residual purpura or pigmentation after wheals clear.
- Fever, arthralgia, abdominal pain, or other systemic symptoms.
- Angioedema, particularly without wheals.
- Dependence on steroids to clear the lesions.

**Why vasculitis seems less likely so far:** ANA is negative and eosinophils are normal. I still have no CRP or ESR, complements, or urinalysis.

**Possible triggers and aggravators:**
- NSAIDs: ibuprofen, and possibly aspirin.
- Infections.
- Autoimmune thyroid disease: she has subclinical hyperthyroidism, so I'm checking anti-TPO.
- Stress and anxiety.
- Heat, pressure, and other physical triggers.
- Dietary and environmental triggers. The earlier plan suggested checking the home for fleas or dust mites, which I consider low-yield.
- Medications: an ACE inhibitor is not a factor, since she is on losartan.
- Steroid withdrawal itself, which unmasks undertreated disease.

## 3. Treatment plan

### First-line therapy
**Prescribed: fexofenadine 180 mg by mouth once daily, scheduled (not as needed).**
- **Duration:** a 28-day trial, 28 tablets with one refill. Review at 2 to 4 weeks.
- **Rationale:**
  - Guidelines (EAACI/GA²LEN/WAO) make a second-generation H1 antihistamine first-line and recommend scheduled daily dosing.
  - Fexofenadine is the least sedating option, which matters with her OSA, anxiety/depression, and paroxetine.
  - It has no CYP interactions, so it does not interact with paroxetine (a strong CYP2D6 inhibitor) or atorvastatin.
  - It has minimal effect on the QT interval.
  - It is safe in diabetes and hypertension.
- **Prior exposure:** the earlier 7-day fexofenadine/loratadine course was too short and not clearly dosed. That was not an adequate trial, so I'm not treating this as a failed first-line therapy.

### Medication safety
- **Stop duplicate antihistamines:** don't take loratadine together with fexofenadine.
- **Hydroxyzine:**
  - I'm recommending she stop it. The reasons are additive sedation with OSA, anticholinergic effects, QT prolongation, and an interaction with paroxetine.
  - If she needs a bedtime sedating antihistamine, use hydroxyzine 10–25 mg at night only, with a caution about driving.
  - I have not discontinued the existing hydroxyzine orders in the chart.
- **Avoid NSAIDs:** stop ibuprofen 600 mg and use acetaminophen instead. Aspirin 81 mg was prescribed for vascular reasons (carotid stenosis), so I won't stop it myself. I'd ask her prescriber and watch whether hives flare after doses.
- **Steroids:**
  - Avoid further oral steroid bursts where possible.
  - Her A1c is above 9%.
  - If a rescue course is unavoidable, use the shortest course (prednisone 20–40 mg for 3–5 days), with closer glucose monitoring.
- **Absorption:** take fexofenadine with water, not fruit juice. Space it from any aluminum- or magnesium-containing antacid by 2 hours. Her pantoprazole, ferrous sulfate, and calcium carbonate do not meaningfully block it.
- **Renal and hepatic:** no dose change if renal function is normal. Fexofenadine needs 60 mg daily if CrCl is under 80 only in some labeling, so recheck the BMP and the creatinine unit problem before escalating.
- **Rescue:** if she has swelling of the lips, tongue or throat, wheeze, or breathing trouble, she should use emergency care. Atenolol may blunt the response to epinephrine, so I'd note that for the ED team.

### Dose escalation if first-line therapy is inadequate
Assess control with the Urticaria Control Test (UCT) or the 7-day urticaria activity score (UAS7) at each visit.

| Step | Timing | Regimen |
|---|---|---|
| 1 | Weeks 0–4 | Fexofenadine 180 mg once daily |
| 2 | Week 2–4 if still symptomatic | 180 mg twice daily (360 mg/day) |
| 3 | 2–4 weeks later | 180 mg three times daily (540 mg/day) |
| 4 | 2–4 weeks later | 180 mg four times daily (720 mg/day, up to 4 times the licensed dose, which the guidelines support) |

- Alternatively, switch to another second-generation agent, such as cetirizine, levocetirizine, or desloratadine, and up-dose it the same way. Check sedation, since the cetirizine group sedates more.
- If breakthrough symptoms persist, add a bedtime sedating antihistamine, bearing in mind the OSA and QT concerns.
- Consider adding a trial of H2 blocker only for GI indication, since its benefit in urticaria is weak.
- Taper antihistamines only after 3 to 6 months of complete control.

### Criteria for specialty referral and advanced therapy
- **Omalizumab 300 mg SC every 4 weeks:** if symptoms are not controlled after 2–4 weeks of up-dosed H1 antihistamine (up to 4×), or if she is still needing steroid rescue. Send baseline total IgE first (ordered).
- **Cyclosporine:** the next option if omalizumab fails, with renal and blood pressure monitoring. Her hypertension and diabetes make this less attractive.
- **Dermatology and tissue biopsy:** if any red flag for vasculitis appears (wheals lasting more than 24 hours, purpura, pain, systemic symptoms). Add C3/C4, ESR, urinalysis, and a skin biopsy.
- **Endocrinology:** for subclinical hyperthyroidism, already referred. Anti-TPO result will be shared.
- **Emergency or same-day care:** angioedema of the airway, or wheeze with hives.
- **PCP or endocrinology:** for glucose control, since steroid exposure has worsened it.

## 4. Work-up and follow-up
- **Ordered now:** CBC with differential, CRP, anti-TPO, total IgE.
- **Still to consider:** ESR, BMP (also to resolve the creatinine discrepancy), and a repeat TSH with free T4. Add C3/C4, urinalysis, and a skin biopsy only if vasculitis is suspected.
- **Not recommended:** broad allergy testing or food panels without a specific history. Physical-trigger testing only if the history suggests it.
- **Patient counseling:**
  - Keep a daily symptom diary or UAS7.
  - Use scheduled dosing, not as-needed.
  - Photograph lesions and mark any that last more than 24 hours.
  - Avoid NSAIDs.
  - Return urgently for swelling or breathing symptoms.
- **Follow-up:** visit in 2–4 weeks with labs back and a UCT/UAS7 score, then step up per the table above.

## 5. Caveats and open items
- Onset date and the exact duration of hives are unconfirmed.
- I have not examined the skin. The chart's only skin exam is by video and reads "normal-appearing".
- The earlier prednisone course dates, doses, and antihistamine doses are not in the chart.
- The creatinine value of 21.99 is almost certainly an error, so I have not used it.
- The prescription and the note are both preliminary or draft, so they need verification and signing.