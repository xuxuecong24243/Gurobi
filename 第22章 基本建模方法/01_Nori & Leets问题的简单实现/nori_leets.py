from gurobipy import *

varNum = 6
consNum = 3

# 步骤1.创建模型对象
model = Model('Nori&Leets_Problem')

# 步骤2.创建决策变量
x = [[] for i in range(varNum)]
for i in range(varNum):
    x[i] = model.addVar(lb=0, ub=1, vtype=GRB.CONTINUOUS, name='x_'+str(i+1)) # 决策变量
# 步骤3，构建目标函数
model.setObjective(8*x[0]+10*x[1]+7*x[2]+6*x[3]+11*x[4]+9*x[5],sense=GRB.MINIMIZE)

# 步骤4，构建模型约束
cons = [[] for i in range(consNum)]
cons[0] = model.addConstr(12*x[0]+9*x[1]+25*x[2]+20*x[3]+17*x[4]+13*x[5] >= 60, name='Constraint_1')    # 约束1
cons[1] = model.addConstr(35*x[0]+42*x[1]+18*x[2]+31*x[3]+56*x[4]+49*x[5] >= 150,name='Constraint_2')   # 约束2
cons[2] = model.addConstr(37*x[0]+53*x[1]+28*x[2]+24*x[3]+29*x[4]+20*x[5] >= 125,name='Constraint_3')  # 约束3

# 步骤5，进行模型求解
model.optimize()

# 步骤6，获取求解信息
print('The objective value is {}'.format(model.ObjVal))     # 输出目标函数值
for v in model.getVars():
    print('{}={}'.format(v.varName, v.x))       # 输出决策变量名称与相应取值
