import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import find_peaks
import matplotlib.pyplot as plt

# 1. 原始数据
vg2k = [0.0, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 23.5, 24.0, 27.0, 30.0, 33.0, 36.0, 39.0, 42.0, 45.0, 48.0, 51.0, 54.0, 55.8, 60.0, 63.0, 66.0, 68.5, 69.0, 72.0, 75.0, 78.0, 81.0, 84.0, 87.0, 90.0, 93.0, 96.0]
ip = [-0.013, -0.013, -0.013, -0.014, 0.011, 0.073, 0.150, 0.101, 0.053, 0.098, 0.322, 0.270, 0.034, 0.249, 0.481, 0.271, 0.062, 0.416, 0.604, 0.267, 0.074, 0.537, 0.704, 0.369, 0.197, 0.234, 0.599, 0.805, 0.558, 0.363, 0.653, 0.912, 0.794, 0.571, 0.755]

# 2. 数据转换与拟合
vg2k_arr = np.array(vg2k)
ip_arr = np.array(ip)
cs = CubicSpline(vg2k_arr, ip_arr)
x_fit = np.linspace(vg2k_arr.min(), vg2k_arr.max(), 1000)
y_fit = cs(x_fit)

# 3. 峰谷识别
peaks, _ = find_peaks(y_fit, height=0.1, distance=50)
valleys_all, _ = find_peaks(-y_fit, height=-np.inf, distance=30)  # 识别所有波谷

# 筛选20V之后的波谷（x_fit[valley] > 20）
valleys = [v for v in valleys_all if x_fit[v] > 20]

peak_coords = list(zip(np.round(x_fit[peaks], 3), np.round(y_fit[peaks], 3)))
for i, (x, y) in enumerate(peak_coords, 1):
    print(f"第{i}个波峰：({x}, {y})")

# 4. 提取并输出20V之后的波谷坐标（保留3位小数）
valley_coords = list(zip(np.round(x_fit[valleys], 3), np.round(y_fit[valleys], 3)))
print("20V之后拟合曲线中波谷的坐标（X=V_G2K/V, Y=I_P/μA）：")
for i, (x, y) in enumerate(valley_coords, 1):
    print(f"第{i}个波谷：({x}, {y})")

# 5. 绘图配置
plt.figure(figsize=(12, 6), dpi=300)
plt.plot(x_fit, y_fit, 'r-', linewidth=2)
plt.scatter(vg2k_arr, ip_arr, c='b', s=30)
plt.scatter(x_fit[peaks], y_fit[peaks], c='g', marker='*', s=100)
plt.scatter(x_fit[valleys], y_fit[valleys], c='m', marker='^', s=100)

plt.xlabel("$V_{G2K}$ (V)", fontsize=12)
plt.ylabel("$I_P$ ($\mu A$)", fontsize=12)
plt.title("$I_P-V_{G2K}$", fontsize=14)
plt.legend(fontsize=10)
plt.grid(linestyle='--', alpha=0.7)

# 6. 保存图像
plt.tight_layout()
plt.savefig("frank_hertz_curve.png")