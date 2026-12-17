```json
{
  "child_pugh": {
    "class": "C",
    "score": 11,
    "encounter": "Encounter/4c6a16c0-9bc3-5f7a-8783-0d7693efbcfc",
    "points": {
      "bilirubin": 3,
      "albumin": 2,
      "inr": 3,
      "ascites": 2,
      "encephalopathy": 1
    },
    "inputs": {
      "bilirubin": {
        "value": 20.9,
        "unit": "mg/dL",
        "effective_time_utc": "2115-10-11T07:31:00Z",
        "reference": "Observation/a4b1f91e-d378-532f-b881-61c37be03efd",
        "points": 3
      },
      "albumin": {
        "value": 3.1,
        "unit": "g/dL",
        "effective_time_utc": "2115-10-11T07:31:00Z",
        "reference": "Observation/152e349b-a062-51b5-8711-da191a658d00",
        "points": 2
      },
      "inr": {
        "value": 4.5,
        "unit": null,
        "effective_time_utc": "2115-10-11T07:31:00Z",
        "reference": "Observation/e92b929f-3a8a-5ab3-8c77-b1fc2cd3ff9f",
        "points": 3
      },
      "ascites": {
        "present_on_record": true,
        "code": "789.59",
        "stored_code": "78959",
        "system": "ICD-9-CM",
        "display": "Other ascites",
        "reference": "Condition/ce7f0b04-8d2c-5633-aec5-38d749a28229",
        "points": 2
      },
      "encephalopathy": {
        "present_on_record": false,
        "matching_codes": [],
        "points": 1
      }
    }
  }
}
```