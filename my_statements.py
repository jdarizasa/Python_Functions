mylist = ["apple", "cherry", "lemon"]
mydict = {"drink" : "coffee", "alcoholic" : "wine"}

for item in mylist:
    print(f"My favorite fruit is: {item}")

for _, value in mydict.items():
    print(f"My favorite drink is: {value}")