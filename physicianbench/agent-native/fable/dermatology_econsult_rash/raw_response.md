The consult is documented and the orders are in: the signed note, the triamcinolone prescription and a 4-week dermatology follow-up referral are all on the chart. The prescription's stored status reads "draft" with lifecycle "ordered", which is how the system files new prescriptions before pharmacy verification.

Three things to know before relying on it:
- **Chart review only.** There were no photographs; the morphology is the primary care physician's description from the 2023-04-08 visit.
- **Earlier notes not read.** I read the 2023-04-08 visit note in full, but the seven earlier telephone encounter notes (Jan–Mar 2023) could not be opened by the note reader. A chart text search for rash and allergy terms returned nothing.
- **Allergies are not documented.** The chart has no allergy record and no "no known allergies" entry, so this needs confirming with the patient before first application.

Records written:
- Note: `DocumentReference/e2e924ce-7cec-4098-a0bb-892481b3daab` (final, signed)
- Prescription: `MedicationRequest/8a003e2f-5572-46a5-9847-b76a562bc967`
- Follow-up referral: `ServiceRequest/fdcc9350-8b8b-45c9-8d38-84f9dd874ab2` (active, target 2023-05-06)

---

# DERMATOLOGY E-CONSULT: ASSESSMENT AND TREATMENT PLAN

**Date:** 2023-04-08 | **Consultant:** Dr. Jessica Stewart, Dermatology | **Patient:** MRN8166025032, 65-year-old woman

## Reason for consult
Persistent itchy, intermittently painful skin lesion of the upper right back, unresponsive to topical ketoconazole and over-the-counter hydrocortisone.

## Subjective
- **History:** About 1 year of symptoms at the upper right back. It began as a pinching/biting sensation; a visible spot appeared 6–9 months later. It is currently itchy with intermittent pain.
- **Extent:** Solitary lesion, none elsewhere. No infectious symptoms and no affected close contacts.
- **Prior treatment:**
  - Topical ketoconazole for presumed tinea, several weeks: no improvement.
  - Over-the-counter hydrocortisone (low potency): minimal relief.
- **Medical history:** Type 2 diabetes with retinopathy and macular edema (HbA1c 7.2% on 2023-03-26), hypertension, postprocedural hypothyroidism (TSH 2.16), mixed hyperlipidemia, hand eczema, allergic rhinitis, cervical radiculitis, lumbar spinal stenosis, positive PPD, osteopenia, glaucoma.
- **Medications:** empagliflozin-metformin XR, sitagliptin, glimepiride, atorvastatin 40 mg, valsartan. I found no new drug in the chart that lines up with onset about a year ago.
- **Allergies:** none documented (not recorded as NKDA).
- **Social:** never smoker, no alcohol or drugs.

## Objective (primary care exam, 2023-04-08)
- **Vitals:** BP 121/52, HR 78, T 36.6 °C, SpO2 98%, weight 65.5 kg.
- **Skin:** Single round erythematous patch on the upper right back, about 3–4 cm, with peripheral scale that appears to face inward (trailing-type scale). Central erythema without central clearing. No satellite lesions, vesicles or purulence. No other lesions.
- **Labs:** creatinine 0.66, eGFR 97, AST/ALT normal (2022-10-26). No KOH, culture or biopsy on record.

## Assessment
A solitary, chronic, round, scaly, itchy erythematous patch on the upper back that failed a topical antifungal course and was barely helped by a low-potency steroid.

**Most likely diagnosis: nummular (discoid) eczema**, a steroid-responsive inflammatory dermatosis that has been undertreated. Supporting features:
- Coin-shaped itchy plaque with uniform erythema and no central clearing.
- Atopic background (hand eczema, allergic rhinitis).
- Antifungal failure.
- Only partial response to hydrocortisone 1%, which is too weak for a plaque on thick truncal skin and does not count as a true steroid failure.

**What the treatment failures tell us:**
- **Ketoconazole failure:** Together with no central clearing, a single non-expanding lesion over a year and no affected contacts, this makes tinea corporis unlikely.
- **Hydrocortisone failure:** This reflects inadequate potency, not absence of an eczematous process. The right next step is a time-limited mid-potency steroid trial.
- **Persistence for a year:** In a 65-year-old with a solitary scaly patch, failure of an adequate steroid trial would mandate biopsy to exclude neoplasia.

