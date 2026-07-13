import pandas as pd
import numpy as np

# data=[10,20,30,40,50]

# number=pd.Series(data)

# print(number)


# Custom Index

# num=pd.Series([3,4,5,6,6],index=["First_i","Scedon_i","Third_i","Four_i","Five_i"])
# print(num)

# If you provide only one value, you must also specify how many times it should appear by providing an index.

# num=pd.Series(10,index=[2,3,4,5,6])
# print(num)


# s=pd.Series(dtype='Int64')
# print(s)


# Method 8: Create a Series with a Name

# s=pd.Series([10,20,30,40],name="Num_Series")

# print(s)
# Method 9: Create a Series with a Specific Data Type (dtype)

# s=pd.Series([10,40,60,40],dtype='Float64',name="Marks")

# print(s)

# ---------------------------------------------------------------------------------------------------------------------

#Practice Questions
# 1-Create a Series from the list [5, 10, 15, 20].

# num=pd.Series([5,10,15,20])
# print(num)

# --------------------------------------------------------------------------------------------------------------------------
#2. Create a Series from the tuple (2, 4, 6, 8).

# num=pd.Series((1,2,3,4,5))
# print(num)

#---------------------------------------------------------------------------------------------------------------------------
#3.Create a Series from the dictionary {"A": 100, "B": 200, "C": 300}.
# num=pd.Series({"A": 100, "B": 200, "C": 300})
# print(num)
# --------------------------------------------------------------------------------------------------------------------------
#4.Create a Series that repeats the value 50 five times.
# num=pd.Series(50,index=[1,2,3,4,5])
# print(num)
#----------------------------------------------------------------------------------------------------------------------------
#5. Create an empty Series with int64 as the data type.
# num=pd.Series(dtype='Int64')
# print(num)
# ------------------------------------------------------------------------------------------------------------------------
# 6
# Create a Series with custom indexes "Jan", "Feb", "Mar" and values 1000, 1500, 1200.
# month=pd.Series(data=[100,200,300],index=["Jan","Feb","Mar"])
# print(month)

# 7-Create a Series named "Sales" containing the values 500, 600, and 700.
# values=pd.Series([500,600,700],name="Sales")
# print(values)

# 8-Create a Series from [1, 2, 3] with the data type float.

# Ser=pd.Series([1,2,3],dtype='Float64')
# print(Ser)


#9 Try combining multiple parameters, such as data, index, dtype, and name, in a single Series() call.

# num=pd.Series([1,2,3,4],dtype=float,index=["num1","num2","num3","num4"],name="Number")

# print(num)


#Challenge 1
# Roll_No
# 101    Akshay
# 102    Rahul
# 103    Aman
# 104    Priya
# Name: Students
# dtype: object


# stud=pd.Series(["Akshay","Rahul","Aman","Priya"],index=[101,102,103,104],dtype=object,name="Students")
# print(stud)

#Challenge 2
# Apple     120
# Mango     80
# Orange    100
# Banana    60

# Name: Fruits
# dtype: int64

num1=pd.Series([10,30,50,70])
# num2=pd.Series()
# num3=pd.Series([30,np.nan,50])
# # print(num)
# # print(num.values)
# # print(num.dtype)
# # print(num.axes)
# # print(num2.empty)
# print(num3.hasnans)
# print(num2.hasnans)

# # num1.name="number1"
# # print(num1)

# --------------------------------------------------------------------------------------
#Accesecing Element:
# marks = pd.Series(
#     [90, 80, 70, 95, 85],
#     index=["Ram", "Shyam", "Aman", "Rohit", "Ajay"]
# )

#1. Bracket Indexing []
#* Access Single values with []
# print(marks["Ram"])

##* Access multipe values with []
# print(marks[["Aman","Ajay"]])
# print(marks.iloc[-1])

s = pd.Series(
    [100, 200, 300, 400, 500],
    index=["A", "B", "C", "D", "E"]
)

#Print the value at position 3 using .iloc.
# print(s.iloc[2])

#Print the value with label "C" using .loc.
# print(s.loc["C"])

#Print the first three values using .iloc.
# print(s.iloc[1:4])

#Print labels "B" through "D" using .loc.

# print(s.loc["B":"D"])
# print(s.loc[s>200])
# s.loc["A"]=150
# print(s)
# s.loc[["A","B"]]=500
# print(s)
# s.loc["Kiran"]=150
# print(s)


char = pd.Series(
    [10,20,30,40,50],
    index=["A","B","C","D","E"]
)
# #Print label "A".
# print(char.loc["A"])
# # Print label "E".
# print(char.loc["E"])

# #Print labels "B" and "D".
# print(char.loc[["B","D"]])

# # Print labels "A" to "C".
# print(char.loc["A":"C"])

# # Print labels "C" to "E".
# print(char.loc["C":"E"])

# #Change the value of "C" to 300.
# s.loc["c"]=300
# # print(s)
# #Change "A" and "E" to 999.
# s.loc[["A","E"]]=999
# print(s)

# # Add a new label "F" with value 60.
# s.loc["F"]=60
# print(s)

# #Print all values greater than 25.
# print(s.loc[s>25])

# #Print all values less than 40.
# print(s.loc[s<40])

#Create a student marks Series with five students.
marks = pd.Series(
    [90, 80, 70, 95, 85],
    index=["Ram", "Shyam", "Aman", "Rohit", "Ajay"]
)

#Increase "Ram"'s marks by 10 using .loc.
marks.loc["Ram"]+=10
print(marks)

#Print only students scoring more than 80.
print(marks.loc[marks>80])

#Add a new student "Karan" with marks 88.
marks.loc["kiran"]=88






