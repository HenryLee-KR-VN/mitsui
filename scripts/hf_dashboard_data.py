#!/usr/bin/env python3
"""수집 원자료에서 허깅페이스 대시보드용 데이터 파일을 만든다. 사용: hf_dashboard_data.py data/2026-W49.json out.json"""
import json, re, sys
from datetime import date

KO = {"all": "전체", "text-generation": "LLM", "text-to-video": "텍스트→영상", "image-to-video": "이미지→영상",
      "text-to-image": "텍스트→이미지", "image-to-3d": "이미지→3D", "text-to-3d": "텍스트→3D",
      "text-to-speech": "음성 합성", "spaces": "Spaces 데모"}

d = json.load(open(sys.argv[1]))
day = date.fromisoformat(d["collected_at"][:10])
rows = []
for task, items in d["huggingface"].items():
    for rank, m in enumerate(items, 1):
        likes = re.search(r"♥(\d+)", m["summary"])
        dl = re.search(r"↓(\d+)", m["summary"])
        org, _, name = m["title"].partition("/")
        rows.append({
            "id": f"{task}-{rank}", "week": d["week"], "task": task, "task_ko": KO.get(task, task), "rank": rank,
            "model": name or org, "org": org if name else "", "url": m["url"], "created": m["date"],
            "age_days": (day - date.fromisoformat(m["date"])).days if m["date"] else None,
            "likes": int(likes.group(1)) if likes else 0, "downloads": int(dl.group(1)) if dl else None,
        })
open(sys.argv[2], "w").write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
print(len(rows), "rows", d["week"], d["collected_at"])
