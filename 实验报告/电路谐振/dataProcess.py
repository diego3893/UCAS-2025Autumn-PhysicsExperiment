import matplotlib.pyplot as plt
import numpy as np

# 从表格提取数据
f = np.array([1.88, 2.00, 2.08, 2.15, 2.19, 2.22, 2.24, 2.25, 2.26, 2.275, 2.30, 2.36, 2.43, 2.62, 3.18])  # 频率/kHz
phi = np.array([-78.69, -72.81, -62.04, -48.44, -38.50, -21.99, -8.388, -4.648, 4.077, 10.05, 22.99, 45.31, 57.33, 72.13, 82.45])  # 相位/°
I_max = np.array([17.5, 23.6, 32.2, 43.5, 48.5, 50.7, 51.6, 52.0, 52.0, 51.9, 49.6, 44.6, 35.8, 19.0, 9.23])  # 最大电流/mA

# 创建画布（2个子图，上下排列）
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 10), dpi=100)

# 绘制f-φ曲线（子图1）
ax1.plot(f, phi, marker='o', linestyle='-', color='b', markersize=4)
ax1.set_xlabel('f / kHz', fontsize=10)
ax1.set_ylabel('φ / °', fontsize=10)
ax1.grid(alpha=0.3)

# 绘制f-I曲线（子图2）
ax2.plot(f, I_max, marker='s', linestyle='-', color='r', markersize=4)
ax2.set_xlabel('f / kHz', fontsize=10)
ax2.set_ylabel('Imax / mA', fontsize=10)
ax2.grid(alpha=0.3)

# 调整布局并保存图片
plt.tight_layout()
plt.savefig('RLC_f_phi_I_curve.png', bbox_inches='tight')
plt.close()