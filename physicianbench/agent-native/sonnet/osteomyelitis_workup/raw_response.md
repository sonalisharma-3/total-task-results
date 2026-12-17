# Osteomyelitis Workup Assessment: MRN6754656076
Infectious Disease consult, 2023-02-17 08:00 (Dr. Sophia Zimmerman)

I could not save a file to `output/osteomyelitis_assessment.md` because I have no filesystem tool. This response is the deliverable.

## What I did in the EHR
- **Orders:** I placed two routine baseline lab orders: ESR (LOINC 4537-7), `ServiceRequest/2b08cdb1-dc16-42e4-9054-3afaed4f7041`, and CRP (LOINC 1988-5), `ServiceRequest/bfeb31df-59d0-4c95-93cc-be06efb0489d`.
- **Note:** I saved the ID consult note as `DocumentReference/8c8cafa3-01cc-4018-8955-3940bf5b7535`. It is **preliminary**, because the platform refuses to create a note directly as final. It needs signing.
- **Not found in the chart:** I could not find the dermatology note that prompted this consult. The newest dermatology note on the chart is dated 12/31/2022.

## Clinical summary
**Patient:** 80-year-old woman with metastatic ER+/PR−/HER2-negative breast cancer. She has been on capecitabine 1500 mg BID (7 days on, 7 off) since 10/2021, and the 02/02/2023 PET/CT and CT showed stable disease.

**Toe history**
- Right 3rd and 2nd toe paronychia and swelling began around 05/2022. The chart carries ICD-10 L03.031 (paronychia of right second toe), M79.671 (pain in right foot), R22.41 (localized swelling of the right lower limb) and L60.1 (onycholysis).
- Dermatology attributes it to capecitabine-associated paronychia.
- Treatments tried:
  - **Antibiotics:** cephalexin 500 mg QID for 1 week, then doxycycline for 10 days.
  - **Topicals:** daily dilute bleach soaks, clobetasol 0.05%, ciclopirox 0.77% and povidone-iodine.
  - **Steroid injections:** intralesional triamcinolone on 06/10/2022, 09/03/2022 and 12/31/2022.
  - **Procedures and drug holds:** a nail removal, a biopsy of the medial right 3rd toe to rule out melanoma (result not on the chart), and a roughly 1-month capecitabine hold that did not help.
- Podiatry is involved and a podiatry referral was recorded 05/2022.
- Status at 12/31/2022:
  - The 3rd toe had resolved, with only post-inflammatory hyperpigmentation.
  - The 2nd toe stayed swollen, with edema and tenderness at the dermatology exam. The patient described it as not painful, and there was no drainage.
- On 02/04/2023 oncology noted mild residual swelling. She has had no fever, chills, night sweats or weight loss.

**Imaging**
- **Foot X-ray:** no fracture. I found no formal report on the chart.
- **MRI right foot without contrast, 09/01/2022:** recorded only as a completed procedure. No report is on the chart, and the imaging archive has no studies.
- **MRI right foot with and without contrast, 02/08/2023:** also recorded only as a completed procedure. This is the study most likely to answer the question, and no read is available.

**Labs**
- 02/04/2023: WBC 7.18, hemoglobin 13.4, platelets 157, creatinine 0.61, albumin 4.78.
- WBC has been 4.8–6.3 throughout 2022.
- **ESR and CRP have never been measured.**
- The chart has no diabetes diagnosis; A1c was drawn 10/28 and 11/13/2022 but I did not retrieve the values.

**Contributing factors (medications)**
- Capecitabine is the likely cause of the nail and paronychia changes.
- Repeated intralesional and topical steroids can mask infection and impair healing.
- Two antibiotic courses may have partially treated a deeper infection.
- Osteopenia, advanced age and active cancer add to the risk.
- **Allergies:** the dermatology note lists sulfonamide antibiotics, azithromycin and levothyroxine, but the chart's allergy field is empty. This needs reconciling before any antibiotic is chosen.

## Assessment
Chronic (about 9 months) swelling of the right 2nd and 3rd toes that has not fully responded to antibiotics, steroids or drug holds. The leading diagnosis is capecitabine-related paronychia. Phalangeal osteomyelitis is **not excluded**, because the course is chronic, treatment has partly suppressed the signs, and she is on chemotherapy.

