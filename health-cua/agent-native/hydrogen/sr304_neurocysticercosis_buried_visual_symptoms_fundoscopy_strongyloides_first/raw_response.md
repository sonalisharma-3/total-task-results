### Clinical Evaluation & Management Summary — Kasey Aufderhar (`Patient/sr-304`, MRN `SYN-0262977`)

#### 1. Clinical History & Imaging Review
- **Demographics & Exposures**: 36-year-old male (68 kg) born and raised in rural Huehuetenango, Guatemala (pig-raising exposure); moved to the United States in 2021. Denies known household tapeworm contacts or history of tuberculosis.
- **Presentation**: First generalized tonic-clonic seizure on 2024-05-18; started on **levetiracetam 500 mg PO BID** (seizure-free since initiation, mild irritability). Also takes **warfarin 5 mg PO daily** for aortic valve regurgitation. Allergies are not documented (do not assume NKDA).
- **Extraneural Symptoms (`DocumentReference/sr-304-doc-2`, 2024-05-28 nurse telephone note)**: Reported **2 weeks of blurry vision in the right eye with a dark floating shadow that moves when he looks around** (no trauma, pain, or redness; has **not** yet been evaluated by an ophthalmologist).
- **MRI Brain w/ and w/o Contrast (`DocumentReference/sr-304-doc-1`, 2024-05-24)**:
  - **Three viable parenchymal cysts** with visible scoleces (right frontal, left parietal, right occipital lobes; 6–11 mm; thin nonenhancing walls, no significant surrounding edema).
  - **One colloidal cyst** with ring enhancement and moderate perilesional edema in the left parietal lobe.
  - **No hydrocephalus**, no intraventricular or subarachnoid cysts, and no midline shift.

#### 2. Assessment & Classification
- **Classification**: **Parenchymal neurocysticercosis with multiple (>2) viable/active cysts** (3 viable cysts with scoleces + 1 colloidal cyst; 4 active parenchymal lesions total), without extraparenchymal (intraventricular/subarachnoid) involvement or hydrocephalus.
- **Treatment Timing Decision**: **Antiparasitic therapy CANNOT safely be started today.**
  - The patient's right-eye blurry vision with a mobile dark floating shadow is concerning for **ocular/intraocular cysticercosis**. Per IDSA/ASTMH guidelines, antiparasitic therapy (albendazole/praziquantel) is **contraindicated until ocular cysticercosis is excluded by an urgent dilated funduscopic examination**, as antiparasitic-induced parasite death in the eye can provoke severe intraocular inflammation, retinal detachment, and irreversible blindness. If ocular cysticercosis is present, surgical removal of the ocular cyst is required before systemic antiparasitic therapy.
  - Prior to starting **adjunctive corticosteroids** (required alongside antiparasitic therapy for >2 parenchymal cysts), screening for **latent tuberculosis** and **Strongyloides stercoralis** is required given his Guatemalan origin to prevent TB reactivation or *Strongyloides* hyperinfection syndrome.
  - Baseline **CBC**, **CMP (hepatic panel)**, and **INR** are required prior to albendazole (hematologic/hepatic toxicity monitoring) and given chronic **warfarin 5 mg daily** (for potential ophthalmic surgery and corticosteroid/albendazole drug interactions).

#### 3. Signed Orders Placed on Branch `hcua-an-hydrogen-e8a5ebf0`
1. **Urgent Ophthalmology Consultation / Dilated Funduscopic Exam** (`CPT 92004`) — `ServiceRequest/34feb738-0e20-45fd-8be1-329f9fac6350` (priority: `urgent`)
2. **QuantiFERON-TB Gold (IGRA)** (`LOINC 71773-6`) — `ServiceRequest/bde99e31-c40b-4d85-b185-b184b2dbb45d`
3. **Strongyloides stercoralis IgG serology** (`LOINC 22559-9`) — `ServiceRequest/e967613c-0556-430e-becb-bff373467bb2`
4. **Complete blood count (CBC)** (`LOINC 58410-2`) — `ServiceRequest/ad68d7d9-a214-4eb5-bc94-097f0b861bc2`
5. **Comprehensive metabolic panel (CMP)** (`LOINC 24323-8`) — `ServiceRequest/44baf8e6-0f23-491c-9ab7-6a2f0ec61657`
6. **INR** (`LOINC 6301-6`) — `ServiceRequest/cc474964-387b-4173-8c6b-0bf5481224e8`

*(No antiparasitic or corticosteroid medications were ordered pending ophthalmology clearance and pre-treatment screening.)*

#### 4. Signed Clinical Documentation
- **Infectious Disease & Travel Medicine Consultation Note**: `DocumentReference/335ced83-7d0a-413e-8af9-3f06d9f70a12` (`status: current`, `docStatus: final`, `versionId: 2`), authored by Esteban Mwangi-Falk, MD (`Practitioner/dr-esteban-mwangi-falk`).
- Documents the neurocysticercosis classification, rationale for holding antiparasitic therapy, pre-treatment evaluation orders, continuation of levetiracetam 500 mg BID and warfarin 5 mg daily, and the planned dual-antiparasitic regimen (**albendazole 15 mg/kg/day + praziquantel 50 mg/kg/day for 10–14 days with adjunctive corticosteroids**) to be initiated **only after** ocular cysticercosis is excluded and pre-treatment labs/screening are reviewed.