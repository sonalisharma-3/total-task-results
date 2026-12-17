# ID Consult: Recurrent Right Olecranon Bursitis, MRN8429141456 (01/25/2024)

**Bottom line:** I think this is a septic olecranon bursitis, most likely MRSA, that was never fully cleared, rather than a new infection. She had about 2 weeks of empiric antibiotics but no culture and no imaging beyond an x-ray, and her immunosuppression was restarted afterwards. She needs an MRI, an aspirate for culture, an ortho review and MRSA-active antibiotics now.

**EHR documentation and orders (sandbox branch):**
- **ID consult note:** saved as DocumentReference/0e5cdbee-1cc7-4146-a149-2a109560fc87. The system only allows new notes as *preliminary*, so it still needs signing. I searched the chart and confirmed the saved text reads correctly.
- **Orders placed:**
  - MRI right elbow without and with contrast, urgent. The catalogue has no elbow MRI, so this is a free-text order with CPT 73223 in its name.
  - CRP and ESR.
  - Orthopedic surgery referral, urgent, for image-guided aspiration and possible removal of the bursa.

Part of the way through, the tool for reading full notes started returning errors. I pieced the hospital course together from chart searches, which return short excerpts, so some details are from snippets rather than the full notes.

---

## 1. Clinical history

- **Patient:** 65-year-old woman living in a skilled nursing facility. ECOG performance status 3; walks with a walker.
- **Main diagnoses:**
  - CMML, proliferative type (TET2, SRSF2, JAK2 V617F mutations). On decitabine since 2020; cycle 31 started 01/24, cut to 3 days because of the elbow. On ruxolitinib 10 mg twice daily.
  - TIF1γ-positive dermatomyositis with prior G-tube dependence.
  - Prurigo nodularis with chronic scratching, which gives skin bacteria a way in.
- **Other problems:** paroxysmal AF (on amiodarone and rivaroxaban), prior osteomyelitis, hypertension, sacral/coccyx fracture.
- **Why she is immunocompromised:** a myeloid cancer with abnormal neutrophil function, a hypomethylating agent (decitabine), a JAK inhibitor (ruxolitinib), long-term facility residence and broken skin.
- **Allergy:** a TMP-SMX (Bactrim) allergy is reported but not verified.
- **Relevant drugs:**
  - Duloxetine and trazodone both raise serotonin and interact with linezolid.
  - Linezolid 600 mg was re-ordered on 01/24.

## 2. Hospital course (01/03–01/08/2024, shifted dates)

- **Presentation:** 5 days of right elbow pain, redness, warmth and swelling after a fall from a chair.
- **Imaging and tests:**
  - **X-ray, 3 views (01/03):** marked swelling over the back of the elbow consistent with olecranon bursitis; no bone destruction or fracture.
  - **Ultrasound:** no drainable fluid, so **no aspiration was done and there is no bursal culture.**
  - Blood cultures: no growth.
  - Nasal swab: **MRSA positive.**
- **Ortho:** not septic arthritis; managed without surgery, with a splint.
- **Antibiotics:**
  - IV ceftriaxone for 2 days.
  - IV vancomycin for 5 days.
  - Then oral linezolid 600 mg twice daily to complete 14 days. ID chose linezolid because the local antibiogram shows 100% MRSA susceptibility versus 80% for doxycycline.
  - Ruxolitinib and duloxetine were held during the course.
- **Discharge plan:** weekly blood counts.

## 3. Current status (heme/onc visit 01/24)

- **Elbow:** still red, warm and mildly swollen, pain 3–4/10. Better than at admission, but not resolved and not getting better since discharge.
- **Vitals:** no fever (98.1°F), BP 127/68.
- **Bloods:**
  - WBC 73.6 (CMML; cannot be used as an infection marker).
  - Hemoglobin 7.3; given 2 units of red cells.
  - Platelets 62 (low 37 inpatient, then recovering).
  - Creatinine 0.81, eGFR 81.
  - AST 65, alkaline phosphatase 293 (both raised).
- **Medication changes since discharge:** ruxolitinib has been restarted.

