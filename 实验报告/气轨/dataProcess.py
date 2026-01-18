import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# ---------------------- 1. 数据准备（从当前表格提取） ----------------------
delta_s = np.array([1, 3, 5, 10])  # 挡光片宽度Δs（单位：cm）
delta_t = np.array([18.64, 55.40, 91.64, 180.11])  # 时间Δt均值（单位：ms）
v = np.array([53.65, 54.15, 54.56, 55.52])  # 平均速度v（单位：cm/s）


# ---------------------- 2. 线性拟合 ----------------------
# 拟合v-Δt
slope_t, intercept_t, r_t, _, _ = linregress(delta_t, v)
fit_t = f'$v = {slope_t:.4f}\\Delta t + {intercept_t:.4f}$'  # 拟合函数式
r2_t = f'$R^2 = {r_t**2:.4f}$'  # 决定系数

# 拟合v-Δs
slope_s, intercept_s, r_s, _, _ = linregress(delta_s, v)
fit_s = f'$v = {slope_s:.4f}\\Delta s + {intercept_s:.4f}$'  # 拟合函数式
r2_s = f'$R^2 = {r_s**2:.4f}$'  # 决定系数


# ---------------------- 3. 绘图并保存 ----------------------
plt.figure(figsize=(14, 6), dpi=100)

# 子图1：v-Δt的拟合关系
plt.subplot(1, 2, 1)
plt.scatter(delta_t, v, color='darkblue', s=60)
# 绘制拟合线
t_fit = np.linspace(min(delta_t), max(delta_t), 100)
v_fit_t = slope_t * t_fit + intercept_t
plt.plot(t_fit, v_fit_t, color='crimson', linestyle='--', linewidth=2, label=fit_t)
# 图表标注
plt.xlabel('$\Delta t$ (ms)', fontsize=12)
plt.ylabel('$v$ (cm/s)', fontsize=12)
plt.legend(fontsize=11)
plt.grid(alpha=0.3)
plt.text(40, 55.0, r2_t, fontsize=12, bbox=dict(facecolor='white', alpha=0.8))

# 子图2：v-Δs的拟合关系
plt.subplot(1, 2, 2)
plt.scatter(delta_s, v, color='darkgreen', s=60)
# 绘制拟合线
s_fit = np.linspace(min(delta_s), max(delta_s), 100)
v_fit_s = slope_s * s_fit + intercept_s
plt.plot(s_fit, v_fit_s, color='orange', linestyle='--', linewidth=2, label=fit_s)
# 图表标注
plt.xlabel('$\Delta s$ (cm)', fontsize=12)
plt.ylabel('$v$ (cm/s)', fontsize=12)
plt.legend(fontsize=11)
plt.grid(alpha=0.3)
plt.text(2, 55.0, r2_s, fontsize=12, bbox=dict(facecolor='white', alpha=0.8))

# 调整布局+保存图片
plt.tight_layout()
plt.savefig('v-deltat_deltas拟合图_AP距离60cm.png', dpi=300, bbox_inches='tight')

# 显示图表（可选）
plt.show()