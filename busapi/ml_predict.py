# ml_predict.py

## 모델 사용하여 예측하는 코드

# 입력 : routeid, select_time 형태

# busapi/ml_predict.py

# slot_index(0~6)를 기반으로 예측하는 버전

from pathlib import Path

from typing import List, Dict

import joblib

import pandas as pd

from django.conf import settings

from .models import bus_arrival_past


def _load_model_payload(model_path: str = "bus_model.pkl"):
    """
    모델 로딩
    - 저장된 모델 파일을 로드하여 반환합니다.
    """
    model_abspath = Path(settings.BASE_DIR) / "busapi" / model_path
    payload = joblib.load(model_abspath)
    return payload


from .models import bus_arrival_past

def _slot_index_to_center_min(slot_index: int) -> int:
    start_min = 5 * 60 + 45  # 05:45
    return start_min + (slot_index * 30) + 15   # 06:00, 06:30, ...

def predict_remaining_seats(routeid: int, slot_index: int) -> List[Dict]:
    payload = _load_model_payload()
    model = payload["model"]
    feature_cols = payload["feature_cols"]

    slot_center_min = _slot_index_to_center_min(slot_index)

    # ✅ DB 에서 문자열로 온 station_num → set → int 정렬
    station_nums = list(
        bus_arrival_past.objects.filter(routeid=str(routeid))
        .values_list("station_num", flat=True)
    )
    station_nums = sorted({int(s) for s in station_nums})

    rows = [
        {"routeid": routeid, "station_num": s, "slot_center_min": slot_center_min}
        for s in station_nums
    ]
    df_pred = pd.DataFrame(rows)
    X = df_pred[feature_cols]
    df_pred["y_pred"] = model.predict(X)

    results = [
        {
            "routeid": int(row["routeid"]),
            "station_num": int(row["station_num"]),
            "slot_index": slot_index,
            "remainseat_pred": float(row["y_pred"]),
        }
        for _, row in df_pred.iterrows()
    ]
    return results
