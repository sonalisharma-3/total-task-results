# Hematology Consultation: Hemolytic Anemia Evaluation

**Patient:** MRN1189536311, 50-year-old man, DOB 1973-03-31
**Date:** 2023-09-26
**Author:** Dr. Jessica Edwards, Hematology

I saved the note in the EHR as a preliminary DocumentReference, ID `d73cf3d7-064a-4443-a0f1-fecc382a522d`. The EHR rejected it as final. It is a short summary of this assessment, and I wrote it as encoded text. This response is the full note. I had no file tools, so I could not write `/workspace/output/hemolysis_evaluation_note.txt` myself.

## Summary
He probably has chronic, mild, non-immune hemolysis, mostly extravascular. Intravascular hemolysis is possible. Hemolysis is not yet confirmed because no reticulocyte count or smear is on file. The leading explanation is exercise-associated (foot-strike) hemolysis, since he is a long-distance runner. A hereditary red cell disorder, PNH, and a benign cause of low haptoglobin are still open.

## Clinical profile
- **Background:** He is a baseball coach and teacher who runs about 30 minutes five days a week, with long runs every other day. He had an 8-mile run before the 2023-09-21 visit.
- **Problem list:** Anemia (since 2011) and a transient bilirubin rise in 2011 that resolved on repeat testing. He also has hyperlipidemia, elevated lipoprotein(a), elevated blood pressure readings without a hypertension diagnosis, and a family history of ischemic heart disease. A 2022 problem-list entry records an abdominal mass. A general surgery review found no hernia.
- **Colonoscopy:** 2022 colonoscopy removed 4 polyps, 3 of them adenomatous. A repeat is due.
- **Medications:** Atorvastatin 40 mg daily and cetirizine.
- **Allergy:** Penicillin, reaction unknown.
- **Alcohol:** About 1 to 3 drinks per week. He has never smoked.
- **Exam on 2023-09-21:** No scleral icterus or pallor, no hepatosplenomegaly, no lymphadenopathy. The absence of icterus is a little surprising with a total bilirubin of 2.8. Blood pressure was 118/80, with an earlier reading of 145/67.
- **Missing history:** Family history of anemia, gallstones, splenectomy or jaundice, and any dark urine or other symptoms, are not documented. Hepatitis B/C screening was never done. I could not confirm any history of splenic or cholecystectomy surgery.

## Laboratory data
Draws on 2023-09-22 and 2023-09-23. The chart carries no reference ranges, so the interpretation below is mine.

| Test | Result | Interpretation |
|---|---|---|
| Hemoglobin | 12.75 g/dL | Mild anemia for a man |
| Hematocrit | 37.9% | Low |
| MCV | 98 fL | High-normal |
| MCH / MCHC | 33.3 pg / 33.9 g/dL | MCHC is normal, which argues against spherocytosis |
| RDW | 11.7% | Normal. This is less typical when reticulocytes are markedly raised. |
| WBC / platelets | 6.18 / 236 K/µL | Normal |
| nRBC | 0 | None |
| **Reticulocytes** | **Not done** | Key gap |
| **Haptoglobin** | **<30** | Low, consistent with hemolysis |
| LDH | 270 U/L | Borderline or mildly high |
| Total bilirubin | 2.8 mg/dL | Raised |
| Unconjugated bilirubin | 2.5 mg/dL | Raised, about 90% of the total |
| Conjugated bilirubin | 0.28 mg/dL | Normal |
| DAT (broad spectrum) and saline control | Negative | Not immune-mediated |
| AST / ALT | 48.6 / 50.0 U/L | Mildly raised. Atorvastatin or hemolysis could contribute. |
| Alkaline phosphatase | 82 U/L | Normal |
| Albumin / globulin | 5.46 / 2.59 g/dL | High-normal albumin. Mild hemoconcentration is possible. |
| Ferritin | 375 ng/mL | High |
| Serum iron / TIBC / transferrin saturation | 16.6 µg/dL / 320 µg/dL / 4.8% | Low iron and low saturation |
| Vitamin B12 | 464 pg/mL | Normal |
| Creatinine / eGFR | 1.0 mg/dL / 88 | Normal |
| HbA1c | 4.8% (4.7% in 2022) | Low-normal, which may reflect shortened red cell survival |

**Iron studies:** Low iron and saturation with a high ferritin fits inflammation or hemolysis-related iron redistribution. It could also be early iron loss from running, sweat, GI loss or hemoglobinuria. Ferritin is an acute-phase reactant, so it does not exclude iron deficiency.

## Interpretation
**Evidence for hemolysis:**
- Haptoglobin is undetectable.
- Bilirubin is raised and almost all unconjugated.
- LDH is borderline high.
- The anemia is long-standing, and the low HbA1c fits a shortened red cell lifespan.
- The anemia is normocytic to high-normal in size, and B12 is normal.

