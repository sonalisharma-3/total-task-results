# Hematology Assessment: Anemia in Pregnancy with Beta Thalassemia Trait

**Patient:** MRN5873617945, 33-year-old woman. **Date:** 2023-07-23. **Author:** Dr. Gabriel Baker, Hematology.

**Charting caveat.** The EHR note is a brief preliminary DocumentReference, `DocumentReference/9fe009f8-f5ef-4e93-9e20-4cc39f63b642`. It holds a summary in its description field, and its attachment body is only a one-line placeholder. This response is the full note. The system rejected a "final" status on create. The chart notes tool also errored, so I could not read the existing notes.

## Data reviewed

**Pregnancy and diagnoses**
- Pregnancy is about 13 weeks (Z3A.13, Z34.01), so first trimester moving into second.
- Problem list: D56.1 beta thalassemia, D64.9 anemia.
- The chart shows no prior hemoglobin electrophoresis, no HbA2 or HbF, and no prior iron supplementation.
- Medication orders are three old, unrelated anti-infectives. No allergies are documented, which is not the same as NKDA.
- A Panorama prenatal panel was sent on 07/12. Its result is a scanned document, not discrete data.

**CBC**

| Test | 07/01 | 07/17 |
|---|---|---|
| Hemoglobin (g/dL) | 10.62 | 9.99 |
| MCV (fL) | 67.3 | 63.8 |
| MCH (pg) | 20.1 | 21.2 |
| RDW (%) | 16.2 | 17.3 |
| Hematocrit (%) | 32.6 | 31.8 |
| RBC (x10E6/uL) | 4.89 | 4.97 |
| MCHC (g/dL) | n/a | 31.5 |
| WBC (x10E3/uL) | n/a | 7.78 |
| Platelets (x10E3/uL) | n/a | 318 |

**Iron studies (07/17)**
- Ferritin 331.5 ng/mL, which is high.
- Serum iron 136 ug/dL.
- TIBC 293 ug/dL.
- UIBC 143 ug/dL.
- Transferrin saturation 48.6%.

**Other labs.** Antibody screen is negative, blood type is B positive, and HbA1c is 5.7%. The 1-hour glucose challenge on 07/23 was 131 mg/dL.

## Assessment

**1. Mild microcytic anemia, most consistent with beta thalassemia trait. It is not iron deficiency.**
- Hemoglobin is 10.0 g/dL. The first-trimester anemia cutoff is below 11.
- The anemia is microcytic, with a high RBC count of 4.97 and MCV 64.
- The Mentzer index (MCV/RBC) is about 12.8. A value below 13 favors thalassemia over iron deficiency. Iron deficiency usually gives a low RBC count.
- Iron deficiency is effectively excluded:
  - Ferritin is 331 (deficiency is under 30), and TSAT is 48.6% (deficiency is under 16–20%).
  - Serum iron is high-normal, and TIBC is normal to low.
- Ferritin is an acute-phase reactant and can be inflated by inflammation. TSAT, serum iron and TIBC are not inflated that way, and they also show iron sufficiency.
- The drop from 10.6 to 10.0 over 16 days is probably hemodilution from plasma volume expansion on top of the baseline thalassemia. Hemolysis, a folate deficit, or occult iron loading cannot be ruled out yet.
- The RDW is raised at 17.3. That is a little more than expected for pure trait, so the smear, electrophoresis and nutritional labs matter.
- Beta thalassemia trait is clinical and indexed-based here. It has not been confirmed with HbA2.
- A concurrent alpha-thalassemia trait or a delta-beta variant could mask the HbA2 rise. Interpret HbA2 together with iron status.

**2. Iron supplementation: not indicated.**
- With ferritin 331 and TSAT 48.6%, iron would not help the anemia. It risks iron accumulation, because thalassemia increases gut iron absorption.
- Stop any empiric iron the patient may be taking, including iron in prenatal vitamins beyond the standard dose. Confirm with the patient what they are taking.
- Continue **folic acid** 1 mg daily. Thalassemia raises folate demand through ineffective erythropoiesis. The standard 0.4 mg prenatal dose is a reasonable floor. I prefer the 1 mg dose here.

**3. Hemolytic component.** None has been shown, but it has not been tested for. The hemolysis workup is below.

**4. Prenatal genetic implications.** A beta-thalassemia carrier's partner should have hemoglobin electrophoresis and CBC, which is time-sensitive in pregnancy. If the partner is a carrier of beta-thalassemia or a hemoglobin variant (such as HbS, HbC or HbE), the fetus is at 25% risk of a major hemoglobinopathy. The patient should be offered genetic counseling and prenatal diagnosis.

