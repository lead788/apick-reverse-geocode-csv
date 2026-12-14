#!/usr/bin/env python3
"""좌표 주소 변환기 — 경도,위도 목록을 지번·도로명 주소와 행정구역으로 바꿉니다. 현장 수집 좌표 정리에 씁니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
