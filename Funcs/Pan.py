# import pandas as pd

# df = pd.read_csv("/home/akshay/Downloads/Python/data.csv")

# print(df.to_string)


# import pandas as pd

# mydataset = {
#   'cars': ["BMW", "Volvo", "Ford"],
#   'passings': [3, 7, 2]
# }

# myvar = pd.DataFrame(mydataset)

# print(myvar)

# print(pd.__version__)


import pandas as pd

# a = [1, 7, 2]

# myvar = pd.Series(a)

# print(myvar)
# print(myvar[1])


# a = [1, 7, 2]

# myvar = pd.Series(a, index = ["x", "y", "z"])

# print(myvar)
# print(myvar["z"])

import pandas as pd

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories)

print(myvar)
