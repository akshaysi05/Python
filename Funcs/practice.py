import pandas as pd

# df=pd.DataFrame([10, 20, 30, 40, 50])

# print(df)


data = {
    "Name": ["Akshay", "Rahul", "Priya"],
    "Age": [21, 22, 20],
    "Marks": [85, 90, 95]
}

df=pd.DataFrame(data)

# print(df)

# Print the first 2 rows of the DataFrame.

# print(df.head(2))

# Print the last 2 rows.

# print(df.tail(2))

# Print all column names of the DataFrame.

# print(df.columns)

#7. Select Single Column

# print(df['Name'])

#8. Select Multiple Columns

# print(df[['Name','Marks']])

#Print number of rows and columns using .shape.

# print(df.shape)


# 11. Add New Column

# Add a new column "Grade":

# Marks > 90 → "A"
# Else → "B"

# df['Grade']=['B','A','B']

# print(df)

# Print students whose marks are greater than 85.

# Highest_marks=df[df['Marks']>90]

# print(Highest_marks)

#Sort students by marks in descending order.

# print(df.sort_values('Marks' ,ascending=False))

#Find average marks of students.

print(df.describe())