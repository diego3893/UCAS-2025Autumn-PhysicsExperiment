# %%
import numpy as np
import matplotlib.pyplot as plt

# ----------------------
# 1. 输入数据（替换为你的x、y坐标）
# ----------------------
# 示例数据（可替换为实际数据）
x = np.array([25, 30, 35, 40, 45, 50, 55])  # x坐标
y = np.array([0.633, 0.424, 0.328, 0.244, 0.177, 0.129, 0.088])  # y坐标

# ----------------------
# 2. 设置多项式阶数（可调整）
# ----------------------
degree = 2  # 例如：1=线性，2=二次，3=三次...

# ----------------------
# 3. 多项式拟合
# ----------------------
# 计算多项式系数（最高次项到最低次项）
coefficients = np.polyfit(x, y, degree)
# 生成拟合函数
poly_func = np.poly1d(coefficients)
# 计算拟合曲线的y值
y_fit = poly_func(x)

# ----------------------
# 4. 计算拟合优度（R²值，越接近1越好）
# ----------------------


# ----------------------
# 5. 绘图
# ----------------------
plt.figure(figsize=(10, 6))

# 绘制原始散点
plt.scatter(x, y, color='blue', s=50, alpha=0.8)

# 绘制拟合曲线（用更密集的x值使曲线平滑）
x_smooth = np.linspace(min(x), max(x), 100)  # 生成平滑的x序列
y_smooth = poly_func(x_smooth)
plt.plot(x_smooth, y_smooth, color='red', linewidth=2)

# 添加拟合公式和R²值



# 设置图表属性
plt.xlabel('T(°C)', fontsize=12)
plt.ylabel('η', fontsize=12)
plt.legend(fontsize=10)
plt.grid(alpha=0.3)
plt.savefig('poly_fitting_vscode.png', dpi=300, bbox_inches='tight')

# 打印拟合多项式系数
print(f'{degree}阶多项式系数（从高次到低次）：{coefficients}')
print(f'拟合公式：{poly_func}')