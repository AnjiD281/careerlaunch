# # user_name = "Developer"
# # user_age = 22
# # is_logged_in = True
# # applications_sent = 12
# # average_rating = 4.5

# # print(user_name)
# # print(user_age)
# # print(is_logged_in)
# # print(applications_sent)
# # print(average_rating)

# # print(type(user_name))
# # print(type(user_age))
# # print(type(is_logged_in))
# # print(type(applications_sent))
# # print(type(average_rating))

# # companies = ["Google", "Microsoft", "Amazon", "Deloitte", "Infosys"]

# # print("Original list:", companies)

# # print("First company:", companies[0])
# # print("Third company:", companies[2])

# # companies.append("Accenture")
# # companies.remove("Microsoft")

# # print("Updated list:", companies)
# # print("Total companies:", len(companies))

# # print("Company names:")

# # for company in companies:
# #     print(company)

# # user = {
# #     "name": "Anji",
# #     "age": 22,
# #     "email": "anji@example.com",
# #     "applications": 12,
# #     "is_logged_in": True
# # }

# # print(user)

# application = {
#     "company": "Google",
#     "role": "Python Developer",
#     "status": "Applied",
#     "experience_required": 0,
#     "is_remote": True
# }

# print("Original dictionary:", application)

# print("Company:", application["company"])
# print("Role:", application["role"])

# application["status"] = "Interview Scheduled"
# application["location"] = "Hyderabad"

# application.pop("experience_required")

# print("Updated dictionary:", application)

# print("Application details:")

# for key, value in application.items():
#     print(key, ":", value)

# CareerLaunch - Tuples and Sets

# Tuple
job_details = ("Google", "Python Developer", "Hyderabad")

print("Company:", job_details[0])
print("Role:", job_details[1])

# Set
companies = {"Google", "Amazon", "Microsoft", "Google"}

print("Original companies:", companies)

companies.add("Deloitte")
companies.remove("Amazon")

print("Updated companies:", companies)
print("Unique company count:", len(companies))