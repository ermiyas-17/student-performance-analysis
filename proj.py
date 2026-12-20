import numpy as np
import pandas as pd
from itertools import product


first_names = ["Abel", "Sara", "John", "Miki", "David",
               "Hana", "Daniel", "Meron", "Samuel", "Ruth"]

last_names = ["Gurmesa", "Kebede", "Bekele", "Tadesse", "Desta",
              "Gemechu", "Tesfaye", "Worku", "Abebe", "Mekonnen"]

gender = ["Male","Female"]

combination = list(product(first_names,last_names))
rng = np.random.default_rng(17)

name = rng.choice(combination,size=100,replace=False)
names = [" ".join(person) for person in name]

math = rng.integers(1,101,size=100)

age = rng.integers(18,31,size=100)

sex = rng.choice(gender,size=100)

attend = rng.integers(1,101,size=100)

stu_id = np.arange(1000,1500)
student_id =rng.choice(stu_id,size=100,replace=False)

python = rng.integers(1,101,size=100)
database = rng.integers(1,101,size=100)
statistics = rng.integers(1,101,size=100)

math = math.astype(float)
python = python.astype(float)
database = database.astype(float)
statistics = statistics.astype(float)

data = {"name":names,
        "age":age,
        "sex":sex,
        "attendance":attend,
        "math":math,
        "python":python,
        "database":database,
        "stat":statistics,
        "student id":student_id
       }

missing_index = rng.choice(100, size=5, replace=False)
math[missing_index] = np.nan
python[missing_index] = np.nan
database[missing_index] = np.nan
statistics[missing_index] = np.nan

df = pd.DataFrame(data)

df["math"] = df["math"].fillna(df["math"].mean())
df["python"] = df["python"].fillna(df["python"].mean())
df["database"] = df["database"].fillna(df["database"].mean())
df["stat"] = df["stat"].fillna(df["stat"].mean())

# checking part

check_duplicate = df["student id"].duplicated().sum()
check_math = df[df["math"] > 100]
check_age = df[(df["age"]< 18) | (df["age"] >30)]
check_attend = df[(df["attendance"] <0 ) | (df["attendance"]>100)]


# calculation part

df["average"] = df[["math","python","database","stat"]].mean(axis=1)
math_average = df["math"].mean(axis=0)
python_average = df["python"].mean(axis=0)
data_average = df["database"].mean(axis=0)
stat_average = df["stat"].mean(axis=0)

# finding highest
math_max = df["math"].max()
python_max = df["python"].max()
data_max = df["database"].max()
stat_max = df["stat"].max()

# finding lowest
math_min = df["math"].min()
python_min = df["python"].min()
data_min = df["database"].min()
stat_min = df["stat"].min()

# finding standard devation
math_std = df["math"].std()
python_std = df["python"].std()
data_std = df["database"].std()
stat_std = df["stat"].std()

# pass & fail

passed = df["average"] >= 50
failed = df["average"] <50
df["result"] = np.where(passed,"pass","fail")
num_pass = passed.sum()
num_fail = failed.sum()

#identifying topper
top_ten = df.nlargest(10,"average")["name"]
top = df.iloc[df["average"].idxmax()]

#identifying lower

bottom_ten = df.nsmallest(10,"average")["name"]
low = df.iloc[df["average"].idxmin()]

# analyzing subject
subject_averages = df[["math","python","database","stat"]].mean()
highest_subject = subject_averages.idxmax()
lowest_subject = subject_averages.idxmin()

