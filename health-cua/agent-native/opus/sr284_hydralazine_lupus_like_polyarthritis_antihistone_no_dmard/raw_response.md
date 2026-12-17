The most likely diagnosis is **hydralazine-induced lupus**. I've ordered an anti-histone antibody test, stopped hydralazine, and signed a consult note in the EHR. The write log shows all three saved.

**Why this diagnosis**
- **Exposure:** She is 74 and has taken hydralazine since 2021-08-16, now 50 mg three times daily (about 3 years).
- **Symptoms and exam:** 7 weeks of inflammatory arthritis in the MCPs and wrists, muscle aches, fatigue and low-grade fever. Pleuritic chest pain with a pleural rub, and a small left pleural effusion on chest X-ray.
- **Labs:** ANA 1:640 homogeneous, but dsDNA negative and C3/C4 normal. Urinalysis is clean, and there is no rash, mouth ulcers or other organ involvement. This pattern fits drug-induced lupus better than idiopathic SLE.
- **Other diagnoses considered:**
  - Late-onset SLE: less likely given the negative dsDNA and normal complements.
  - Rheumatoid arthritis: RF and anti-CCP are negative.
  - Hydralazine-associated ANCA vasculitis: no current sign of kidney or lung involvement.
  - Polymyalgia rheumatica, or arthritis from infection or cancer (she had cheek mucosa cancer in 2020): considered, not favored.

**What I entered**
1. **Anti-histone antibody, routine:** the order is active in the EHR (ServiceRequest/fffc9e1f…). The catalogue had no entry for this test, so it went in as a custom free-text lab order. There is no open visit, so it isn't linked to one.
2. **Hydralazine stopped:** the order is now marked discontinued, with the reason recorded (MedicationRequest/sr-284-med-0).
3. **Consult note:** signed as final (DocumentReference/b54eef69…). It covers the differential, the testing plan and management:
   - **No methotrexate or hydroxychloroquine now**, which answers her question about the methotrexate her sister takes. Drug-induced lupus usually clears within weeks to months of stopping the drug.
   - **Symptom relief:** acetaminophen; an NSAID only with caution, given her age, lisinopril and chlorthalidone. A short prednisone taper if symptoms are significant or last beyond 2–4 weeks.
   - **Blood pressure:** home monitoring. Her PCP and hypertension clinic should choose the replacement drug; spironolactone is suggested, with potassium and creatinine checks.
   - **Follow-up:** rheumatology in 4–6 weeks with ESR/CRP and a blood count. If she hasn't improved by 3 months, re-check for SLE.

**Still open**
- **No replacement blood-pressure drug was prescribed.** Her BP was 142/84 on four drugs, so it may rise now that hydralazine is stopped; she needs a quick handoff to the hypertension clinic.
- **Hydralazine is not yet on her allergy/intolerance list.** The note says to add it once the diagnosis is confirmed.
- **No inbox item was marked done.** I found no task for this patient to close.
- **The ordering provider is generic.** I asked for your practitioner ID (dr-margarethe-oduya-ross) on the order, but the preview showed only a generic "physician" as the requester.