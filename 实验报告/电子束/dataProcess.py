import numpy as np
import matplotlib.pyplot as plt

# 设置中文显示
plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题
plt.rcParams["font.size"] = 10  # 全局字体大小

# ----------------------
# 1. 输入数据
# ----------------------
x = np.array([0.0, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 30.0, 33.0, 36.0, 39.0, 42.0, 45.0, 48.0, 51.0, 54.0, 55.8, 60.0, 63.0, 66.0, 68.5, 69.0, 72.0, 75.0, 78.0, 81.0, 84.0, 87.0, 90.0, 93.0, 96.0])  # x坐标（温度T）
y = np.array([-0.013, -0.013, -0.013, -0.014, 0.011, 0.073, 0.150, 0.101, 0.098, 0.322, 0.270, 0.034, 0.249, 0.481, 0.271, 0.062, 0.416, 0.604, 0.267, 0.074, 0.537, 0.704, 0.369, 0.197, 0.234, 0.599, 0.805, 0.558, 0.363, 0.653, 0.912, 0.794, 0.571, 0.755])  # y坐标（η）

# ----------------------
# 2. 设置多项式阶数
# ----------------------
degree = 10  # 可修改为1（线性）、3（三次）等

# ----------------------
# 3. 多项式拟合
# ----------------------
coefficients = np.polyfit(x, y, degree)
poly_func = np.poly1d(coefficients)
y_fit = poly_func(x)  # 拟合值（仅用于拟合计算，不涉及R²）

# ----------------------
# 4. 构建拟合函数表达式字符串（仅保留函数式）
# ----------------------
func_str = "I = "
for i in range(degree, -1, -1):
    # 获取当前阶数的系数（系数数组从高次到低次排列）
    coef = coefficients[degree - i]
    # 处理系数格式（保留4位小数）
    coef_str = f"{coef:.4f}"
    
    # 处理符号（首项不加正号，其他项根据系数正负添加）
    if i == degree:  # 最高次项
        term = f"{coef_str}V^{i}" if i != 0 else f"{coef_str}"
    else:
        if coef >= 0:
            term = f"+ {coef_str}V^{i}" if i != 0 else f"+ {coef_str}"
        else:
            term = f"- {abs(coef):.4f}V^{i}" if i != 0 else f"- {abs(coef):.4f}"
    
    # 特殊处理T^1和T^0的显示（简化为T和常数）
    term = term.replace("V^1", "V").replace("V^0", "")
    func_str += term

# ----------------------
# 5. 绘图
# ----------------------
plt.figure(figsize=(10, 6))

# 绘制原始数据
plt.scatter(x, y, color='blue', s=60, alpha=0.8)

# 绘制拟合曲线（平滑曲线）
x_smooth = np.linspace(min(x), max(x), 200)
y_smooth = poly_func(x_smooth)
plt.plot(x_smooth, y_smooth, color='red', linewidth=2)

# 添加拟合函数表达式（仅显示函数式，无R²）
plt.text(0.05, 0.95, func_str, transform=plt.gca().transAxes,
         verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

# 图表设置
plt.xlabel('U(V)', fontsize=12)
plt.ylabel('D(mm)', fontsize=12)
plt.legend(fontsize=11)
plt.grid(alpha=0.3)
plt.tight_layout()  # 自动调整布局
plt.savefig('./poly_fitting_with_equation.png', dpi=300, bbox_inches='tight')

# 控制台输出信息（仅保留系数和函数式）
print(f'{degree}阶多项式系数（从高次到低次）：{coefficients.round(6)}')
print(f'拟合函数式：{func_str}')