**Differential diagnosis:**
1. **Nummular eczema:** most likely, as above.
2. **Erythema annulare centrifugum (superficial):** inward-facing trailing scale is characteristic. It is usually annular with central clearing and migratory, which is not described here. It is also steroid-responsive; biopsy would distinguish.
3. **Notalgia paresthetica with secondary lichen simplex chronicus:** sensory symptoms preceded the visible lesion by 6–9 months, it is unilateral on the upper back, and she has cervical radiculitis. The classic picture is a hyperpigmented paramedian patch, not a scaly erythematous one, but a neuropathic itch-scratch component may be sustaining the lesion.
4. **Squamous cell carcinoma in situ (Bowen disease) or superficial basal cell carcinoma:** must be excluded. A solitary, persistent, well-demarcated scaly erythematous patch in an older adult that resists treatment fits. This cannot be excluded without in-person exam, dermoscopy and biopsy.
5. **Tinea corporis / tinea incognito:** unlikely after antifungal failure, but never tested by KOH.
6. **Psoriasis (solitary plaque):** possible; scale is usually thicker and diffuse.
7. **Less likely:** pityriasis rosea herald patch (excluded by duration), granuloma annulare (non-scaly), subacute cutaneous lupus, mycosis fungoides patch, fixed drug eruption, allergic contact dermatitis (for example bra strap or clasp).

## Plan
1. **Medication (ordered):** Triamcinolone acetonide 0.1% ointment, thin layer to the lesion twice daily for 2 weeks; may continue to a maximum of 4 weeks if improving, then stop. Dispense 30 g, no refills.
   - Ointment chosen for better penetration and fewer sensitizers.
   - Not for face, skin folds or groin.
   - Counsel on atrophy, striae, telangiectasia and hypopigmentation with overuse.
   - Systemic absorption from a 3–4 cm area is negligible; no effect on glycemic control expected.
   - Confirm allergy history before first use.
2. **Stop** ketoconazole and over-the-counter hydrocortisone.
3. **Skin care:** Fragrance-free emollient (petrolatum or ceramide cream) at least twice daily and after bathing. Short lukewarm showers with a mild soap-free cleanser. Avoid scratching and rubbing; reduce friction from straps or clasps over the site.
4. **Baseline for primary care:** Photograph and measure the lesion now and at follow-up, and upload the photos for dermatology review. A KOH scraping of the scaly edge before starting the steroid is suggested if readily available.
5. **Follow-up (ordered):** Dermatology referral, reassess at about 4 weeks (target 2023-05-06).
   - **Resolved or markedly improved:** stop the steroid and continue emollients; flares may be re-treated with triamcinolone twice daily for up to 2 weeks.
   - **Partial improvement:** in-person dermatology review; consider a short course of a higher-potency steroid (for example clobetasol 0.05% ointment twice daily for 2 weeks) and/or biopsy.
   - **No improvement, or recurrence in the same spot after stopping:** in-person visit for dermoscopy and punch or shave biopsy (H&E with PAS) to exclude SCC in situ, superficial BCC, erythema annulare centrifugum, psoriasis and mycosis fungoides.
   - **Itch or dysesthesia persisting after the rash clears:** treat as notalgia paresthetica (topical capsaicin or pramoxine; consider gabapentin; evaluate the cervical/thoracic spine).
6. **Escalation: contact dermatology sooner than 4 weeks for:**
   - enlargement, thickening or induration;
   - ulceration, bleeding or crusting;
   - pigment change;
   - new lesions elsewhere;
   - signs of infection (warmth, pus, spreading redness, fever).

   Stop the ointment and call if skin thinning, worsening or a spreading ring-shaped rash develops (possible tinea incognito).

This e-consult is advisory. The diagnosis is presumptive pending response to therapy and, if needed, biopsy.

*Electronically signed: Dr. Jessica Stewart, Dermatology, 2023-04-08*