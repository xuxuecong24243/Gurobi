from gurobipy import *
import numpy as np         # 重载运算符@不支持List，需要使用numpy

c = np.array([8,10,7,6,11,9])       # 目标函数系数
b = np.array([60,150,125])          # 右端项
A = np.array([[12,9,25,20,17,13],[35,42,18,31,56,49],[37,53,28,24,29,20]])                    # 约束系数矩阵

model = Model("Nori&Leets_Problem")                         # 步骤1，创建模型对象
x = model.addMVar(6, lb=0, ub=1, vtype=GRB.CONTINUOUS)      # 步骤2， 创建MVar决策变量
model.setObjective(c @ x, GRB.MINIMIZE)                     # 步骤3 构建目标函数
model.addConstr(A @ x >= b)                                 # 步骤4 构建模型约束
model.optimize()                                            # 步骤5 进行模型求解

print('The objective value is {}'.format(model.ObjVal))     # 输出求解结果
for v in model.getVars():
    print('{}={}'.format(v.varName, v.x))