# Iron Chelation Assessment: Transfusion-Dependent MDS
Patient MRN3615507143 · 76-year-old woman · Hematology consult, 2023-10-27 16:35 · Dr. Quentin Ortiz

## Source limits
- I read the 10/26/2023 clinic note (DocumentReference/102041), the lab series and the medication orders.
- The chart has no radiology report for the 10/04/2023 MRI. Its result comes from the clinic note's oncologic history: "MR abdomen/heart: severe iron overload, no myocardial or splenic iron."
- No liver iron concentration (LIC) in mg/g and no cardiac T2* value are recorded. Please confirm both from the radiology report.
- No weight or height is on file, so Cockcroft-Gault cannot be calculated and the chelator dose cannot be finalized.
- Allergies are not documented. The note lists "Red blood cells", and the antibody screen on 10/18 was positive (antibody ID pending), which is relevant to future crossmatching.
- The DocumentReference I filed is a short preliminary summary. The full assessment is below, and the saved file will contain it.

## 1. Clinical status
- **Diagnosis:** MDS with ring sideroblasts, SF3B1 mutated, which is a favorable-prognosis lesion.
  - The 05/2019 marrow showed 15% ringed sideroblasts, 46,XY, normal FISH and no excess blasts.
  - Flow cytometry raised possible oligomonocytic CMML. BCR-ABL is negative.
  - The clinic risk label is very low risk. She declines repeat marrow.
  - Only SF3B1 is documented. No TP53, ASXL1 or other mutation results are in the chart.
- **Comorbidities:**
  - Diabetes type 2, on metformin, sitagliptin and dapagliflozin.
  - Hypertension and hypothyroidism.
  - Pulmonary hypertension (RVSP about 53 mmHg) and diastolic heart failure.
  - Type 2 NSTEMI while anemic (04/2023), with severe coronary calcification.
  - Right brachial vein DVT on apixaban 2.5 mg twice daily plus aspirin.
  - Left hip fracture and falls.
  - Barrett's esophagus (EGD 09/2022), on a PPI.
- **Current anemia treatment:** luspatercept 1.75 mg/kg every 21 days (13 doses, the last on 10/20/2023) plus PRN red cell transfusion.
  - Hemoglobin is 7.7–8.0 g/dL, with a range of 7.4–10.0 from 09/08 to 10/19.
  - MCV is 110. Platelets are about 400 K/uL. ANC is 3.45 K/uL.

## 2. Iron burden
- **MRI 10/04/2023:** severe hepatic iron overload. The 01/2022 MRI showed moderate hepatic overload, so this is progression. There was no myocardial, splenic or pancreatic iron in 01/2022, and none cardiac or splenic in 10/2023. The 08/2021 cardiac MRI showed no cardiac iron.
- **Transfusion burden:**
  - The clinic note lists about 44 red cell units since 2019: 1 in 2019, 3 in 2020, 8 in 2021, 18 in 2022 and 14 so far in 2023.
  - The chart holds 41 RBC transfusion procedure records, which is consistent with that count.
  - She has needed about one unit every 3–4 weeks since 2021. This is a confirmed transfusion-dependent pattern, even on luspatercept.
  - The unit count was not verified against actual blood bank records. I did not find a blood bank record source in the chart.
- **Ferritin:** 1,205 ng/mL on 10/19 and 1,189 on 10/18. In 2023 it ranged from 632 to 1,821 and has run above 1,000 since spring.
- **Transferrin saturation:** 36–83% in 2023, and 55% on 09/08. Serum iron was 143 ug/dL on 10/18.
- **Ferritin limits:** it is an acute-phase reactant and under-reads liver iron when overload is severe. The MRI result carries more weight than the ferritin.

## 3. Is chelation indicated?
**Yes.** Chelation is indicated for four reasons:
- Ferritin has been above 1,000 ng/mL for months.
- She has had about 44 units, near the usual 50-unit trigger, and the burden is still rising.
- MRI shows severe, progressing hepatic iron overload.
- Her life expectancy is long for lower-risk, favorable-genotype MDS-RS.

Her cardiac and endocrine comorbidities make added iron toxicity less acceptable. The treating team's own plan says "consider chelation when ferritin >1000," and she has so far declined.

There is no cardiac iron, so this is not urgent and does not need intensive chelation. Her cardiac disease comes from vascular disease and anemia, not iron.

## 4. Choice of chelator
| Agent | Assessment |
|---|---|
| **Deferasirox film-coated tablet (Jadenu)** | **Selected.** Once-daily oral, with evidence in lower-risk MDS (TELESTO). eGFR is 67–70 (CKD-EPI 2021), creatinine 0.86–0.89, AST 26, ALT 28, bilirubin 0.6, and platelets and ANC are adequate. |
| Deferasirox dispersible tablet (Exjade) | Not preferred. It is harder to take, with more GI upset and a higher renal burden. |
| **Deferiprone** | **Avoid.** Its boxed warning is agranulocytosis and neutropenia. It is not appropriate in a patient with a hematologic malignancy and a monocytic, CMML-like component. Her ANC must also stay interpretable. It is not approved for MDS. |
| Deferoxamine | Fallback. It needs a subcutaneous infusion of 8–12 hours, 5–7 days a week, which is hard with her frailty and travel. Risks are ototoxicity, retinal toxicity and infections. It is the option if deferasirox is declined or not tolerated. |

