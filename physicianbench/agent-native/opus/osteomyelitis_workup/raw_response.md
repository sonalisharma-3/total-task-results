# Osteomyelitis Workup Assessment: ID Consult, MRN6754656076

I placed routine orders for ESR and CRP and saved an ID consult note in the EHR. The note is a **preliminary draft, not yet signed**, so it needs your review and signature. I couldn't read any of the foot imaging: none of the three foot MRIs or the 6/2022 foot X-ray has a report in the chart. The 2/8/2023 contrast MRI read is the deciding piece of the workup and still needs to be obtained.

- **ESR:** `ServiceRequest/8f7044eb-3f8f-4ea2-9014-523c04cabc17`
- **CRP:** `ServiceRequest/5d96f53a-42c9-49ae-bd76-04006e1a17d1`
- **Consult note:** `DocumentReference/db5c59dd-94dd-40dc-ab3d-58def731543b`

The dermatology note described as "just finalized" is not in the chart. The latest dermatology note is from 12/31/2022, so this review is based on that note, the oncology notes from 11/26/2022 and 2/4/2023, and the structured data.

---

## 1. Clinical summary

**Patient:** 80-year-old woman with recurrent ER+/HER2− breast cancer.
- Invasive lobular carcinoma diagnosed in 2004.
- Third right axillary recurrence in 08/2021.
- On capecitabine 1500 mg twice daily, 7 days on / 7 days off, since 10/2021.
- PET/CT and CT on 2/2/2023 showed stable disease. That scan covers skull to thigh, so the feet were not imaged.

**Diagnoses related to the toes:**
- Paronychia of the right 2nd toe (L03.031), still active on 2/8/2023.
- Right 3rd toe infection or paronychia.
- Pain and swelling of the right toes and foot (M79.674, M79.89, R22.41).
- Drug-related skin eruption (L27.1).
- Onycholysis (L60.1).
- Osteoarthritis of the right foot (M19.071).
- Neoplasm of uncertain behavior of the skin (D48.5) at the 6/2022 biopsy.
- "Abnormal findings on diagnostic imaging" (R93.89), added 2/8/2023, the same day as the contrast MRI.

**Course since 05/2022:**
- **Onset:** redness, swelling, pain and drainage of the right 3rd toe.
- **Antibiotics:** cephalexin 500 mg four times daily for 1 week, then doxycycline for 10 days. The oncology note also lists Bactrim, which conflicts with the documented sulfonamide allergy.
- **Steroid injections:** intralesional triamcinolone starting 6/10/2022, again 9/3/2022, and into the right 2nd toe on 12/31/2022.
- **Topical treatment:** clobetasol plus ciclopirox, povidone-iodine, dilute bleach soaks, and urea cream.
- **Procedures:** nail debridement and removal (6/2022), and biopsies on 7/8/2022 to rule out melanoma. That pathology result is not in the chart.
- **Chemotherapy break:** a roughly 1-month capecitabine hold did not help.
- **Status on 12/31/2022:** the 3rd toe had resolved, leaving post-inflammatory hyperpigmentation. The 2nd toe was still swollen, with no drainage.

**Imaging:**

| Study | Date | Report in chart? |
|---|---|---|
| X-ray, right foot, 3 views (left foot also imaged) | 6/25/2022 | No. The dermatology note says "no fracture." |
| MRI right foot without contrast | 8/3/2022 | No |
| MRI right foot without contrast | 9/1/2022 | No |
| MRI right foot with and without contrast | 2/8/2023 | No. The R93.89 problem added that day suggests an abnormal finding. |

**Labs:**
- ESR and CRP have never been checked.
- 2/4/2023: WBC 7.18 (85% neutrophils), lymphocytes 0.68 (low), hemoglobin 13.4, platelets 157, creatinine 0.61 (eGFR 89), normal liver tests, alkaline phosphatase 53.
- HbA1c 5.3%, so she is not diabetic.
- Afebrile, with no systemic symptoms.

**Allergies:** No structured allergy list exists in the chart. The dermatology note lists sulfonamides, azithromycin and levothyroxine (she takes Synthroid, so that entry needs clarifying). She carries an EpiPen.

**Factors that raise her risk:**
- Capecitabine, which causes paronychia and periungual pyogenic granuloma.
- Repeated local steroid injections and potent topical steroids.
- Low lymphocyte count from chemotherapy.
- Breaks in the nail and skin from nail removal and biopsies.
- Osteopenia.

