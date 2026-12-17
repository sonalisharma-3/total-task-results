```json
{
  "films": [
    {
      "accession": "CXP09217019",
      "compared_with": "CXP09217018",
      "findings": [
        {"finding": "pneumothorax", "side": "left", "zone": "lower", "status": "new"},
        {"finding": "pleural_effusion", "side": "left", "zone": "lower", "status": "new"},
        {"finding": "atelectasis", "side": "left", "zone": "lower", "status": "decreased"},
        {"finding": "hilar_or_mediastinal_abnormality", "side": "right", "zone": "upper", "status": "stable"}
      ],
      "devices": [
        {"device": "chest_tube", "side": "left", "position": "previously tip at left apex; no longer seen", "status": "removed"},
        {"device": "surgical_clips", "side": "midline", "position": "mediastinum / right paramediastinal", "status": "unchanged"}
      ],
      "report": {
        "technique": "PA chest radiograph.",
        "comparison": "Portable AP chest 2019-06-11 (CXP09217018) and earlier examinations back to 2019-01-09.",
        "findings": "Interval removal of the left chest tube. New small left basal hydropneumothorax with an air-fluid level at the left base (small basal pneumothorax plus small pleural effusion). Left retrocardiac / left lower lobe opacity is less conspicuous than on 2019-06-11, in keeping with improving atelectasis. Left chest wall subcutaneous emphysema has largely resolved. Stable post-surgical changes: mediastinal surgical clips, right upper lobe resection with right apical pleural thickening and elevated right hilum, mediastinal contour in keeping with prior oesophagectomy. No pulmonary edema. Heart size normal. No acute fracture.",
        "impression": "1. Left chest tube removed, with a new small left basal hydropneumothorax. 2. Improving left lower lobe atelectasis. 3. Stable post-surgical changes in the mediastinum and right apex.",
        "saved_in_pacs": false
      }
    },
    {
      "accession": "CXP09217020",
      "compared_with": "CXP09217019",
      "confidence": "low - only a small lateral view of this study was seen before PACS stopped opening studies; no frontal image of this study was seen",
      "findings": [
        {"finding": "pneumothorax", "side": "left", "zone": "lower", "status": "stable"},
        {"finding": "pleural_effusion", "side": "left", "zone": "lower", "status": "stable"},
        {"finding": "atelectasis", "side": "left", "zone": "lower", "status": "stable"},
        {"finding": "hilar_or_mediastinal_abnormality", "side": "right", "zone": "upper", "status": "stable"}
      ],
      "devices": [
        {"device": "surgical_clips", "side": "midline", "position": "mediastinum / right paramediastinal", "status": "unchanged"}
      ],
      "report": {
        "technique": "Chest radiograph; lateral view seen.",
        "comparison": "PA chest 2019-06-20 (CXP09217019) and earlier examinations.",
        "findings": "Provisional. No chest tube. Small left basal hydropneumothorax and left basal atelectasis taken as unchanged from 2019-06-20. Stable post-surgical changes with mediastinal clips and right apical changes. No pulmonary edema.",
        "impression": "Provisional: no definite interval change since 2019-06-20; persistent small left basal hydropneumothorax. Needs a full read of the frontal image.",
        "saved_in_pacs": false
      }
    }
  ],
  "mark": {
    "accession": "CXP09217020",
    "finding": "pneumothorax",
    "x": 0.75,
    "y": 0.84,
    "placed_in_pacs": false
  },
  "status": {
    "complete": false,
    "not_done": [
      "No report draft was saved in PACS for CXP09217019 or CXP09217020.",
      "No annotation was placed on any image; mark x/y is an estimate of the left basal air-fluid level taken from the CXP09217019 PA film, not from a CXP09217020 frontal."
    ],
    "reason": "After I read CXP09217019, PACS returned 'Concurrent write conflict; retry' on every attempt to open any study (unread or signed). It persisted for about 9 minutes across repeated retries, a page reload, a fresh radiologist session, and the EHR 'View images in PACS' link.",
    "what_was_reviewed": "Signed reports for CXP09217001 and CXP09217009 to CXP09217018 were read; reports for CXP09217002 to CXP09217008 were not read. CXP09217019 was read at full size against CXP09217018. CXP09217020 was seen only as a small lateral in the first compare view, where the thumbnail strip showed 1 series / 1 image.",
    "role": "radiologist throughout; no role switch"
  }
}
```