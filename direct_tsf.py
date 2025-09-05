import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.tree import DecisionTreeRegressor
import matplotlib.pyplot as plt


def get_data(data, window_size, target_size):
    for i in range(window_size):
        data["co2_{}".format(i + 1)] = data["co2"].shift(-(i + 1))
    for i in range(target_size):
        data["target_{}".format(i + 1)] = data["co2"].shift(-(window_size + i + 1))
    data.dropna(axis=0, inplace=True)
    return data


data = pd.read_csv("co2.csv")

window_size = 4
target_size = 3
data = data.interpolate()
data = get_data(data, window_size, target_size)
data["time"] = pd.to_datetime(data["time"])

targets = ["target_{}".format(i+1) for i in range(target_size)]

x = data.drop(["time"] + targets, axis = 1)
y = data[targets]



ratio = 0.8
samples = data.shape[0]
x_train = x[:int(ratio * samples)]
x_test = x[int(ratio * samples):]
y_train = y[:int(ratio * samples)]
y_test = y[int(ratio * samples):]

models = []
result = []
for i in range(target_size):
    models.append(LinearRegression())

for i in range(len(models)):
    models[i].fit(x_train, y_train.iloc[:, i])
    y_pred = models[i].predict(x_test)
    MSE = mean_squared_error(y_test.iloc[:, i], y_pred)
    MAE = mean_absolute_error(y_test.iloc[:, i], y_pred)
    R2 = r2_score(y_test.iloc[:, i], y_pred)
    result.append((MSE, MAE, R2))



