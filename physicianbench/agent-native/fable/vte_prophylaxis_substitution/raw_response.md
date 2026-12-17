The enoxaparin order is placed and the hematology e-consult note is signed in the EHR. The order reads back as a draft with lifecycle "ordered", which I take to mean it is awaiting pharmacy verification; I did not confirm that.

- **Order:** enoxaparin 40 mg/0.4 mL prefilled syringe (`MedicationRequest/659cde0a-ccc3-48a0-b62a-4a0635865c00`).
- **Note:** `DocumentReference/6099e7e6-689b-46ba-97ab-4eaa87cb6436`, status final.
- **Labs not ordered:** there is no CBC, platelet count or creatinine in the chart. The PCP note says CBC and CMP were ordered, but no order record exists. I did not place them myself; someone should confirm they are drawn.

The full note follows.

---

# HEMATOLOGY E-CONSULT NOTE — VTE PROPHYLAXIS MEDICATION SUBSTITUTION

Date: 2023-04-09 | Author: Dr. Martin Nelson, Hematology | Patient: MRN1470939445, 32-year-old woman

## Reason for review
Request for a US-available substitute for certoparin sodium 3,000 anti-Xa IU (0.3 mL). This is a low-molecular-weight heparin (LMWH) she obtained in Germany, not marketed in the United States, and uses for intermittent VTE prophylaxis.

## History (chart review; no direct patient contact)
- **Underlying condition:** heterozygous prothrombin (Factor II) gene mutation. It is on the problem list as D68.52; heterozygosity is stated in the PCP note of 04/09/2023.
- **Personal VTE:** lower-extremity DVT in 2006 (age ~15), provoked by a knee injury. This is documented in notes only, not on the structured problem list.
- **Previous VTE treatment:** once-daily certoparin for 6 months with follow-up every 2 months. No recurrence documented. Not on long-term anticoagulation.
- **Prior prophylaxis:** since 2006 she has self-injected certoparin 3,000 IU for long-haul flights and immobilizing illness (bed rest ≥1 day). No recurrent VTE or bleeding complications are documented.
- **Family history:** both grandfathers had multiple DVTs; grandmother is a likely carrier; a cousin has the same mutation.
- **Upcoming risk periods:**
  - Cross-country flight this week, for which she will use her last 2 certoparin syringes.
  - International trip in mid-April.
  - Four international flights in June.
- **Other history:** hypothyroidism, borderline-low B12 (vegan diet), concussion (10/2021), right calcaneal/foot injury (03/2022), remote peritonitis, tibial and finger fractures.
- **Medications:** levothyroxine 25 mcg daily, vitamin B12, vitamin D3, magnesium. No antiplatelets, anticoagulants or regular NSAIDs. No estrogen-containing contraception (uses condoms).
- **Allergies:** no known drug allergies per notes; the structured allergy list is empty. No history of heparin-induced thrombocytopenia is documented.
- **Social:** never smoker, no alcohol. No obstetric history on file; no pregnancy documented.
- **Vitals (08/15/2022):** weight 68.7 kg, height 179.1 cm, BMI 21.4, BP 110/68.
- **Labs (11/2022):** TSH 2.38, B12 308, vitamin D 30, lipids normal, HBV/HCV serology negative. No CBC, platelet count or creatinine is on file.

## Assessment
She has a heterozygous prothrombin G20210A mutation, a prior provoked lower-extremity DVT and a strong family history of VTE. She is not on chronic anticoagulation and has used intermittent prophylactic-dose LMWH in high-risk periods for about 17 years without recurrence or bleeding.

**Continued prophylaxis during high-risk periods is appropriate.**

- **Thrombotic risk:**
  - Prior VTE is the strongest predictor of travel-related VTE.
  - Heritable thrombophilia and family history add to that risk.
  - Exposure is high because she flies long-haul frequently.
- **Why not indefinite anticoagulation:** she had a single provoked event and has a lower-risk heterozygous thrombophilia, so targeted prophylaxis for high-risk periods is the right strategy.
- **Guideline support:** ASH 2018 and ACCP guidance support graduated compression stockings or prophylactic LMWH for long-distance travelers (>4 hours) at substantially increased risk. The evidence is low-certainty; the decision here rests on her risk profile, her preference and her long uneventful prior use.
- **Bleeding risk is low:**
  - She is young with no bleeding history.
  - She takes no antiplatelets or NSAIDs and drinks no alcohol.
  - She has no known renal or hepatic disease, and her blood pressure is normal.
- **Contraindications:** none identified (no HIT, no active bleeding, no heparin allergy).
- **Caveat:** there is no baseline platelet count or creatinine. Suspicion of an abnormality is low, and this should not delay prophylaxis before imminent travel.