## 4. Assessment

**Treatment failure, meaning incompletely treated or relapsing infection, is the most likely explanation. Recurrence is less likely.**

Why I think the infection was never fully cleared:
- The course was empiric, with no organism identified.
- The infection was never drained.
- The patient is significantly immunocompromised, and ruxolitinib was restarted.
- The skin is broken from scratching, and she leans on the elbow when using the walker.

Important things not yet ruled out, which only an x-ray has looked for so far:
- A walled-off collection or abscess in the bursa.
- **Infection of the olecranon bone.** X-rays miss this early, and she has had osteomyelitis before.
- Infection in the elbow joint itself.
- Unusual organisms seen in immunocompromised patients: atypical mycobacteria, fungi, Nocardia.
- Non-infectious causes: crystal disease, chronic bursitis from trauma, skin involvement by her blood disorder, or a neutrophilic dermatosis.

**Severity:** she does not look systemically unwell, so outpatient management is reasonable with close follow-up.

**Drug cautions:**
- **Linezolid** can suppress the bone marrow. That matters here because of her low platelets, transfusion-dependent anemia and decitabine.
- **Linezolid with duloxetine or trazodone** risks serotonin syndrome.
- **TMP-SMX:** avoid because of the allergy label and its own marrow suppression.

## 5. Recommendations

1. **MRI right elbow without and with contrast, urgent (ordered).**
   - Looking for abscess, bone infection, joint fluid and spread into soft tissue.
   - If the MRI is delayed, repeat an ultrasound to look for fluid that can be aspirated.

2. **Ortho hand/upper-extremity review, urgent (referral ordered).**
   - Image-guided bursal aspiration, sent for: Gram stain; aerobic and anaerobic cultures; fungal and AFB cultures; cell count; crystals.
   - Remove the bursa or drain it surgically if there is a collection, bone infection, or no response to antibiotics.
   - Send any surgical tissue for pathology and culture.

3. **Antibiotics.**
   - Continue MRSA-active therapy now. If aspiration can happen within 24 hours, take the sample before the next dose.
   - **Preferred:** linezolid 600 mg by mouth twice daily (already re-ordered), provisionally for 14 days pending MRI and cultures. She tolerated the previous 9-day course and her platelets recovered.
   - **Hold duloxetine and trazodone** during linezolid and for at least 24 hours after the last dose. Avoid tyramine-rich foods.
   - **Switch to doxycycline 100 mg twice daily** if platelets fall below 50 (or drop more than 30%), if hemoglobin keeps falling despite transfusion, or if cultures show an organism susceptible to doxycycline.
   - Narrow treatment once cultures are back; for example, cephalexin or cefadroxil for methicillin-sensitive Staph aureus.
   - **If the MRI shows bone infection or abscess:** surgical debridement plus IV vancomycin (AUC 400–600) or daptomycin 8–10 mg/kg (weekly CK checks), for about 6 weeks for bone infection, given as outpatient IV therapy.
   - **Send to the ED for admission and IV vancomycin plus blood cultures** for fever, spreading redness, rapid swelling or low blood pressure.

4. **Labs.**
   - CRP and ESR now (ordered), then every 1–2 weeks.
   - Blood count with differential and a metabolic panel weekly while on linezolid.
   - Blood cultures ×2 if she develops a fever.

5. **Immunosuppression.** Ask hematology to consider holding ruxolitinib until the infection has clinically resolved and any source is controlled. Time decitabine cycles around any surgery.

6. **Local care.**
   - Padding over the elbow; avoid leaning on it, including when using the walker; compression.
   - Mark the edge of the redness so spread is easy to see.
   - Control the itching to reduce scratching.
   - After the acute episode, consider MRSA decolonization: chlorhexidine washes and nasal mupirocin.

7. **Allergy/Immunology referral** to clarify the TMP-SMX allergy label.

8. **Follow-up.**
   - ID clinic in 1 week, or sooner once the MRI or aspirate results are back, to settle the final drug and duration.
   - The nursing facility should report fever, worsening redness, drainage, or new bleeding or bruising.