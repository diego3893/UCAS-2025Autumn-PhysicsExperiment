import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# ---------------------- 1. 准备实验数据 ----------------------
# 自变量：cos²θ
cos2_theta = np.array([1, 0.933, 0.75, 0.5, 0.25, 0.067, 0])
# 因变量：I - I_min (单位：mW)
I_minus_Imin = np.array([0.225, 0.212, 0.172, 0.125, 0.073, 0.025, 0])


# ---------------------- 2. 定义拟合模型（马吕斯定律：y = kx） ----------------------
def malus_model(x, k):
    """马吕斯定律模型：y = k * cos²θ"""
    return k * x


# ---------------------- 3. 拟合数据 ----------------------
# 拟合参数（k为比例系数）
params, _ = curve_fit(malus_model, cos2_theta, I_minus_Imin)
k = params[0]  # 拟合得到的比例系数

# 计算拟合值
y_fit = malus_model(cos2_theta, k)

# 计算R²（拟合优度）
y_mean = np.mean(I_minus_Imin)
ss_total = np.sum((I_minus_Imin - y_mean) ** 2)  # 总平方和
ss_residual = np.sum((I_minus_Imin - y_fit) ** 2)  # 残差平方和
r2 = 1 - (ss_residual / ss_total)


# ---------------------- 4. 绘图并保存 ----------------------
plt.figure(figsize=(8, 6), dpi=100)

# 绘制实验数据散点
plt.scatter(cos2_theta, I_minus_Imin, color="#1f77b4", s=60,zorder=5)

# 绘制拟合曲线
plt.plot(cos2_theta, y_fit, color="#ff7f0e", linestyle="--", linewidth=2, 
         label=f"$y = {k:.3f}x$")

# 添加R²文本
plt.text(0.2, 0.2, f"$R^2 = {r2:.4f}$", fontsize=12, 
         bbox=dict(facecolor='white', edgecolor='gray', alpha=0.8))

# 设置图表样式
plt.xlabel("$\\cos^2\\theta$", fontsize=12)
plt.ylabel("$I - I_{\\text{min}}$ (mW)", fontsize=12)
plt.legend(fontsize=11)
plt.grid(alpha=0.3, linestyle="--")

# 保存图片（自动保存到当前文件夹）
plt.savefig("malus_law_fit.png", dpi=300, bbox_inches="tight")
plt.show()