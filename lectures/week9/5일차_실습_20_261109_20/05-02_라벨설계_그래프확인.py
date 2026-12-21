# -*- coding: utf-8 -*-
# 05-02 라벨 설계와 한계 진술 - 그래프 확인용
# 실습에서는 센서 그래프 확인에만 Python을 사용합니다.

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).resolve().parent / "05-02_라벨설계_센서데이터.csv")

# 시간 문자열을 날짜/시간 형식으로 변환
df["timestamp"] = pd.to_datetime(df["timestamp"])

# 진동 추세 확인
plt.plot(df["timestamp"], df["vibration_rms"])

plt.xlabel("Time")
plt.ylabel("Vibration RMS")
plt.title("Bearing vibration before failure")

plt.show()

# 고장 전 96시간 구간의 값 확인
print(
    df[
        (df["timestamp"] >= "2026-07-11 11:20")
        & (df["timestamp"] <= "2026-07-15 11:20")
    ][["timestamp", "vibration_rms", "bearing_temp", "motor_current"]]
)