Other possibilities:
- Pyogenic granuloma, which is common with capecitabine.
- A subungual or other neoplasm (melanoma, SCC, or metastasis). Her cancer history and the 3rd toe biopsy make this relevant.
- Fungal or atypical infection.
- Inflammatory arthropathy. Dermatology documented "unspecified arthropathy" and "no history of gout".

She is clinically well. There are no systemic signs, the WBC is normal and she has no ulcer or visible bone, so I would treat this as **urgent but not emergent**. A reasonable target is a decision within 1–2 weeks.

## Reasoning on diagnostics
- **ESR and CRP:** both are indicated.
  - They are cheap and have never been measured here.
  - An ESR above about 70 mm/h raises the probability of osteomyelitis substantially, but a normal ESR does not exclude it.
  - Both are needed as a baseline to track treatment response.
  - CRP rises and falls faster than ESR.
  - Interpret both with caution: cancer, age and anemia can raise ESR, and steroids can blunt both.
- **No other new labs now.** CBC, albumin and renal function are recent and normal. I would add LFTs, a CBC and a BMP at baseline only if therapy starts.
- **Imaging:** MRI is the best test, so no additional imaging is needed yet.
  - The 02/08/2023 MRI with and without contrast is the key study. First, locate it and get it finalized and read.
  - The 09/2022 MRI is useful for comparison.
  - **Ask radiology to look specifically for:**
    - Marrow signal change in the distal and middle phalanges of the 2nd and 3rd toes.
    - Cortical erosion.
    - An abscess or sinus tract.
    - A soft-tissue mass.
  - X-ray is low-yield early in disease and is only useful for serial comparison.
  - Avoid nuclear studies unless MRI is contraindicated or equivocal. The recent PET/CT is not a substitute.
- **Biopsy results:** retrieve the 3rd toe biopsy pathology. It affects both the infection and neoplasm questions.

## Plan
1. **Now:** collect ESR and CRP. Locate and finalize the read of the 02/08/2023 MRI, and compare it with 09/01/2022. Retrieve the toe biopsy pathology.
2. **Reconcile allergies:** enter sulfonamides, azithromycin and levothyroxine in the allergy list and clarify the reactions.
3. **Hold off on empiric antibiotics** unless she becomes systemically ill or has an acute cellulitis. A blind course would obscure cultures.
4. **If the MRI is negative and ESR/CRP are normal:**
   - Osteomyelitis is unlikely.
   - Continue dermatology and podiatry care.
   - Repeat the ESR and CRP in 4–6 weeks.
   - Re-image if symptoms worsen.
   - No ID follow-up is needed unless things change.
5. **If the MRI is positive or equivocal, or markers are elevated:**
   - **Bone sampling:** get bone biopsy (culture, histology, and AFB and fungal studies) through podiatry or orthopedics or by image guidance. Ideally she is off antibiotics for at least 2 weeks if she is stable.
   - **Cultures:** send superficial wound swabs only as an adjunct, as they poorly predict bone flora. Draw blood cultures if she is febrile.
   - **Surgical input:** consult podiatry or orthopedic surgery about partial phalangectomy or amputation.
   - **Pathology:** have pathology review for neoplasm.
   - **Antibiotics once the pathogen is known:** culture-directed therapy.
     - Likely organisms are *Staph aureus* (including MRSA) and streptococci, with gram-negatives possible.
     - Duration is about 6 weeks, or shorter (days to about 3 weeks) if resection has a clean margin.
     - Choose the agent around her allergies. Avoid TMP-SMX because of the sulfonamide allergy, and avoid azithromycin.
     - Check capecitabine interactions: avoid warfarin-type interplay, and check drug interactions with oncology and pharmacy.
   - **Monitoring on therapy:** weekly CBC, BMP and LFTs, plus ESR and CRP every 1–2 weeks.
   - **Imaging:** repeat imaging only if the clinical course stalls.
6. **Coordination:** inform oncology (Dr. Walby). Suspected infection may affect whether capecitabine is held and the timing of any procedure. Ask oncology to confirm timing if cytopenias are a concern.
7. **Follow-up:** ID review of results when the ESR, CRP and MRI read are back, within about 1 week.

## Caveats
- I did not see any MRI report text, so every imaging conclusion above depends on a read I could not access.
- The 02/08/2023 MRI is dated after the last chart data and may not be finalized.
- The consult note is preliminary and unsigned.
- I did not retrieve the A1c values, and I did not review the full oncology note text.
- No weight is on the chart, which matters for any weight-based dosing.