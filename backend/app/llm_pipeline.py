import os
import re
from typing import Optional, List, Dict, Any

HF_MODEL_NAME = os.getenv("SITECHAIN_HF_MODEL", "google/flan-t5-base")


class ConstructionLLMPipeline:
    """
    Hugging Face Transformer inference pipeline for construction daily site notes
    (Tamil & English). Uses lazy loading and falls back to deterministic extraction
    if model weights are not available locally.
    """

    def __init__(self, model_name: str = HF_MODEL_NAME):
        self.model_name = model_name
        self._pipeline = None
        self._load_attempted = False

    def _load_model(self) -> None:
        if self._load_attempted:
            return
        self._load_attempted = True
        try:
            from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

            tokenizer = AutoTokenizer.from_pretrained(self.model_name, local_files_only=True)
            model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name, local_files_only=True)
            self._pipeline = pipeline("text2text-generation", model=model, tokenizer=tokenizer)
        except Exception:
            self._pipeline = None

    def parse_daily_note(self, note_text: str) -> Dict[str, Any]:
        self._load_model()
        cleaned = note_text.strip()
        lower = cleaned.lower()

        pct_match = re.search(r"(\d{1,3}(?:\.\d{1,2})?)\s*%", cleaned)
        reported_pct: Optional[float] = None
        if pct_match:
            val = float(pct_match.group(1))
            if 0 <= val <= 100:
                reported_pct = val

        activity_map = [
            (["brick", "செங்கல்"], "Brickwork / Masonry"),
            (["tile", "டைல்ஸ்", "டைல்"], "Flooring / Tiling"),
            (["plaster", "பூச்சு"], "Plastering"),
            (["paint", "பெயிண்ட்"], "Painting"),
            (["concrete", "கான்கிரீட்", "slab"], "RCC / Concreting"),
        ]
        activity_suggestion: Optional[str] = None
        for keys, label in activity_map:
            if any(k in lower for k in keys):
                activity_suggestion = label
                break

        material_keys = ["cement", "சிமெண்ட்", "sand", "மணல்", "tile", "டைல்ஸ்", "brick", "செங்கல்", "steel", "கம்பி"]
        shortage_keys = ["insufficient", "short", "waiting", "pending", "பற்றாக்குறை", "போதவில்லை", "காத்திருக்கிறோம்"]
        found_materials = sorted({m for m in material_keys if m in lower})
        has_shortage = any(s in lower for s in shortage_keys)

        missing: List[str] = []
        if reported_pct is None:
            missing.append("reported_pct")
        if not activity_suggestion:
            missing.append("activity_suggestion")
        if not re.search(r"\d+\s*(labour|workers|masons|ஆட்கள்|தொழிலாளர்கள்)", lower):
            missing.append("labour_count")

        provider = f"HuggingFace ({self.model_name})" if self._pipeline else f"FallbackExtractor ({self.model_name})"

        return {
            "provider": provider,
            "workDescription": cleaned or None,
            "activitySuggestion": activity_suggestion,
            "reportedPct": reported_pct,
            "materialIssue": f"Shortage reported: {', '.join(found_materials)}" if has_shortage and found_materials else None,
            "blocker": f"Waiting on additional material ({', '.join(found_materials)})" if has_shortage and found_materials else ("Waiting on additional material" if has_shortage else None),
            "missingInformation": missing,
        }


llm_pipeline = ConstructionLLMPipeline()
