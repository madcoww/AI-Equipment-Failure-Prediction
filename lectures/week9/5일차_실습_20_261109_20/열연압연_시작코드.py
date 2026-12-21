# -*- coding: utf-8 -*-
# 최종 종합실습 - 열연 압연 라인
# 그래프를 확인하는 최소 코드입니다.

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
df = pd.read_csv(BASE / "열연압연_운전데이터.csv")
정비 = pd.read_csv(BASE / "열연압연_정비이력.csv")

print(df.head())
print()
print(정비)

# 그래프 1 - 롤 갭 보정량
plt.figure(figsize=(10, 5))
plt.plot(df["day"], df["roll_gap_corr_mm"])
plt.xlabel("Day")
plt.ylabel("Roll gap correction (mm)")
plt.title("Roll gap correction over time")

# 그래프 2 - 두께 편차
plt.figure(figsize=(10, 5))
plt.plot(df["day"], df["thickness_dev_mm"])
plt.axhline(
    y=0.09,
    color="red",
    linestyle="--",
    label="Quality limit 0.09 mm"
)
plt.xlabel("Day")
plt.ylabel("Thickness deviation (mm)")
plt.title("Thickness deviation over time")
plt.legend()

# 서로 다른 창으로 한 번에 표시
plt.show()
