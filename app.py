import json

with open("runbooks.json") as f:
    runbooks = json.load(f)

error = input("Enter Oracle Error: ")

if error in runbooks:
   print(runbooks[error]["cause"])
   print(runbooks[error]["resolution"])
else:
   print("Not found")