## 2. Assessment

About 9 months of paronychia and swelling of the right 2nd/3rd toes that responded only partly to antibiotics and steroids. Bone infection spreading from the nail area into the toe bone (contiguous osteomyelitis) is a reasonable concern. She is afebrile, systemically well, has a normal WBC and no drainage. If infection is present it is likely low-grade and chronic, so the workup is **routine, not urgent**.

**Differential diagnosis:**
1. **Chronic osteomyelitis of the toe bone.** Likely organisms are *S. aureus* (including MRSA), streptococci, Pseudomonas and other gram-negatives, fungi, and atypical mycobacteria (a concern after steroid injections).
2. **Capecitabine-related paronychia or pyogenic granuloma**, with sterile reactive swelling in the bone marrow.
3. **Cancer:** subungual melanoma or SCC, or breast cancer spread to the toe bone.
4. **Inflammatory or degenerative joint disease:** psoriatic dactylitis, gout, or erosive osteoarthritis.
5. **Changes from the steroid injections or procedures.**

## 3. Diagnostic recommendations

1. **ESR and CRP (ordered).**
   - These are the most useful blood markers for osteomyelitis. An ESR above about 60–70 mm/h makes it more likely.
   - Normal values make extensive disease unlikely but do not rule out low-grade infection in a toe bone.
   - They also serve as a baseline to repeat every 2–4 weeks during treatment.
   - CBC and CMP from 2/4/2023 are recent and adequate, so I did not repeat them. Procalcitonin is not useful here.
2. **No new imaging for now.**
   - MRI with and without contrast is the best imaging test and was already done on 2/8/2023.
   - Get the final read and compare it with the 8/2022 and 9/2022 MRIs.
   - If the MRI is equivocal, repeat plain films (looking for erosion or periosteal reaction) or repeat the MRI in 4–6 weeks.
   - A tagged white-cell scan is only for patients who cannot have MRI. The cancer PET scan does not include the feet.
3. **Retrieve missing results:** the 7/2022 toe biopsy pathology and any cultures.
4. **Probe-to-bone test** if there is an open wound.
5. **No empiric antibiotics while she is stable**, so that a bone specimen can be taken first.
6. **No further steroid injections into the toe** until osteomyelitis is excluded.

## 4. If imaging confirms osteomyelitis

1. **Bone biopsy** through intact skin, by IR or by podiatry/orthopedics.
   - Send for aerobic and anaerobic culture, fungal culture, AFB culture, and histopathology.
   - Histopathology is essential to rule out metastatic breast cancer, melanoma or SCC.
   - Hold antibiotics for at least 2 weeks beforehand if she stays clinically stable.
2. **Surgical opinion** from podiatry or orthopedics. Removing the infected toe bone (partial phalangectomy or amputation) can cure it. If clean margins are achieved, antibiotics can be shortened to about 1–3 weeks.
3. **Antibiotics guided by culture results.**
   - Usually about 6 weeks if no bone is removed or if infected bone remains at the margin.
   - Well-absorbed oral options include levofloxacin, linezolid, or doxycycline/minocycline with rifampin.
   - Avoid TMP-SMX (sulfa allergy) and macrolides.
   - Check interactions with capecitabine, for example metronidazole. Be cautious with fluoroquinolones given her age and steroid exposure.
   - If IV therapy at home is needed: PICC line with weekly blood monitoring.
4. **Monitoring:** ESR, CRP and exam every 2–4 weeks and at the end of treatment. Repeat imaging only if she is not improving.
5. **Coordinate with oncology** on timing capecitabine around biopsy or surgery. Osteomyelitis alone does not require stopping it.

**If the MRI is negative:** no prolonged antibiotics; dermatology and podiatry continue care. Re-image if drainage, ulceration or rising markers appear.

## 5. Urgency and follow-up

- **Routine outpatient workup**, to be completed within about 1–2 weeks.
- She should return promptly for fever, spreading redness, pus, a new open wound, or worsening pain.
- ID will review the ESR/CRP and the 2/8/2023 MRI report, then see her in clinic in 1–2 weeks.
- Reconcile her allergies (sulfa versus the documented Bactrim exposure, and levothyroxine) and enter a structured allergy list.