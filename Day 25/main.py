# with open("./weather_data.csv", "r") as weather_file:
#     weather_data = weather_file.readlines()
#     print(weather_data)
# import pandas
# import csv
#
# with open("./weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     tempertures = []
#
#     for row in data:
#         # if row[1].isnumeric():
#         if row[1] != 'temp':
#             tempertures.append(int(row[1]))
#
#     print(tempertures)

# import pandas
# data = pandas.read_csv("./weather_data.csv")
# print(data["temp"])
# print(data["temp"].max())

# Get Row Data
# print(data[data.day == 'Monday'])
# print(data[data.temp == data.temp.max()])

import pandas as pd

data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
grey_squirrels_count = len(data[data["Primary Fur Color"] == "Gray"])
cinnamon_squirrels_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
black_squirrels_count = len(data[data["Primary Fur Color"] == "Black"])

data_dict = {
    "Fur Color": ["Gray", "Cinnamon", "Black"],
    "Count": [grey_squirrels_count, cinnamon_squirrels_count, black_squirrels_count]
}

df = pd.DataFrame(data_dict)
df.to_csv("squirrels.csv")