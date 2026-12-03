# -*- coding: utf-8 -*-
"""경로·상수 정의."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PLAN_DIR = DATA / "plan_files"

MAIN_DB = DATA / "main_db.xlsx"       # 시트: 원료단가사용, 생산계획
BOM_XLSX = DATA / "bom_master.xlsx"   # 시트: BOM, 원료마스터
MAPPING_XLSX = DATA / "mapping.xlsx"  # 시트: 매핑표
MAP_EXCLUDE = "(제외)"  # 매핑표 표준명칭이 이 값이면 계획중량 집계에서 뺀다(중복 공정 등)

# 반제품(키블) 코드 → 표준제품명. 원료비 계산 시 하위 원료로 전개(explode).
KIBBLE_CODES = {
    "6000001": "그린파워딜라이트 키블",
    "6000002": "베리베리슈퍼러브 키블",
}

# 배합비(BOM) 버전 — 최초 버전의 적용시작월(그 이전 달은 이 배합을 사용)
BOM_BASE_YM = "2000-01"

# 검증 임계값
BOM_SUM_TOL = 0.5      # 배합률 합계 100±0.5% 정상
BOM_DIFF_TOL = 0.001   # 배합률 변동 인식 하한(%p). 이하는 반올림 오차로 간주
PRICE_SPIKE_PCT = 15.0 # 단가 전월대비 ±15% 초과 시 감시 플래그
