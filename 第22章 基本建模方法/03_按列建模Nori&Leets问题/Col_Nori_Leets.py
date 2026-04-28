from gurobipy import *
from gurobipy.gurobipy import GRB, LinExpr

varNum = 6  # 决策变量个数
consNum = 3  # 模型约束个数

coef = [8,10,7,6,11,9]
rhs = [60,150,125]
A = [[12, 9, 25, 20, 17, 13],
     [35, 42, 18, 31, 56, 49],
     [37, 53, 28, 24, 29, 20]] # 约束系数矩阵

# 步骤1，创建模型对象
model = Model('Nori&Leets_Problm')
# 步骤2，创建决策变量
x = [[] for i in range(varNum)]
for i in range(varNum):
    x[i] = model.addVar(lb=0, ub=1, vtype=GRB.CONTINUOUS, name='x_'+str(i+1)) # 决策变量x_i
# 步骤3，构建目标函数
model.setObjective(quicksum(coef[j]*x[j] for j in range(varNum)), sense=GRB.MINIMIZE)     # 使用quicksum函数拼接表达式


# 步骤4，构建模型约束
expr = LinExpr()        # 建立线性表达式对象
cons = [[] for i in range(consNum)]
for i in range(consNum):
    for j in range(varNum):
        expr.addTerms(A[i][j],x[j])
    cons[i] = model.addConstr(expr >= rhs[i], name='Constraint_'+str(i+1))
    expr.clear()

# 步骤5，进行模型求解
model.optimize()

# 步骤6，使用按列建模方法添加新列
new_col = [1,1,1]       # 约束矩阵新列的系数
col = Column()          # 创建Column对象，用于加入新列
for j in range(consNum):
    col.addTerms(new_col[j],cons[j])        # 将新列加入既有约束矩阵中

model.addVar(obj=1,column=col,name='x_7')   # 添加新的决策变量，并指定决策变量再目标函数中的系数

model.write('Nori&Leets_Problem.lp')        # 导出lp文件

model.optimize()                            # 再次求解模型

# 步骤7，获取求解信息
print("The objective value is {}".format(model.objVal))
for v in model.getVars():
    print('{}={}'.format(v.varName, v.x))
