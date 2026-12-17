I've ordered enoxaparin as the US substitute for nadroparin, and the order is signed and waiting for pharmacist verification. The assessment note is also signed. Both writes show in the audit log.

**What the chart shows**
- **Prior clot:** a left thigh-to-knee (femoral-popliteal) DVT on 2019-10-07, after 8 months on a combined estrogen birth-control pill. There was no surgery, injury or immobility, so it was provoked by estrogen. She was treated with 6 months of rivaroxaban, and the 2019 hematology plan already called for preventive anticoagulation during and for 6 weeks after any future pregnancy.
- **Now:** she is about 12 weeks pregnant with her first child, due 2024-12-09, with no complications. Weight 71 kg, creatinine 0.6, platelets 248K, hemoglobin 12.0, no bleeding. Her nadroparin 3800 IU daily (started in Italy; not sold in the US) runs out on 2024-06-08.

**Decision**
- **Preventive anticoagulation is still needed** through the rest of the pregnancy and for 6 weeks after delivery.
- **Suitable:** low-molecular-weight heparin, with enoxaparin as the first choice. Dalteparin 5000 units daily or subcutaneous unfractionated heparin are backups.
- **Not suitable:**
  - Rivaroxaban and the other oral anticoagulants in its class: they cross the placenta and should be avoided in pregnancy and while breastfeeding.
  - Warfarin: it causes birth defects (acceptable only after delivery).
  - Fondaparinux: reserve it for a heparin reaction.
  - Aspirin alone: not enough protection.
  - A higher, weight-adjusted dose: not needed at 71 kg with normal kidney function and platelets.

**Order** (`MedicationRequest/c5e0cc4d-…`): enoxaparin 40 mg/0.4 mL prefilled syringe, 40 mg injected under the skin once daily. It starts 2024-06-09, the day after her last nadroparin dose, and runs through delivery and 6 weeks postpartum. Quantity is 30 syringes with 11 refills.

**Note** (`DocumentReference/7fc8dbad-…`, signed): covers the indication, why each drug was chosen or ruled out, and the plan for:
- holding and restarting the injections around delivery
- blood count and weight checks each trimester
- avoiding regular NSAIDs (anti-inflammatory painkillers)
- continuing to avoid estrogen birth control

It also records the answer to her request: going back to the 2019 pill is declined, with the reason explained. I read the note text back and it displays correctly.

**Still open:**
- Her allergies have never been recorded in the chart. The note flags this to confirm with her before the prescription is dispensed.
- The old nadroparin entry is still marked active because she is using it until 2024-06-08; it should be closed out after that.
- There was no inbox task for this patient, so nothing needed to be marked done.