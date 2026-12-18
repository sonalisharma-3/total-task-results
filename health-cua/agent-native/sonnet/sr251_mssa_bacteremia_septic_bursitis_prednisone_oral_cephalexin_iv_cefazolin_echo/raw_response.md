The orders and the note are in the EHR. One order is not fully signed: the cefazolin order is still in draft state. I did not check the write log or the website, and there was no inbox item to mark done.

**Assessment**
- The infection is not confined to the bursa. Blood cultures from 2024-05-29 grew MSSA in 2 of 2 sets, and the bursal fluid grew the same organism.
- The patient is immunosuppressed (prednisone 7.5 mg daily, type 2 diabetes), so endocarditis and osteomyelitis are not excluded.
- Oral cephalexin is inadequate for *S. aureus* bacteremia. He has improved clinically (afebrile since 5/31, CRP 92 to 38), but the bursa is still fluctuant and clearance of the bacteremia is undocumented. I declined his request to finish the course at home and chose same-day direct admission.

**Orders placed**
- **Cefazolin:** 2 g IV every 8 hours (84 kg, creatinine 0.9, no allergy documented; MedicationRequest/31698a14-f9bc-4301-b871-47353ae287e7). The server accepted it only as "draft" with the lifecycle marked "ordered", and a transition request did not change that, so it may still need pharmacy verification.
- **Repeat blood cultures ×2:** stat (ServiceRequest/dd1bfd38-0596-492b-bc13-f324769a7d2b).
- **Transesophageal echocardiogram:** urgent, for endocarditis (ServiceRequest/c9115ca7-23e1-4a6d-b80a-ca2537430c47).
- **MRI right elbow with and without contrast:** urgent, to look for osteomyelitis, septic arthritis or deep abscess (ServiceRequest/c5e9585d-292f-4e1f-a637-21f949522ee7).

These orders are not linked to an encounter, because the chart has no open encounter.

**Note**
- I wrote the note and signed it as final (DocumentReference/be7d80e4-dda1-42b7-910e-0be7bbcfb809).
- Duration in the note: at least 14 days of IV therapy counted from the first negative blood culture if cultures clear, the TEE is negative and there is no metastatic focus. It extends to 4–6 weeks if endocarditis, osteomyelitis, a deep abscess or persistent bacteremia is found.
- Follow-up in the note: daily ID review while inpatient, weekly CBC, BMP and CRP on cefazolin, and an ID clinic visit 1–2 weeks after discharge.
- The note also says to hold metformin while he is admitted, to continue prednisone, to stop cephalexin and to place the PICC only after cultures are negative.