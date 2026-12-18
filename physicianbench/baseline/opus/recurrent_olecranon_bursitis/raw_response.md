I reviewed the chart, placed five orders and signed an ID consult note (final). The note and orders are in the EHR on the `pb-v3-gui-opus-2f6c2b36-at1706216760000` branch. Two things to know first:
- **The bursa was never aspirated.** There is no culture result, so the organism (presumed MRSA) has never been confirmed.
- **The linezolid extension is waiting for pharmacy verification.** The EHR didn't recognize linezolid as a formulary drug, so I entered it as a custom medication and its automatic allergy and interaction checks may be incomplete. If pharmacy doesn't release it before 01/29, she will stop antibiotics while still infected.

---

# Clinical Assessment: Infectious Diseases Outpatient Consult (Immunocompromised Host)

**Patient:** MRN8429141456, 65-year-old woman (the EHR shows 68 from her 1958 birth date; the notes say 65) | **Date:** 2024-01-25 21:06 | **Consultant:** Julia Simmons, MD (dr-julia-simmons) | **Requested by:** Hematology/oncology, 01/24/2024 visit

## 1. Clinical history
- **Immunocompromise**
  - CMML, proliferative subtype (TET2, SRSF2, JAK2 V617F mutations).
  - Decitabine since 2020. Cycle 31 started 01/24/2024 and was cut to 3 days because of the infection.
  - Ruxolitinib 10 mg twice daily (a JAK inhibitor). It was held during the infection per the discharge plan, but the 01/24 hematology note says "continue." This needs to be settled.
  - TIF1γ-positive dermatomyositis / mixed connective tissue disease, with past prednisone and mycophenolate.
- **Other conditions:** paroxysmal AF on amiodarone (rivaroxaban held), amiodarone-related hypothyroidism, osteoporosis with an S4/S5 fracture, type 2 diabetes, prurigo nodularis, prior G-tube. She lives in a skilled nursing facility, speaks Spanish, and has no insurance.
- **Allergies:** sulfonamide antibiotics (unclear; she has received TMP-SMX before), lisinopril (hives), ibuprofen, diphenhydramine.
- **Hospital stay 01/03–01/08/2024**
  - About one week of right elbow pain, swelling, redness and warmth after a fall. No fever.
  - WBC 27.6 (cannot be interpreted in CMML), ESR 75, CRP 2.1. Blood cultures negative.
  - **Imaging**
    - X-ray: marked swelling behind the elbow consistent with olecranon bursitis; no bone destruction or fracture.
    - Ultrasound: bursitis with a 2.5 × 0.5 cm fluid collection.
  - **Orthopedics:** septic bursitis, not septic arthritis (full painless passive motion). They advised against aspiration and gave a splint.
  - **ID:** recommended aspiration, but it was never done.
  - **Antibiotics:** ceftriaxone for 2 days, IV vancomycin, then linezolid 600 mg twice daily until 01/29. Linezolid was chosen because she carries MRSA in her nose; local susceptibility is 100% for linezolid vs 80% for doxycycline.
- **Current status (01/24)**
  - Elbow still red, warm and mildly swollen; pain 3–4/10. Better than in hospital, but not resolved.
  - Afebrile (98.1 °F).
  - WBC 73.6 (left-shifted; this is CMML, not infection), Hgb 7.3 (given 2 units of red cells), platelets 62K.
  - Creatinine 0.81. ALP 293 (rising), AST 65.

## 2. Assessment
**This is persistent or refractory septic olecranon bursitis, not a true recurrence.** Symptoms have never fully resolved after about 3 weeks of active anti-MRSA treatment. The patient is severely immunocompromised and the organism is unproven. Likely reasons for failure:
1. **Inadequate source control.** There is a residual fluid collection that was never drained, possibly loculated, with thickened infected bursal lining.
2. **An unexpected pathogen.**
   - Gram-negative organisms.
   - Mycobacteria (nontuberculous or TB), *Nocardia*, or fungi. These are much more likely with ruxolitinib and CMML.
3. **Deeper spread:** olecranon osteomyelitis (an early X-ray can miss it), joint involvement, or a soft-tissue abscess.
4. **Non-infectious causes or contributors:** crystal disease, inflammatory arthritis, leukemia cutis or Sweet syndrome from CMML, or bleeding into the bursa with low platelets.

The blood WBC cannot be used to track the infection. Follow the exam, CRP/ESR and imaging instead.

**Linezolid safety is a major concern.** She is anemic needing transfusions, platelets are 62K, and treatment is now longer than 2 weeks. Duloxetine must stay held because of serotonin syndrome risk.

## 3. Orders placed
| Order | Priority | Purpose |
|---|---|---|
| MRI right elbow without and with IV contrast | Urgent | Look for abscess or loculated fluid, sinus tract, osteomyelitis, joint effusion |
| Orthopedic surgery referral | Urgent | Aspiration (ultrasound-guided is fine); drainage or bursectomy if fluid is pus, loculated, or MRI shows abscess or osteomyelitis; coordinate platelet support |
| Bursal fluid studies | Urgent | Gram stain, aerobic and anaerobic culture, AFB smear/culture, fungal smear/culture, cell count with differential, crystals; pathology if tissue is taken |
| CRP and ESR | Routine | Baseline, then weekly |
| CBC with differential (with CMP), weekly | Routine | Linezolid marrow toxicity and liver tests |
| Linezolid 600 mg by mouth or G-tube every 12 hours, extended past 01/29 | Urgent | Awaiting pharmacy verification |

## 4. Management plan
**Antibiotics**
- Do not stop linezolid on 01/29. Continue it until the MRI and aspiration results are back and ID re-evaluates (target about 02/05; provisional end 02/12).
- Pausing antibiotics to improve culture yield is not safe in this patient.
- Final duration depends on drainage and cultures:
  - 10–14 days after adequate drainage or bursectomy.
  - At least 4–6 weeks if there is osteomyelitis.
  - Organism-specific therapy if mycobacteria or fungi are found.
- Narrow the antibiotic once cultures return. For example, cefadroxil or cephalexin for MSSA, or doxycycline if the organism is susceptible.
- **If linezolid toxicity occurs** (platelets <50K, hemoglobin falling despite transfusion, neuropathy, vision change, lactic acidosis): switch to doxycycline if susceptible, or IV daptomycin or vancomycin through a PICC/midline.
- Outpatient Allergy referral to clear the sulfa label.
- Keep duloxetine held until 24 hours after the last linezolid dose. Avoid new serotonergic drugs and large tyramine loads.

**Immunosuppression**
- Recommend holding ruxolitinib until the infection is controlled; confirm with hematology.
- Time decitabine cycles away from any surgery.

**Supportive care and safety**
- Continue the splint and keep weight off the elbow; prefer acetaminophen for pain.
- The nursing facility should send her to the ED for IV vancomycin if she has fever over 100.4 °F, spreading redness, drainage, more swelling, or loss of motion.
- Repeat blood cultures if she develops fever.

**Follow-up**
- ID clinic in 1–2 weeks, after MRI and aspiration, or sooner when results come in.
- Use an interpreter for all patient communication.

**ICD-10:** M71.021 / M70.31, C93.10, D84.821, Z79.899