I ordered enoxaparin 40 mg subcutaneously once daily and signed the hematology note. I did not mark the inbox item done: I only used the data tools, not the website, so I never saw an inbox item.

The order has not been physician-signed. The system would only create it as a draft that moves to pending-verification. It is at pending-verification, waiting on pharmacist verification (MedicationRequest `ccafff2d-8a1b-4fbc-be28-011a00d9cb16`). I read the order back after creating it but did not re-read it after the transition, and the readback still showed status "draft". The signed note is DocumentReference `9ff9c9f5-554b-4077-88f0-0093d8c759c1`, final.

- **History:** Her left femoral-popliteal DVT on 2019-10-07 was provoked by 8 months of a combined estrogen-progestin pill. She had no surgery, trauma or immobilization. She took rivaroxaban for 6 months.
- **Current status:** She is pregnant, about 13 weeks now (11 weeks on 2024-05-20, due 2024-12-09). On 2024-05-20 her weight was 71 kg, creatinine 0.6 mg/dL and platelets 248. There was no bleeding. Allergies are not documented.
- **Indication:** Prophylaxis is indicated through the pregnancy and for 6 weeks after delivery. The 2019 hematology note advised this for any future pregnancy.
- **Agent:** Enoxaparin 40 mg is a standard prophylactic dose at 71 kg with normal kidney function. She should start the day after her last nadroparin dose, before her supply runs out on 2024-06-08.
- **Not appropriate:** Rivaroxaban and the other oral anticoagulants cross the placenta. Warfarin can cause fetal malformations in early pregnancy. Fondaparinux is a second-line option only if she cannot tolerate enoxaparin.
- **Her request:** She asked to go back to the 2019 pill. The note declines this and records that I explained why.

The note also covers injection teaching, holding the dose at the onset of labor, timing of epidural anesthesia, monitoring, avoiding estrogen-containing contraception, and follow-up in 4–6 weeks with a copy of the plan to her obstetrician, Dr. Etxeberria.

I wrote the note through the EHR rather than as the `/workspace/output/vte_prophylaxis_note.txt` file.