**What is not yet established:**
- The reticulocyte count is missing, so I can't confirm a marrow response. The normal RDW and absent nRBCs suggest a modest response.
- No smear has been reviewed.
- LDH is only borderline, and AST/ALT elevations are mild. Low haptoglobin can also come from other causes.

**Classification:**
- **Immune vs non-immune:** Non-immune. The DAT is negative, so warm autoimmune hemolytic anemia is unlikely. A DAT-negative autoimmune case or a cold agglutinin disease would need further testing if the workup stays unexplained.
- **Site:** Predominantly extravascular, given the indirect hyperbilirubinemia and only borderline LDH. Haptoglobin below 30 suggests some intravascular component, which fits mechanical (foot-strike) or PNH-type hemolysis. Plasma free hemoglobin and urine hemosiderin will help.

## Differential diagnosis
1. **Exercise-associated (foot-strike) hemolysis.** This is the most likely, given his long-distance running.
2. **Hereditary spherocytosis, mild.** Less likely, since MCHC and RDW are normal, but it is not excluded.
3. **G6PD deficiency** (episodic) **or another red cell enzyme defect** such as pyruvate kinase deficiency.
4. **Unstable or other hemoglobin variant**, or thalassemia trait.
5. **PNH.** Low haptoglobin plus a high LDH suggests it, so flow cytometry is needed.
6. **Gilbert syndrome.** It explains the indirect bilirubin, but not the low haptoglobin.
7. **Other causes of low haptoglobin:** hepatic disease, or congenital low haptoglobin.
8. **Causes of anemia other than hemolysis:** GI blood loss, iron redistribution from inflammation, and marrow disease.

## Orders placed (all active on this branch)
- **Reticulocyte count** (LOINC 4679-7), urgent: `ServiceRequest/341d3b0b-d073-4b96-8133-8d95e20085e2`
- **Peripheral smear review by hematologist**, urgent: `ServiceRequest/ff9de337-c5aa-4309-8df8-3b134c1f5e42`
- **Second-tier hemolysis panel**, routine: `ServiceRequest/db89c4f9-8d96-44f5-a40d-e12e606b58fd`. This is a single order that bundles several tests:
  - quantitative G6PD
  - PNH flow cytometry (FLAER)
  - hemoglobin electrophoresis/HPLC
  - urinalysis with urine hemosiderin
  - plasma free hemoglobin
  - folate
  - hepatitis B/C serology
  - repeat LDH, haptoglobin and CBC after 5 days of rest from running
- **Abdominal ultrasound** (liver, gallbladder, spleen), routine: `ServiceRequest/406eb25d-916d-4d4d-b63b-ce492b1f9a2b`. I ordered it to look for splenomegaly, pigment gallstones and hepatic morphology, and to clarify the 2022 abdominal mass entry.

The bundled panel is a custom free-text order, so the lab may need to split it into individual tests. None of the orders are linked to an encounter, because none was open.

## Recommendations not yet ordered
These are plan items. I did not enter them as orders.
- **Folic acid** 1 mg daily while hemolysis is active. It is a plan item, not an active order.
- **Iron:** No iron supplement for now. Reassess after the smear, reticulocyte count and repeat ferritin.
- **Further tests, if the first tier is unrevealing:**
  - EMA binding or osmotic fragility test
  - red cell enzyme panel (PK)
  - direct Coombs retest with monospecific antiglobulin or cold agglutinin titer
  - UGT1A1 genotyping for Gilbert syndrome
  - SPEP
  - CRP/ESR
  - ferritin and iron studies repeated at rest
- **GI evaluation:** Do the surveillance colonoscopy that is due (3 adenomatous polyps in 2022).
- **Atorvastatin:** Continue. Recheck AST/ALT with the repeat labs.
- **Allergy:** Document the penicillin allergy reaction.
- **Counseling:** Report dark urine, jaundice, new fatigue or abdominal pain. Reduce high-impact running and use cushioned footwear while the evaluation continues. Keep hydrated. Avoid oxidant drugs until G6PD is back.
- **Follow-up:** Clinic visit in 2 to 3 weeks with results. Earlier if hemoglobin falls, he becomes symptomatic, or hemoglobinuria appears.

## Result-dependent next steps
- **Reticulocytes raised, spherocytes on smear:** Work up hereditary spherocytosis (EMA binding) and consider splenic imaging follow-up.
- **Schistocytes or fragments:** Consider mechanical or microangiopathic causes.
- **PNH clone present:** Quantify the clone and manage accordingly.
- **Normal retic count and no hemolysis once running pauses:** Treat as exercise-related, and search for GI loss as the cause of the anemia.