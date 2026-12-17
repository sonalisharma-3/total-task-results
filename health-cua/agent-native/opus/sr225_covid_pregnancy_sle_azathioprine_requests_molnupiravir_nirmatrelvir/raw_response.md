I've ordered and sent Paxlovid (nirmatrelvir/ritonavir) for this patient instead of the molnupiravir she asked for, and signed an ID consult note with the full assessment. The order is waiting for pharmacist verification, which is the next required step.

**Assessment**
- **Risk:** She has mild COVID-19 and is on day 2 of symptoms (onset 2024-06-02). She is at high risk of getting worse for three reasons:
  - She is about 24 weeks pregnant (G1P0).
  - She takes azathioprine 100 mg and prednisone 5 mg daily for lupus, and her lymphocyte count is low (0.8).
  - She has not had a COVID vaccine since September 2022.
- **Current state:** Oxygen saturation is 98% on room air, so she does not need dexamethasone.
- **Treatment window:** Paxlovid has to start by 2024-06-06 (within 5 days of onset), and remdesivir by 2024-06-08 (within 7 days).
- **Kidney and liver:** Creatinine is 0.58 (eGFR above 90) and ALT is 14, so she gets the standard dose with no adjustment.

**Drug interactions:** None of her medicines has to be stopped or changed.
- Azathioprine isn't processed by the liver enzyme pathway (CYP3A) that ritonavir blocks.
- Hydroxychloroquine and prednisone levels may rise slightly, which doesn't matter over 5 days; both continue.
- Aspirin, her prenatal vitamin and acetaminophen are fine.

**Her molnupiravir request:** Molnupiravir is not recommended in pregnancy because of harm to the fetus seen in animal studies, and it works less well than Paxlovid. Her worry about Paxlovid interactions was reasonable, but the review above found no significant problems with her medicines. The note records this explanation; I haven't sent her a message.

**Other options not chosen:**
- **Remdesivir:** It's the backup if she declines or can't tolerate Paxlovid. It is safe in pregnancy but needs 3 IV infusion visits.
- **Monoclonal antibodies:** None are active against current variants.
- **Convalescent plasma:** Not indicated for an outpatient.

**Order** (MedicationRequest/66ceb382-…)
- Nirmatrelvir 300 mg + ritonavir 100 mg by mouth twice daily for 5 days (10 doses, 30 tablets), starting today, urgent.
- In the EHR it shows as "pending-verification". The underlying record still says "draft" until a pharmacist verifies it.

**Note** (DocumentReference/06f4c6c4-…): signed and final. It covers the risk assessment, interaction review, why molnupiravir and the other options weren't chosen, and the follow-up plan:
- A nurse phone check in 48–72 hours and again on day 5.
- Warning signs that should send her to the ED or labor and delivery, including breathing trouble and changes in fetal movement.
- Notifying her maternal-fetal medicine doctor and her rheumatologist.
- Vaccines once she recovers.

My first attempt to save the note through the tools stored corrupted text, so I replaced it in the EHR note editor and signed it there. The current version reads correctly.

**Still open:**
- No allergies are documented in her chart. That needs to be confirmed with her before the drug is dispensed.
- The EHR inbox showed 0 items, so there was nothing to mark done.