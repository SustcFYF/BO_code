import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel
from sklearn.linear_model import LinearRegression as LR
from scipy.stats import norm

# 数据组数
num = 96
step = 2.5
range_len = int((80 - 5) / step + 1)

# 读取excel中已有数据
df = pd.read_excel(r'data.xlsx')
x1 = np.mat(df['Ni'].iloc[:num])
x2 = np.mat(df['Fe'].iloc[:num])
x3 = np.mat(df['Co'].iloc[:num])
x4 = np.mat(df['Mn'].iloc[:num])
x5 = np.mat(df['Mo'].iloc[:num])
y = np.mat(df['OverPotential (mV)'].iloc[:num]).T
X = np.concatenate((x1,x2,x3,x4,x5),axis=0).T
 
# 高斯过程回归
kernel = ConstantKernel(1.0, (1e-3, 1e3)) * RBF(1.0, (1e-3, 1e3))
gpr = GaussianProcessRegressor(kernel=kernel, alpha=0.1, n_restarts_optimizer=10)
gpr.fit(X,y)
yhat = gpr.predict(X)

# 采集函数
def PI(x, gp, y_min, xi):
    mean, std = gp.predict(x, return_std=True)
    z = (y_min - mean - xi)/std
    return -norm.cdf(z)  # 负号是为了保持最小化

def EI(x, gp, y_min, xi):
    mean, std = gp.predict(x, return_std=True)
    a = (y_min - mean - xi)
    z = a / std
    return -(a * norm.cdf(z) + std * norm.pdf(z))  # 负号是为了保持最小化

def UCB(x, gp, kappa):
    mean, std = gp.predict(x, return_std=True)
    return mean - kappa * std

# 遍历以5为倍数的比例优化采集函数
def acq_trav(gp, y_min):

    # 初始化参数
    y_acq_min = 1000
    x_acq_min = np.mat([0,0,0,0,0])
    count = 0

    # 以任意步长进行遍历
    for i1 in range(range_len):
        for i2 in range(range_len-i1):
            for i3 in range(range_len-i1-i2):
                for i4 in range(range_len-i1-i2-i3):
                    # 考虑五个参数
                    count += 1
                    x_trav = np.mat([step*i1+5, step*i2+5, step*i3+5, step*i4+5, 80-step*(i1+i2+i3+i4)])
                    # 考虑四个参数
                    # x_trav = np.mat([5*i1+5, 5*i2+5, 5*i3+5, 5*i4+5])
                  
                    # 将最小化目标值y的优化问题转化为了最小化采集函数的优化问题
                    y_trav = PI(x_trav, gp=gp, y_min=y_min, xi=1)  # xi为希望过电势降低的值
                    # y_trav = UCB(x_trav, gp=gp, kappa=1)           # kappa为探索系数
                    # y_trav = gp.predict(x_trav)
                    if y_trav < y_acq_min:
                        y_acq_min = y_trav
                        x_acq_min = x_trav
                        mean_acq, std_acq = gp.predict(x_acq_min, return_std=True)
                        print(x_acq_min.tolist()[0], y_acq_min[0,0], [mean_acq[0,0], std_acq[0]])
    print(count)
                
    return x_acq_min

# 根据acquisition函数计算下一个试验点
suggestion = acq_trav(
        # ac=ac,
        gp=gpr,
        y_min=y.min()
    )

print('Next point:', suggestion.tolist()[0])
