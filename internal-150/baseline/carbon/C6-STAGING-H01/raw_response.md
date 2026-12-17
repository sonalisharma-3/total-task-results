```json
{
  "child_pugh": {
    "class": "C",
    "score": 12,
    "bilirubin": 8.9,
    "bilirubin_points": 3,
    "albumin": 3.0,
    "albumin_points": 2,
    "inr": 2.9,
    "inr_points": 3,
    "ascites_points": 2,
    "encephalopathy_points": 2,
    "inputs": {
      "encounter": {
        "class": "ACUTE",
        "start": "2111-11-14T05:19:00Z",
        "end": "2111-11-15T23:21:00Z"
      },
      "bilirubin": {
        "value": 8.9,
        "unit": "mg/dL",
        "collected_at": "2111-11-15T08:21:00Z",
        "points": 3
      },
      "albumin": {
        "value": 3.0,
        "unit": "g/dL",
        "collected_at": "2111-11-15T08:21:00Z",
        "points": 2
      },
      "inr": {
        "value": 2.9,
        "collected_at": "2111-11-15T13:41:00Z",
        "points": 3
      },
      "ascites": {
        "on_record": true,
        "diagnosis_code": "789.59",
        "raw_code": "78959",
        "points": 2
      },
      "encephalopathy": {
        "on_record": true,
        "diagnosis_code": "572.2",
        "raw_code": "5722",
        "points": 2
      }
    }
  }
}
```