import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

# 解决中文显示问题
try:
    font = font_manager.FontProperties(family=['SimHei', 'WenQuanYi Micro Hei', 'Heiti TC', 'Arial Unicode MS'])
except:
    font = font_manager.FontProperties()
    print("警告：未找到中文字体，中文可能显示异常")

# 表10数据
f = np.array([20,30,40,50,60,70,80,90,100,110,120])  # 频率f(Hz)
B_measured = np.array([0.0354,0.0534,0.0710,0.0888,0.106,0.124,0.142,0.159,0.177,0.195,0.213])  # 磁场B(mT)

# 线性拟合：B = k·f + b
k, b = np.polyfit(f, B_measured, 1)
B_fit = k * f + b

# 计算R²（复用表9的函数逻辑）
def calc_r2(y_actual, y_pred):
    ss_total = np.sum((y_actual - np.mean(y_actual))**2)
    ss_residual = np.sum((y_actual - y_pred)** 2)
    return 1 - (ss_residual / ss_total) if ss_total != 0 else 1.0

r2 = calc_r2(B_measured, B_fit)

# 绘图
plt.figure(dpi=300, figsize=(10, 6))
plt.scatter(f, B_measured, color='red', label='测量值', s=50, zorder=3)
plt.plot(f, B_fit, '--', color='blue', linewidth=2, 
         label=f'线性拟合：$B={k:.6f}f + {b:.6f}$，$R^2={r2:.6f}$', zorder=2)

plt.xlabel('励磁电流频率$f$(Hz)', fontproperties=font, fontsize=12)
plt.ylabel('磁感应强度$B$(mT)', fontproperties=font, fontsize=12)
plt.title('频率与磁场强度拟合', fontproperties=font, fontsize=14, pad=20)
plt.legend(prop=font, loc='best')
plt.grid(True, linestyle='--', alpha=0.7)
plt.savefig('表10_含R²拟合图.png', bbox_inches='tight')

print(f"表10 - 线性拟合R²：{r2:.6f}")