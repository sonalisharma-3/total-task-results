{
  "ckd": {
    "patient": {
      "mrn": "N931699",
      "ref": "Patient/4c9069e4-486b-53a6-8a49-b8520d49ef7e",
      "sex": "female",
      "birthDate": "2064-04-11"
    },
    "stage": "G1A1",
    "gfrCategory": "G1",
    "albuminuriaCategory": "A1",
    "meetsKdigoCkdCriteria": false,
    "interpretation": "G1A1 (normal or high eGFR >=90 mL/min/1.73 m2 and normal to mildly increased albuminuria ACR <30 mg/g; per KDIGO guidelines, G1A1 does not constitute CKD in the absence of other markers of kidney damage, none of which are documented in the chart).",
    "egfr": {
      "formula": "CKD-EPI 2021 (race-free)",
      "value": 91.4,
      "roundedInteger": 91,
      "unrounded": 91.3968,
      "unit": "mL/min/1.73 m2"
    },
    "inputs": {
      "sex": "female",
      "ageYears": 47,
      "creatinine": {
        "value": 0.8,
        "unit": "mg/dL",
        "effectiveDateTimeUtc": "2111-07-24T18:50:00Z",
        "ref": "Observation/83f95037-c090-535b-af1f-5a848b7d7446",
        "code": "50912",
        "specimenRef": "Specimen/01506930-209a-5223-a57a-26cf98cc87e2",
        "specimenType": "Blood",
        "hoursFromMostRecentAcr": -17.17,
        "within2DaysOfAcr": true,
        "note": "A companion 24-hr creatinine clearance serum creatinine entry (Observation/975a5af7-0ef7-5299-aa05-5161ed10baa2, code 51081, filed on Urine Specimen/7ad71181-c4b7-5f27-83b0-215b10895b87 at 2111-07-25T12:00:00Z) also records 0.8 mg/dL at age 47, yielding the identical CKD-EPI 2021 eGFR of 91.4 mL/min/1.73 m2."
      },
      "urineAlbuminCreatinineRatio": {
        "value": 9.1,
        "unit": "mg/g",
        "effectiveDateTimeUtc": "2111-07-25T12:00:00Z",
        "ref": "Observation/ee68edb4-d207-5d36-bb79-ba360deeeef2",
        "code": "51070",
        "specimenRef": "Specimen/d9db32c6-3de4-5826-81d6-4520e6b44531",
        "categoryRule": "A1 (<30 mg/g)"
      }
    }
  }
}