import numpy as np
import matplotlib.pyplot as plt

# ---------------------- 1. 实验数据（x/L为自变量，f为因变量）----------------------
x_L = np.array([0.112, 0.139, 0.168, 0.196, 0.251, 0.279, 0.307, 0.335])  # 悬挂点位置比
f = np.array([589.5, 587.8, 586.5, 585.8, 585.5, 586.1, 587.0, 588.1])    # 共振频率

# ---------------------- 2. 二次多项式拟合（动态法通常为二次曲线关系）----------------------
# 拟合二次函数：f = a·(x/L)² + b·(x/L) + c
a, b, c = np.polyfit(x_L, f, 2)  # 2表示二次多项式
f_fit = a * x_L**2 + b * x_L + c  # 拟合值

# 计算决定系数R²（评估拟合效果）
residuals = f - f_fit  # 残差
ss_res = np.sum(residuals**2)  # 残差平方和
ss_tot = np.sum((f - np.mean(f))**2)  # 总平方和
r_squared = 1 - (ss_res / ss_tot)

# ---------------------- 3. 输出拟合结果（控制台）----------------------
print("="*65)
print("二次多项式拟合结果（f vs x/L）")
print("="*65)
print(f"拟合模型：f = {a:.2f}· + {b:.2f}·(x/L) + {c:.2f}")
print(f"二次项系数 a = {a:.2f} | 一次项系数 b = {b:.2f} | 常数项 c = {c:.2f}")
print(f"决定系数 R² = {r_squared:.6f}")
print("="*65)

# ---------------------- 4. 绘制拟合图（含拟合公式+R²，保存高清图）----------------------
# 全局配置（支持中文、负号）
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 12

# 高清画布
fig, ax = plt.subplots(figsize=(9, 6), dpi=300)

# 实验数据点
ax.scatter(x_L, f, color='#2E86AB', s=100, edgecolors='black', linewidth=1.5, alpha=0.9, label='实验数据')

# 二次拟合曲线（细化x轴以平滑显示）
x_fine = np.linspace(min(x_L)-0.01, max(x_L)+0.01, 100)
f_fine = a * x_fine**2 + b * x_fine + c
ax.plot(x_fine, f_fine, color='#E63946', linewidth=3, alpha=0.8, label='二次拟合曲线')

# 标注拟合公式与R²
ax.text(0.03, 0.97, 
        f'f = {a:.2f}$(x/L)^2$ + {b:.2f}(x/L) + {c:.2f}\n$R^2 = {r_squared:.6f}$', 
        transform=ax.transAxes,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor='#E63946', linewidth=1.5),
        verticalalignment='top', fontsize=12, fontweight='bold', color='#E63946')

# 坐标轴与标题
ax.set_xlabel('悬挂点位置比 $x/L$', fontsize=14, fontweight='bold')
ax.set_ylabel('共振频率 $f$ (Hz)', fontsize=14, fontweight='bold')

# 网格与图例
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)
ax.legend(loc='upper right', frameon=True, fancybox=True, shadow=True, framealpha=0.9, fontsize=12)

# 保存图片
plt.tight_layout()
plt.savefig('xL-f动态法拟合图.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()

print("✅ 拟合图已保存为：xL-f动态法拟合图.png（高清300DPI）")