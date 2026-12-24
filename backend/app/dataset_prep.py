"""
Construction-specific dataset preparation for Hugging Face Transformer fine-tuning & evaluation.
Processes raw Tamil/English site supervisor notes into structured JSONL pairs.
"""

import json
from pathlib import Path
from typing import List, Dict, Any

SAMPLE_CONSTRUCTION_RECORDS: List[Dict[str, Any]] = [
    {
        "input": "முதல் தளத்தில் செங்கல் வேலை 55% முடிந்தது. சிமெண்ட் பற்றாக்குறை உள்ளது.",
        "target": {
            "activitySuggestion": "Brickwork / Masonry",
            "reportedPct": 55,
            "materialIssue": "Shortage reported: சிமெண்ட்",
            "blocker": "Waiting on additional material (சிமெண்ட்)",
            "missingInformation": ["labour_count"],
        },
    },
    {
        "input": "Today first floor brick work completed around 40%. Cement bags insufficient. Waiting for additional material.",
        "target": {
            "activitySuggestion": "Brickwork / Masonry",
            "reportedPct": 40,
            "materialIssue": "Shortage reported: cement",
            "blocker": "Waiting on additional material (cement)",
            "missingInformation": ["labour_count"],
        },
    },
    {
        "input": "Completed living room vitrified tile laying 50% with 8 masons. Waiting for 100 boxes.",
        "target": {
            "activitySuggestion": "Flooring / Tiling",
            "reportedPct": 50,
            "materialIssue": None,
            "blocker": "Waiting on additional material",
            "missingInformation": [],
        },
    },
]


def export_jsonl(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        for row in SAMPLE_CONSTRUCTION_RECORDS:
            record = {
                "prompt": f"Extract structured construction progress JSON from note: {row['input']}",
                "completion": json.dumps(row["target"], ensure_ascii=False),
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return output_path


if __name__ == "__main__":
    out = export_jsonl(Path(__file__).resolve().parent.parent / "data" / "construction_dataset.jsonl")
    print(f"Exported construction dataset to {out}")