## Orders placed

All orders are routine, written as ServiceRequests on this branch.

*Hemolysis workup*
- Reticulocyte count (`ServiceRequest/521743f6-638a-4667-9998-13fbac60822d`)
- LDH (`ServiceRequest/0841380b-9e60-43d6-b446-a8794a47be6f`)
- Haptoglobin (`ServiceRequest/d7ce00a8-3c7c-40f5-85f7-ed758dd9e451`)
- Total and direct bilirubin (`ServiceRequest/cae95f6b-bbf8-41e8-94f5-dad27f43866e`)
- Peripheral blood smear review (`ServiceRequest/f4b38fd4-5d58-40f3-9188-680254f06a35`)

*Nutritional and diagnostic*
- Vitamin B12 (`ServiceRequest/a5c7a68f-1d76-435b-9b76-c3fdb92d2ca5`)
- Folate (`ServiceRequest/6641b555-acaf-4391-9773-3e019e2560ac`)
- Hemoglobin electrophoresis (HPLC) with HbA2 and HbF (`ServiceRequest/52e70898-d893-4b30-8119-15430d80fba1`)

I did not order a DAT. Add it if reticulocytes are raised with low haptoglobin or high LDH. I also did not order a separate CBC, since the 07/17 one is current, but the next one is due as scheduled below.

## Monitoring recommendations

**CBC**
- Check every 4 weeks through the second trimester.
- Check every 2 weeks from about 28 weeks, and weekly after 36 weeks, or sooner if Hb is falling.
- Obtain a CBC at delivery and again postpartum.
- Increase to every 2 weeks at any time if Hb is below 10 and falling, or if the patient has symptoms.
- Dating is approximate, so the exact timing should follow the gestational age at each visit.

**Thresholds for escalation (to the hematology or maternal-fetal medicine team, with a repeat review within a week)**
- Hb below 9 g/dL at any point, or below 10 g/dL and falling on two consecutive checks.
- Hb under 10.5 g/dL in the second trimester, where the usual cutoff is 10.5.
- Evidence of hemolysis: reticulocytes raised, LDH high, haptoglobin low, or bilirubin raised (indirect).
- Symptoms such as dyspnea, palpitations, chest pain, syncope, or jaundice.
- HbA2 or HbF patterns that point to something other than simple trait, such as a variant, HbH disease or alpha-thalassemia.
- Ferritin over 500 to 1000 ng/mL, or TSAT over 60%.
- B12 or folate deficiency not corrected with replacement.
- Platelet or white count changes, or signs of fetal growth restriction.
- Any need for transfusion, including Hb under 7, which would also need an antibody review (the screen is currently negative).

**Ferritin**
- The current 331 ng/mL is not reassuring in itself, and not a reason to treat. In pregnancy it is likely inflated by inflammation and is not a clean marker. TSAT of 48.6% is borderline high and suggests real iron sufficiency, possibly with some early loading.
- Repeat ferritin with a full iron panel (iron, TIBC, TSAT) in about 3 months, or sooner if Hb falls.
- Repeat together with CRP so the ferritin can be interpreted.
- If ferritin and TSAT stay high, consider whether this is more than trait (for example co-inherited hereditary hemochromatosis or alpha-thalassemia). Evaluate with hemochromatosis genetics and liver tests after delivery.
- Do not give iron unless ferritin falls under 30 and TSAT under 20% on a future check. Treat any later deficiency with oral iron every other day.

## Responses to the referring PCP
1. This is thalassemia trait and not iron deficiency. Please do not start iron.
2. Continue prenatal vitamins and folic acid 1 mg daily.
3. We have ordered the hemolysis and nutritional workup and the electrophoresis. We will review results and send them.
4. Please arrange partner testing and offer genetic counseling now.
5. Please ensure the 07/12 Panorama result is entered as discrete data. It is currently a scanned image.
6. CBC every 4 weeks, with the escalation thresholds above. Send the patient back to us sooner if she develops symptoms.
7. Delivery planning needs no special measures for trait alone. Mode of delivery should be obstetric. Check the antibody screen at the usual intervals.

## Limitations
- No electrophoresis, HbA2, reticulocyte, B12, folate, LDH, haptoglobin or smear results were on file. The diagnosis of trait is presumptive until the electrophoresis returns.
- The abnormal flags for the labs are not populated in the system. I interpreted values against standard ranges.
- No weight is recorded, and encounter records are absent.
- The hematologist role is not recognized by the platform, so writes were made under the physician role.