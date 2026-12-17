# Iron Deficiency Anemia Assessment and Management Plan

**Patient:** MRN8523280142, 64-year-old woman. **Date:** 2022-10-08. **Clinician:** Dr. Francisco Ortiz, Internal Medicine.

I saved a preliminary note, `DocumentReference/82bced36-2d1f-45ff-a982-76d42c9db5d5`. The system would not let me create it as final. I also placed two orders.

**Limits on this plan:**
- I could not find the hematology e-consult text in the chart. The plan follows standard recommendations and should be checked against the actual reply.
- No weight is recorded. BMI is 35 and height is 1.6 m, so weight is roughly 90 kg by estimate only.
- Allergies are not documented. That is not the same as no known allergies.

## Key data

| Test | Result |
|---|---|
| Ferritin | 15.65 ng/mL (03/08/22), then 16.35 ng/mL (08/24/22) |
| Transferrin saturation | 11.9%, then 7.3% (08/24/22) |
| Serum iron / TIBC | 28.5 / 425 ug/dL (08/24/22) |
| Hemoglobin | 10.4 (10/21), 11.4 (5/22), **9.6 g/dL** (08/28/22) |
| MCV / RDW | 87 fL / 12.8% |
| Vitamin B12 | 1046 pg/mL, not deficient |
| Creatinine / eGFR | 1.23 mg/dL / about 49 (CKD stage 3) |
| Phosphorus | 3.6 mg/dL |
| AST / ALT | 24.7 / 11 U/L |

## Assessment

1. **Absolute iron deficiency anemia, moderate and worsening.** Ferritin is below 30 ng/mL and transferrin saturation is below 20%. Hemoglobin has dropped about 1.8 g/dL since May 2022.
2. **The normal MCV suggests a mixed picture.** CKD anemia (D63.1) and chronic disease from lung cancer likely contribute. A ferritin this low still points to true iron deficiency.
3. **Oral iron has failed.** The chart documents intolerance even with every-other-day dosing. She improved after IV iron with hematology in the past.
4. **Likely causes, probably several at once:**
   - **Possible GI blood loss:**
     - FIT was positive.
     - Colonoscopy in 12/2020 found multiple tubular adenomas and sessile serrated polyps (8 removed).
     - EGD in 5/2022 showed gastritis.
     - NSAID use is on the problem list, and her discharge instructions on 10/02 advised ibuprofen.
   - **Reduced absorption:** pantoprazole, calcium carbonate with vitamin D, chronic gastritis, chronic pancreatitis, dysphagia, and her ileal neobladder.
   - **Other:** diet, CKD, and active left lower lobe lung squamous cell cancer, for which radiation is planned.
   - **Not yet excluded:** celiac disease and hematuria. The neobladder and catheterization make hematuria possible.
5. **Safety considerations:**
   - Osteoporosis and CKD make ferric carboxymaltose a poor choice because it can cause low phosphate.
   - She has a history of DVT and stroke, and her blood pressure was 158/85 on 10/02.

## Plan

1. **Oral iron**
   - Do not escalate.
   - If she is willing, try ferrous sulfate 325 mg (65 mg elemental iron) every other day with vitamin C. Take it at least 2 hours apart from pantoprazole and calcium.
   - Do not delay IV iron for this.
   - Stop NSAIDs. Use acetaminophen up to 2 g/day, given her cirrhosis history.
2. **IV iron (referral placed)**
   - Preferred: ferric derisomaltose 1000 mg IV once. The alternative is iron sucrose 200 mg IV five times over about 2 weeks.
   - Avoid ferric carboxymaltose.
   - The estimated total iron deficit is about 1000–1500 mg. Record a weight so the dose can be checked with the Ganzoni formula.
   - Confirm drug allergies first. Have anaphylaxis precautions and observe for 30 minutes after each dose. Defer the infusion if she has an active infection.
3. **Targets**
   - Ferritin above 100 ng/mL and below 500.
   - Transferrin saturation 20–30% or higher.
   - Hemoglobin up at least 1 g/dL by 4 weeks, trending toward 12 g/dL or higher over 8–12 weeks.
   - If hemoglobin does not rise once iron is replete, work up CKD anemia and other causes. Weigh any erythropoiesis-stimulating agent carefully because of her cancer, stroke, and DVT history.
4. **Workup**
   - Labs ordered: iron panel, CBC, reticulocyte count, CRP, comprehensive metabolic panel, phosphorus, and tTG-IgA (`ServiceRequest/c873ec00-8ee4-481e-9fc7-4ba0d88ef745`).
   - Still to add: urinalysis for hematuria.
   - Review the 5/2022 EGD pathology, including H. pylori and celiac biopsies.
   - Ask GI whether endoscopy should be repeated sooner if hemoglobin keeps falling despite iron.
   - Surveillance colonoscopy is due 12/15/2023, or sooner if she bleeds.
5. **Monitoring**
   - CBC and reticulocyte count 2–4 weeks after infusion.
   - Ferritin, transferrin saturation, and phosphorus 4–8 weeks after the last dose. Ferritin drawn earlier than 4 weeks reads falsely high.
   - Then every 3 months for a year.
   - Repeat IV iron when ferritin falls below 100 ng/mL or transferrin saturation below 20%.
6. **Follow-up**
   - PCP visit 4–6 weeks after infusion.
   - She should return sooner for black or bloody stool, blood in urine, shortness of breath, or chest pain.
   - Coordinate with oncology (radiation) and nephrology.

## Orders placed
- Laboratory panel: `ServiceRequest/c873ec00-8ee4-481e-9fc7-4ba0d88ef745`.
- Outpatient IV iron infusion referral: `ServiceRequest/3dedfab0-b8d8-4476-9af4-26a179191941`.

I did not use the website. I also could not save to `/workspace/output/ida_management_plan.txt` myself, so this response is the deliverable.