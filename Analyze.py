import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Загрузка данных из JSON в DataFrame
with open("events.json", "r", encoding="utf-8") as f:
    raw = json.load(f)

df = pd.DataFrame(raw["events"])

# 2. Подсчёт частоты каждой сигнатуры
sig_counts = df["signature"].value_counts()
print("=== Распределение по сигнатурам ===")
print(sig_counts.to_string())
print()

# 3. Построение графика распределения типов событий
plt.figure(figsize=(12, 7))
sns.countplot(
    data=df,
    y="signature",
    order=sig_counts.index,   # сортировка по убыванию частоты
    palette="viridis"
)
plt.title("Распределение типов событий информационной безопасности", fontsize=14)
plt.xlabel("Количество событий", fontsize=12)
plt.ylabel("Signature", fontsize=12)
plt.tight_layout()
plt.show()