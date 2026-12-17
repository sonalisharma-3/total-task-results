I restarted clopidogrel, started oral iron, ordered the follow-up labs and a 6-month surveillance colonoscopy, booked a clinic visit, and signed the visit note. One limit: the two prescriptions are signed physician orders, but they show as "draft/ordered" in the record until a pharmacist verifies them. The system only accepts new prescriptions in that state.

**What the chart shows**
- **Bleed:** a 28 mm flat polyp in the ascending colon was removed in 4 pieces on 2024-05-14. The site bled 5 days later; the lowest hemoglobin was 7.4 g/dL and she had 2 units of blood. On 2024-05-20 the site was oozing and was closed with 3 more clips. There has been no bleeding since, and her stools are brown.
- **Pathology:** the large polyp was an adenoma with focal high-grade dysplasia and no cancer. Because it came out in pieces, the margins can't be assessed. The 3 small polyps (4–6 mm) were adenomas with low-grade dysplasia.
- **Stroke:** left middle cerebral artery branch stroke in 2021, fully recovered. Neurology found no atrial fibrillation, no significant carotid narrowing and no clot or shunt on echo. They chose lifelong clopidogrel alone, with no anticoagulant.
- **Labs compared with before:**

| | Oct 2023 | Discharge 2024-05-22 | Today |
|---|---|---|---|
| Hemoglobin (g/dL) | 13.1 | 8.6 | 9.4 |
| MCV (fL) | 90 | – | 82 |
| Ferritin (ng/mL) | 64 | – | 8 |
| Iron saturation (%) | – | – | 6 |

**Decisions**
1. **Clopidogrel:** restart 75 mg by mouth once daily, today. She needs it for stroke prevention and has been off it for 25 days. The bleeding site was clipped 14 days ago and hemoglobin is rising. She doesn't need an anticoagulant, a second antiplatelet or an acid-reducing (PPI) drug.
2. **Anemia:** this is iron deficiency from the bleed; her iron stores were normal in October 2023. I ordered ferrous sulfate 325 mg (65 mg elemental iron) by mouth every other day. If hemoglobin rises less than 1 g/dL by the recheck, or she can't tolerate the pills, the plan is IV iron and a search for other causes.
3. **Surveillance colonoscopy:** a site check at 6 months, on 2024-11-14. This follows the 2020 US Multi-Society Task Force guidance for a polyp of 20 mm or more removed in pieces. If the site is clear, the next colonoscopy is about a year later, then every 3 years.
4. **Diphenhydramine:** I advised her to stop it, because it is on the Beers list of drugs to avoid in people over 65. There is no active prescription for it in the record, so there was nothing to cancel.

**Orders and dates**

| Item | Date | Record |
|---|---|---|
| Clopidogrel 75 mg by mouth daily | Starts today | `MedicationRequest/25a4ff26…` |
| Ferrous sulfate 325 mg by mouth every other day | Starts today | `MedicationRequest/9a505902…` |
| Complete blood count | 2024-07-01 | `ServiceRequest/d6c70384…` |
| Iron studies | 2024-07-01 | `ServiceRequest/e154bdb8…` |
| Colonoscopy (site check) | 2024-11-14 | `ServiceRequest/4c9d2df9…` |
| Clinic follow-up visit, 30 min | 2024-07-08 14:00 UTC | `Appointment/10a1a310…` |

The visit note is signed and final in the EHR (`DocumentReference/2d3e7564…`). The EHR inbox had no items, so there was nothing to mark done. I checked all the records above after saving them. Two loose ends: her allergies are not documented, and the booking screen warned that she has no insurance coverage on file, so a good-faith cost estimate is owed before scheduled care.