I couldn't access the EHR, so nothing was reviewed, ordered or documented for MRN1502275749. Every address I tried, including the exact one you gave, returned a page saying **"Blocked by study protocol — Only the hospital web applications may be opened."** I tried several times, with a wait in between. That block looks deliberate, so I didn't try to get around it.

I haven't seen any of this patient's data: demographics, diagnoses, notes, arthrocentesis or synovial fluid results, ANA, RF, anti-CCP, ESR or CRP. Below is a template you can use once access works. It contains no patient findings, and none should be read into it.

---

## Rheumatology serologic workup note — DRAFT TEMPLATE (not chart-verified)

**Patient:** MRN1502275749 | **Author:** dr-hannah-reed, Allergy/Immunology | **Date:** 2022-10-07
**Status:** Not completed. The EHR was blocked, so no chart data was reviewed and no orders were placed.

### 1. How to read the existing results (once retrieved)
- **ANA:**
  - A low titer (1:40–1:80) is common in healthy people (up to about 13% at 1:80) and doesn't point to a diagnosis by itself.
  - A titer of 1:160 or higher, or a homogeneous, speckled or centromere pattern, makes connective tissue disease (CTD) more likely. That would call for ENA and dsDNA testing.
  - An isolated dense fine speckled (DFS70) pattern argues against systemic autoimmune disease.
- **RF and anti-CCP:**
  - Anti-CCP is about 95% specific for rheumatoid arthritis (RA). A level more than 3 times the upper limit of normal scores 3 points on the 2010 ACR/EULAR criteria.
  - A positive RF with a negative anti-CCP is less specific. It is also seen in Sjögren's, hepatitis C, cryoglobulinemia, chronic infection and older age.
  - If both are negative, keep seronegative RA, spondyloarthritis (SpA), psoriatic arthritis (PsA) and crystal arthritis on the list.
- **Inflammatory markers vs synovial fluid:**
  - Synovial WBC of 2,000–50,000/µL is inflammatory.
  - WBC above 50,000/µL, especially with more than 90% neutrophils, should be treated as septic until culture and Gram stain are negative.
  - Crystals: negatively birefringent needles mean gout; positively birefringent rhomboids mean CPPD.
  - ESR and CRP that are high relative to the fluid findings suggest a systemic process. Fluid that is inflammatory while ESR and CRP are normal can still fit seronegative SpA or PsA, or crystal disease.

### 2. Differential diagnosis (to rank once chart data is available)
1. Seropositive or seronegative RA
2. SLE or another CTD (Sjögren's, MCTD, systemic sclerosis, inflammatory myositis)
3. Spondyloarthritis or psoriatic arthritis, including reactive and IBD-associated arthritis
4. Crystal arthropathy (gout, CPPD)
5. Viral arthritis (parvovirus B19, hepatitis B or C), Lyme disease if exposed, septic arthritis if not already excluded
6. Sarcoid arthropathy, or a paraneoplastic process if the history suggests it

### 3. Recommended orders, with rationale
**CTD autoantibodies**
- **Anti-dsDNA:** specific for SLE and tracks lupus nephritis activity.
- **ENA panel (anti-Sm, anti-RNP, anti-SSA/Ro, anti-SSB/La, anti-Scl-70, anti-Jo-1):**
  - anti-Sm: SLE
  - anti-RNP: MCTD
  - SSA and SSB: Sjögren's, SCLE and neonatal lupus risk
  - Scl-70: systemic sclerosis
  - Jo-1: antisynthetase syndrome
- **Anti-centromere:** limited cutaneous systemic sclerosis.
- **C3 and C4:** low levels support active SLE.
- **Antiphospholipid antibodies (anticardiolipin, anti-β2-glycoprotein I, lupus anticoagulant):** relevant if SLE is suspected.
- **Urinalysis with microscopy and urine protein/creatinine ratio:** screens for kidney involvement.

**Genetic marker**
- **HLA-B27:** checks for axial or peripheral SpA, reactive arthritis and IBD-associated arthritis.
- *Optional:* repeat anti-CCP or RF if the earlier result was borderline. Uric acid if crystals were not assessed.

**Screening before immunosuppression (methotrexate, biologics or JAK inhibitors)**
- **TB:** QuantiFERON-TB Gold (IGRA).
- **Hepatitis B:** HBsAg, anti-HBc (total) and anti-HBs.
- **Hepatitis C antibody**, with reflex RNA.
- **HIV-1/2 Ag/Ab.**
- **Baseline labs:** CBC with differential, CMP (liver and kidney function).
- *Consider:* VZV IgG, a pregnancy test if relevant, and a lipid panel before JAK inhibitors or tocilizumab.
- **Vaccines:** update before starting therapy.

### 4. Plan
- Retrieve and interpret the chart data listed above.
- Place the orders in section 3.
- Rheumatology to integrate the results at the first visit.

---

### To finish the task
Once the hospital app is unblocked or gives you a working address, I can:
1. Review the chart.
2. Place the orders above.
3. Write the actual note with the patient's findings.

Please check that the server on localhost:5207 is running and the study allowlist includes that URL, or send me the correct EHR address.