import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.tree import DecisionTreeRegressor
import matplotlib.pyplot as plt
# from ydata_profiling import ProfileReport

def get_data(data, window_size):
    for i in range(window_size):
        data["co2_{}".format(i + 1)] = data["co2"].shift(-(i + 1))
    data["target"] =  data["co2"].shift(- window_size -1)
    data.dropna(axis=0, inplace=True)
    return data


data = pd.read_csv("co2.csv")
# profile = ProfileReport(data, title="Co2_TSF", explorative=True)
# profile.to_file("CO2 Report.html")
data = data.interpolate()
data = get_data(data, 4)
data["time"] = pd.to_datetime(data["time"])

# # DATA VISUALIZATION
# fig, ax = plt.subplots()
# ax.plot(data["time"],data["co2"])
# ax.set_xlabel("Year")
# ax.set_ylabel("CO2")
# plt.show()



x = data.drop(["target", "time"], axis = 1)
y = data["target"]

ratio = 0.8
samples = data.shape[0]
x_train = x[:int(ratio * samples)]
x_test = x[int(ratio * samples):]
y_train = y[:int(ratio * samples)]
y_test = y[int(ratio * samples):]


model = LinearRegression()
model.fit(x_train, y_train)
y_pred = model.predict(x_test)

MSE = mean_squared_error(y_test, y_pred)
MAE = mean_absolute_error(y_test, y_pred)
R2 = r2_score(y_test, y_pred)

print("MSE = {}".format(MSE))
print("MAE = {}".format(MAE))
print("R2 = {}".format(R2))


# LINEAR REGRESSION
# MSE = 0.23143507746163794
# MAE = 0.3715121424869017
# R2 = 0.9902896683598807

# # Prediciton Visualization
# fig, ax = plt.subplots()
# ax.plot(data["time"][:int(ratio*samples)], data["co2"][:int(ratio*samples)],label="Train")
# ax.plot(data["time"][int(ratio*samples):], data["co2"][int(ratio*samples):], label="Test")
# ax.plot(data["time"][int(ratio*samples):], y_pred, label="Prediction")
# ax.set_xlabel("Year")
# ax.set_ylabel("Co2")
# ax.legend()
# ax.grid()
# plt.show()

# Deployment
current_data = [380.5, 390, 390.2, 390.4, 393]

for i in range(10):
    print("Input is {}".format(current_data))
    prediction = model.predict([current_data])[0]
    print("Co2 in week {} is {}".format(i+1, prediction))
    current_data= current_data[1:] + [prediction]
    print("-----------------------")