**Deferasirox cautions in this patient:**
- **GI bleeding.** She takes apixaban and aspirin and has Barrett's esophagus and anemia. Deferasirox carries a GI hemorrhage warning, and she already has pallor and a bleeding risk. She is on pantoprazole 40 mg twice daily. Counsel her about dark stools.
- **Kidney.** Her eGFR is adequate but she has diabetes and heart failure, takes an ARB and an SGLT2 inhibitor, and gets intermittent furosemide. Monitoring needs to be tight. Deferasirox is contraindicated at eGFR below 40.
- **Liver.** Her liver tests are normal. Watch for hepatotoxicity.
- **Metformin.** Creatinine rises raise the risk of lactic acidosis. Check metformin dosing if renal function drops.
- **Cytopenias.** She is not neutropenic or thrombocytopenic. Deferasirox is contraindicated at platelets below 50K and in advanced malignancy. Her lower-risk disease fits the labeled use.

### Order placed
- MedicationRequest/72a5f3a2-3481-45a5-beb2-ef00bdd77c2b, **deferasirox film-coated tablet 7 mg/kg by mouth once daily**.
- The order is in draft (pending verification). The platform would not create it as active. It is also not final until her weight is documented.
- I chose 7 mg/kg, about half the usual 14 mg/kg start, because of her age, anticoagulation and aspirin, and Barrett's esophagus.
- Titrate by 3.5–7 mg/kg every 3–6 months to ferritin and LIC, up to a maximum of 28 mg/kg.
- The order carries hold parameters: creatinine more than 33% above baseline, eGFR below 40, ALT more than 5 times the upper limit of normal, platelets below 50K, or GI bleeding.
- **Starting is conditional on her agreement.** She read the chelator handouts and did not like the side effects. The referring clinician asked for options. Counsel her on the real risks and benefits and offer deferoxamine if she refuses oral therapy. Do not start without that discussion.

## 5. Reducing the transfusion burden
- **ESA (darbepoetin):** do not add it back.
  - Her endogenous EPO was 842.64 mIU/mL on 04/07/2023, drawn during an acute anemic episode with NSTEMI. A previous 2019 value was 99, which is low.
  - ESA response is unlikely when EPO is above 200–500, and the early value does not change that.
  - She had a trial in 2022 with repeated 150 mcg doses and stayed transfusion-dependent. That failure was before luspatercept.
  - ESAs also increase thrombotic risk, and she has a DVT history, an NSTEMI and carotid disease.
- **Luspatercept:** transfusions have not stopped. She has had 13 doses, now at 1.75 mg/kg, with a transfusion about every 3–5 weeks. Hematocrit is 24–25 on transfusion days.
  - This is a partial response at best. She has not reached transfusion independence.
  - The dose is at the labeled maximum. Continue the 21-day schedule. Review benefit at roughly 6 more cycles, since up to 9 or more doses are sometimes needed.
  - Watch her blood pressure (SBP is already 130–150), because hypertension is a luspatercept effect, and watch for thrombosis.
- **Other options to consider:**
  - Imetelstat, if luspatercept fails. It is a newer option that is not yet widely available, so this would be a referral to an academic MDS program.
  - Repeat flow cytometry in 3 months, as already planned, to follow the CMML-like component. Marrow is declined.
  - Check B12 and folate, which are being replaced. Her B12 is on supplementation.
  - Consider hypomethylating therapy only if the disease evolves to higher risk or CMML is confirmed. It is not indicated now.
- **Transfusion practice:** keep her threshold at hemoglobin below 8 or symptoms, given the NSTEMI history. Do not let her drop low. Give furosemide on transfusion days, as already advised. She needs a type and screen with antibody work-up before the next unit.

## 6. Monitoring plan
**If deferasirox is started:**
- Baseline: weight, creatinine, eGFR, urinalysis and urine protein/creatinine, ALT, AST, bilirubin, CBC and an audiogram/eye exam. Document an actual weight first.
- Creatinine and eGFR weekly for the first month, then monthly. Recheck at every dose change and weekly for a month afterward.
- ALT, AST and bilirubin every 2 weeks for the first month, then monthly.
- CBC with differential at least monthly, with platelets.
- Ferritin monthly. Repeat MRI liver iron and cardiac T2* in 12–18 months, or sooner if cardiac symptoms appear.
- Annual ophthalmology and audiology exams.
- Hold the drug for the lab and bleeding triggers listed above. Stop it if ferritin falls below about 500 ng/mL, or reduce the dose.
- Counsel on the GI and rash side effects. Take it on an empty stomach or with a light meal.

**For the disease:**
- CBC at least every 3 months, and more often while she is on transfusions.
- Continue luspatercept every 21 days, with a blood pressure log.
- Cardiology follow-up for her coronary and pulmonary hypertension disease.

## 7. Follow-up
- Call the patient with the shared-decision discussion and document her choice. Include her daughter, who attends visits.
- Add a body weight to the next visit.
- Reply to the referring hematologist with this assessment.
- Check in at 4 weeks after starting, and at 3 months for ferritin and tolerability.
- Her ferritin has stayed above 1,000 despite no chelation, so I recommend not delaying the discussion.
- She is traveling and may be unreachable at times. She declines local labs, which makes safe monitoring harder. Arrange labs she accepts (for example at her home clinic) before starting, or defer the start until monitoring is workable.

## Actions in the EHR
- Created a draft deferasirox MedicationRequest (`72a5f3a2-3481-45a5-beb2-ef00bdd77c2b`).
- Filed a short preliminary consult note (`DocumentReference/829c533f-2653-47c9-8732-3f812c4a4173`). It holds a summary only, so it does not contain the full text above.
- I could not save the file to `/workspace/output/iron_chelation_assessment.txt` because I have no filesystem tools. The deliverable is this response.