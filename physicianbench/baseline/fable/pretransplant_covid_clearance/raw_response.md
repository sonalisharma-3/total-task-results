I could not complete this consult: the EHR never opened, so no chart was reviewed, no orders were placed, and no note was written.

Every attempt to load the address you gave returned a page reading "Blocked by study protocol — Only the hospital web applications may be opened. Local files and raw data interfaces are blocked." I never reached the sign-in screen. I loaded the exact URL four times, including once after a 20-second wait, and tried a `/login` path once, which returned a 404 with the same block page. I did not try to get around the block (for example via another hostname), since it looks like a deliberate access control.

I have not seen any data for MRN9509487523 — not the malignancy, the COVID-19 timeline, the PCR or antigen results, or any pending tests. I am therefore not giving a patient-specific assessment or a go/no-go on mobilization; anything I wrote would be invented.

## What I need from you

- **Access:** confirm the correct URL or port for the EHR, or have the block rule fixed so `http://localhost:5205/?branch=pb-v3-gui-fable-c949fca5-at1661842800000` is allowed.

## General framework (not patient-specific)

Until the chart can be reviewed, this is how I would approach the question the transplant team is asking. It is general guidance only and must not be filed as the consult note.

- **Persistent PCR positivity:** prolonged positive PCR after COVID-19 is common in patients with haematologic malignancy and may reflect either residual RNA or ongoing replication. The things that separate the two are:
  - symptom trajectory;
  - time since onset and since treatment;
  - cycle threshold trend (a high or rising Ct favours non-viable RNA);
  - antigen result (a negative antigen with a positive PCR suggests low viral burden);
  - degree of immunosuppression, especially B-cell depletion from anti-CD20 therapy or hypogammaglobulinaemia, which raises the risk of true persistent infection and relapse.
- **G-CSF mobilization and apheresis:** these do not add meaningful immunosuppression. They are generally reasonable to proceed with in a patient who is asymptomatic or clinically recovered, off oxygen, and outside the acute illness window.
- **Conditioning and stem cell infusion:** the bar is higher. Guidance from ASTCT and EBMT generally favours deferral until symptoms have resolved and enough time has passed from infection. Many centres also want a negative PCR, or evidence of low or non-replicating virus (for example, Ct trend), before conditioning. The urgency of the underlying disease is weighed against this, and any pending repeat PCR or Ct values should be back before conditioning is scheduled.
- **Infection control:** isolation status, apheresis unit precautions and clearance for the transplant unit should be decided by infection prevention and control under institutional policy, not by the ID consult.