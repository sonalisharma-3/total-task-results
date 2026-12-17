I've switched this patient's clot prevention from aspirin to apixaban 2.5 mg twice daily, stopped the aspirin, and signed my note. The audit log confirms all three changes. The apixaban order is placed but sits as a draft waiting for pharmacist verification, which is this EHR's normal step after a physician orders a drug.

**The key finding:** the 2024-05-30 treatment-plan note says he has "no personal history of VTE," and that is wrong. A scanned outside discharge summary from Cape Ann Regional (2019-10-04) records a DVT in the right popliteal and posterior tibial veins. It happened 12 days after a right knee replacement and was treated with rivaroxaban for 3 months.

**Risk score (IMPEDE VTE, a myeloma-specific model)**

| Factor | Points |
|---|---|
| Lenalidomide | +4 |
| BMI 34.0 (104 kg, 175 cm) | +1 |
| Dexamethasone 40 mg weekly (160 mg per cycle, low-dose band) | +2 |
| Prior DVT | +5 |
| No fracture, ESA, doxorubicin, central line, or Asian ethnicity | 0 |
| **Total** | **12 (high risk, cutoff ≥8)** |

Even counting aspirin as prophylaxis (−3), the score is 9 and still high risk. Under the IMWG approach he has at least two risk factors, which calls for an anticoagulant (LMWH or a DOAC) rather than aspirin. So aspirin 81 mg is not enough.

**Orders and alerts**
- **Apixaban 2.5 mg by mouth twice daily**, starting cycle 1 day 1 and continuing while he takes lenalidomide. It suits him: estimated creatinine clearance is about 101 mL/min, he weighs under 120 kg, and platelets are 188. Enoxaparin 40 mg SC daily is the fallback if apixaban isn't tolerated or covered.
- **Aspirin 81 mg stopped.** He has no other reason to take it, and combining it with apixaban would only add bleeding risk.
- **Alerts:** the order raised no allergy or interaction alert, and none of his other medicines is a strong apixaban interactor, so I went ahead. His allergies have never been recorded, which is not the same as "no known allergies," so someone needs to confirm them with him.

**Note:** the signed note covers the risk-factor arithmetic, the reasons for the drug choice, and monitoring. Monitoring means CBC and kidney function at the 2-week visit and each cycle, holding apixaban if platelets drop below 50 or he bleeds, and reassessing when daratumumab is added.

**Still open:**
- The note says to add the 2019 DVT to the problem list, but I haven't done that.
- The pharmacist still has to verify the apixaban order and lift the hold on lenalidomide dispensing.
- The EHR inbox showed no items, so there was nothing to mark done.