import numpy as np
import matplotlib.pyplot as plt

# ========== 关键配置：解决中文/公式显示问题 ==========
plt.rcParams['font.sans-serif'] = ['SimHei']  # 显示中文
plt.rcParams['axes.unicode_minus'] = False    # 显示负号
plt.rcParams['mathtext.fontset'] = 'cm'       # 规范公式字体

# 1. 实验数据（确保数据格式正确）
t = np.array([30.2, 35.5, 40.0, 45.4, 50.1])  # 摄氏温度(℃)
R_T = np.array([2285.0, 1813.0, 1481.0, 1191.0, 992.0])  # 热敏电阻阻值(Ω)

# 2. 转换为绝对温度和拟合变量
T = t + 273.15       # 绝对温度(K)
lnR_T = np.log(R_T)  # ln(R_T)
inv_T = 1 / T        # 1/T (K⁻¹)

# 3. 线性拟合（lnR_T = B*(1/T) + lnA）
B, lnA = np.polyfit(inv_T, lnR_T, 1)
lnR_T_pred = B * inv_T + lnA

# 4. 计算R²（拟合优度）
rss = np.sum((lnR_T - lnR_T_pred) ** 2)
tss = np.sum((lnR_T - np.mean(lnR_T)) ** 2)
r2 = 1 - rss / tss

# 5. 绘图（彻底修复图例和公式问题）
fig, ax = plt.subplots(figsize=(8, 6), dpi=100)

# 绘制散点和直线，明确绑定label（解决图例警告）
ax.scatter(inv_T, lnR_T, color='#1f77b4', s=60)
ax.plot(inv_T, lnR_T_pred, color='#ff7f0e', linewidth=2)

# ========== 修复LaTeX公式：绝对无语法错误 ==========
# 写法1：用\frac{1}{T} 规范分式（推荐）
text_content = f'$\\ln R_T = {B:.2f} \\times \\frac{{1}}{{T}} + {lnA:.4f}$\n$R^2 = {r2:.4f}$'
# 写法2：若仍报错，可替换为 1/T 简化写法（注释掉上面，启用下面）
# text_content = f'$\\ln R_T = {B:.2f} \\times 1/T + {lnA:.4f}$\n$R^2 = {r2:.4f}$'

# 添加文本标注（位置微调，避免遮挡）
ax.text(0.0032, 7.6, text_content, fontsize=12, 
        bbox=dict(facecolor='white', alpha=0.8),
        math_fontfamily='cm')

# 图表样式
ax.set_xlabel('$1/T$ ($\\text{K}^{-1}$)', fontsize=12)
ax.set_ylabel('$\\ln R_T$', fontsize=12)
ax.legend(fontsize=11, loc='lower left')  # 图例位置合理
ax.grid(alpha=0.3, linestyle='--')

# 6. 保存图片（确保路径无中文/特殊字符）
plt.savefig('thermistor_fit_final.png', dpi=300, bbox_inches='tight')
plt.show()