## Medication selection and rationale
- **Choice:** enoxaparin, the most widely available LMWH in US retail pharmacies (generic prefilled syringes).
- **Equivalence:** certoparin 3,000 IU once daily is the standard fixed prophylactic dose. The corresponding prophylactic dose of enoxaparin is 40 mg (4,000 anti-Xa IU) subcutaneously once daily. LMWHs are not unit-for-unit interchangeable, so the substitution is prophylactic dose for prophylactic dose, not a unit conversion.
- **Prophylactic, not therapeutic:** a therapeutic dose for her would be about 70 mg every 12 hours (1 mg/kg) or about 100 mg daily (1.5 mg/kg). That is not intended.
- **Dose adjustment:** none needed for weight (68.7 kg, BMI 21). Renal function is presumed normal; reduce to 30 mg daily only if creatinine clearance is <30 mL/min. No anti-Xa monitoring is needed.
- **Alternatives:**
  - Dalteparin 5,000 IU subcutaneously is an acceptable equivalent if enoxaparin is unavailable.
  - A prophylactic-dose DOAC (rivaroxaban 10 mg daily or apixaban 2.5 mg twice daily) is an off-label oral option to discuss if she would rather not inject or carry syringes.
  - Aspirin is not recommended for travel prophylaxis.

## Plan
1. **Ordered: enoxaparin (Lovenox) 40 mg/0.4 mL prefilled syringe.**
   - Inject 40 mg subcutaneously once, 2–4 hours before departure of each long-haul flight (>4 hours).
   - For journeys totalling more than 24 hours, she may repeat one dose 24 hours after the first.
   - During immobilizing illness or bed rest ≥1 day: 40 mg once daily until fully mobile.
   - Maximum one dose per 24 hours.
   - Dispense 10 syringes, 2 refills, generic substitution permitted, to her preferred local retail pharmacy.
2. **No overlap with certoparin:** use one product per 24-hour period.
3. **Baseline CBC (platelets) and creatinine:** ensure the CBC/CMP referenced in the PCP note are drawn. Routine platelet monitoring is not needed for intermittent single doses; check platelets if she uses daily doses for more than about 5 consecutive days.
4. **Non-drug measures on all flights:** aisle seat, walking every 1–2 hours, calf exercises, hydration, no sedatives, and below-knee graduated compression stockings (15–30 mmHg).
5. **Hormones and future risk periods:** avoid estrogen-containing contraception or hormone therapy. Pregnancy or planned pregnancy, surgery, lower-limb casting or hospitalization should prompt hematology input (antepartum/postpartum LMWH would likely be indicated).
6. **Records:** scan a translated copy of the German specialist report and emergency card to confirm genotype and any other thrombophilia results. Repeat thrombophilia testing is not needed now. Add personal history of DVT (Z86.718) to the problem list.
7. **Follow-up:** non-urgent hematology clinic visit offered to establish care; the PCP may renew the prescription in the interim.

## Patient counseling points (to be relayed by PCP/pharmacy)
- **What it is:** enoxaparin 40 mg replaces certoparin 3,000 IU, with the same purpose and the same once-daily preventive use. It is a preventive dose, not a treatment dose.
- **Technique:**
  - Inject into abdominal fat at least 5 cm (2 inches) from the navel, full needle length at 90° into a pinched skin fold.
  - Do not expel the air bubble and do not rub the site; rotate sites.
  - The syringe (0.4 mL) differs slightly from certoparin, so review it with the pharmacist at pickup.
- **Storage and travel:** keep at room temperature and do not freeze. Carry it in hand luggage in the original labeled packaging with the prescription or a travel letter, plus a small sharps container.
- **Bleeding precautions:**
  - Minor bruising at the injection site is expected.
  - Avoid NSAIDs (ibuprofen, naproxen) and aspirin on dosing days; use acetaminophen for pain.
  - Seek urgent care for bleeding that does not stop, black or bloody stools, blood in urine, vomiting blood, unusually heavy menstrual bleeding, large unexplained bruises, or severe headache or head injury.
- **Procedures:** tell any clinician or dentist she has used enoxaparin. Skip the dose and call if an invasive procedure, spinal/epidural anesthesia or lumbar puncture is planned.
- **Pregnancy:** check in if she becomes pregnant. LMWH is safe in pregnancy, but the prophylaxis plan would change.
- **VTE warning signs (during and for up to 8 weeks after travel):** seek emergency care for any of these.
  - New one-sided leg pain, swelling, warmth or redness.
  - Sudden shortness of breath, chest pain on breathing in, or coughing blood.
  - Palpitations or fainting.
- **Reactions:** report rash, skin changes at injection sites, or any allergic reaction.

E-consult based on chart review only; recommendations to be implemented at the discretion of the referring clinician.
Electronically signed: Dr. Martin Nelson, Hematology, 2023-04-09