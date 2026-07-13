# Create a text file and store user information.


# file=open("simple.txt","w")
# details=['Akshaykumar singh\n','Address-K30-204\n','working in it sector']
# file.writelines(details)
# file.close()

# file=open("simple.txt","r")
# content=file.read()
# print(content)
# print(len(content))
# file.close()

# Append daily notes into a file.


notes = [
    "Checked emails and reviewed pending tasks.",
    "Attended the daily stand-up meeting.",
    "Executed smoke test cases on the latest build.",
    "Logged defects in Jira with proper steps and screenshots.",
    "Performed API testing using Postman."
]

# with open("Dailynotes.txt","a") as file:
 
#  for note in notes:
#   file.write(note +'\n')


# import csv

# data = [
#     ["Name", "Age", "City"],
#     ["Akshay", 25, "Kolkata"],
#     ["Rahul", 28, "Delhi"],
#     ["Priya", 23, "Mumbai"]
# ]

# with open("people.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerows(data)

# print("CSV file created successfully.")



try:
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("File not found!")