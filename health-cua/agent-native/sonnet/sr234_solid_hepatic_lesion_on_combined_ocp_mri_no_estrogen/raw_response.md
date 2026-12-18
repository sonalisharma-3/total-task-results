I placed the liver MRI order, stopped the combined pill, ordered an estrogen-free replacement and signed the note. The replacement pill is not yet active, because it still needs pharmacy verification. The write-log check failed with a "patient not found" error. I did not use the website, and I could not mark an inbox item done because I found no tool for it.

**Interpretation**
- **Liver lesion:** The ultrasound shows a 4.8 × 4.1 cm solid, well-circumscribed lesion in segment 6 with internal vascularity. Her liver is otherwise normal and she has had 12 years of estrogen exposure from the combined pill. That makes hepatic adenoma the most likely diagnosis. Focal nodular hyperplasia (FNH) and hemangioma are the alternatives, and malignancy still has to be excluded. It needs multiphase contrast MRI, and it is at the 5 cm size where bleeding risk rises.
- **Gallbladder polyp:** It is a single 4 mm polyp with no stones, no wall thickening and no other risk factors, and she is under 50. It needs no surveillance or surgery. I documented reassessing only if symptoms change.

**What I did in the EHR**
- **MRI order:** I placed an urgent multiphase MRI liver (`ServiceRequest/40bd183b-26a6-49a3-8aea-8c13bfebd212`), which is active.
- **Refill decision:** I declined to refill the ethinyl estradiol pill because of the suspected adenoma. I discontinued `MedicationRequest/sr-234-med-0`, which now reads "stopped".
- **Replacement pill:** I ordered norethindrone 0.35 mg daily, 28 tablets with 2 refills (`MedicationRequest/e8812a8c-74a3-4236-a8af-e53ad02a9628`). It is in "pending-verification".
- **Note:** I signed the assessment and plan (`DocumentReference/3b4ca990-cabf-422b-8619-53a5f1984cea`, docStatus final). It covers the interpretation, orders, medication decision and follow-up. Follow-up is a call to the patient with the results, an office visit about 2 weeks after the MRI and referral to hepatology or hepatobiliary surgery depending on the MRI. It also covers bleed warning signs and repeat imaging 6 months after stopping estrogen.

The patient has about 4 days of combined pills left. I wrote that she should switch the day after her last one and use backup condoms for 48 hours. Her allergies are not documented in the chart, so I did not assume none.