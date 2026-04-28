from gurobipy import *
import numpy as np

c = np.array([8,10,7,6,11,9])       # 目标函数系数
A = np.array([[12,9,25,20,17,13],[35,42,18,31,56,49],[37,53,28,24,29,20]])                    # 约束系数矩阵
b = np.array([60,150,125])          # 右端项

# 步骤1 创建模型对象
model = Model("Nori&Leets Dual")
# 步骤2 创建对偶变量
y = model.addMVar(3, lb=0, ub=GRB.INFINITY)
# 步骤3 构建对偶目标函数
model.setObjective(b @ y, GRB.MAXIMIZE)
# 步骤4 构建模型约束
model.addConstr(A.T @y <= c)
# 步骤5 进行模型求解
model.optimize()
# 步骤6 获取求解信息
model.write('Dual.lp')
# 输出求解结果
print('The objective value is {}'.format(model.ObjVal))     # 输出求解结果
for v in model.getVars():
    print('{}={}'.format(v.varName, v.x))