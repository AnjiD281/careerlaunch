import json
#Create a Python dictionary:
application = {
    "company" : "Google",
    "role" : "Python Developer",
    "status" : "Applied",
    "is_remote" : True
}

#Convert python dictionary to JSON String:
json_data = json.dumps(application)

print("JSON Data : ")
print(json_data)
print("Data Type : " , type(json_data))

#convert Json string to python dictionary :
python_data = json.loads(json_data)

print("\nPyhton Data : ")
print(python_data)
print("Data Type : " , type(python_data))

#Access individual values:
print("\ncompany : ", python_data["company"]);
print("\nstatus : ", python_data["status"])