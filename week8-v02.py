# my_profile = {
#     "name": "Mona",
#     "age": 29,
#     "city": "Copenhagen",
#     "language": "English",
#     "hobby": "Yoga"
# }

# print("Name:", my_profile["name"])
# print("City:", my_profile["city"])

# my_profile["favourite_food"] = "Biryani"
# my_profile["age"] = my_profile["age"] + 1

# if "phone" in my_profile:
#     print("Phone number exists in the dictionary.")
# else:
#     print("Phone number does not exist in the dictionary.")


# print(my_profile)

# contact = {
# "name": "Ahmed",
# "phone": "0176 1234567",
# "city": "Hamburg"
# }

# for key in contact:
#     print(key)


# for i , value in contact.items():
#     print(key + ": " + str(value))

# contact = {"name": "Ahmed", "phone": "0176 111"}
# print(contact.get("email"))

# print(contact.get("email", "No email saved"))

# contacts = {
# "Sara": {"phone": "0176 111", "city": "Berlin"},
# "Ahmed": {"phone": "0176 222", "city": "Hamburg"}
# }
# # Add a new contact
# contacts["Maria"] = {"phone": "0176 333", "city": "Munich"}
# # Update a value inside a contact
# contacts["Sara"]["city"] = "Frankfurt"
# # Loop through all contacts
# for name, info in contacts.items():
#     print(name + " — " + info["city"])

# class_contacts = {Mona,Nipa,Anusha}
# "Mona": {phone: "0176 111", city: "Srinagar", language: "Kashmiri"},
# "Nipa": {phone: "0176 222", city: "Chittagong", language: "Bengali"},
# "Anusha": {phone: "0176 333", city: "Munich", language: "German"},

# print( class_contacts["Mona"]["phone"])

# class_contacts["aysenur"] = {
#     "phone": "99998888",
#     "city": "Istanbul",
# "language": "Turkish"

# for name, details in class_contacts.items():
#     print(name, "lives in", info["city"]

# monday_class = {"Sara", "Ahmed", "Maria", "Leon", "Fatima"}
# wednesday_class = {"Maria", "Leon", "James", "Sara", "Nina"}

# print("Students in both classes:", monday_class & wednesday_class)
# print("Students only in Monday class:", monday_class - wednesday_class)
# print("Students only in Wednesday class:", wednesday_class - monday_class)

# print("All students in either class:", monday_class | wednesday_class)

# if "Ahmed" in wednesday_class:
#     print("Ahmed attends Wednesday class.")
# else:
#     print("Ahmed does not attend Wednesday class.")


# contacts = {}
# def add_contact(name, phone, city):
#     contacts:[name] = {Sara, Ahmed, Maria}
# "phone": phone,
# "city": city
# }
#     print(name + " added to contacts!")

# add_contact("Sara", "0176 111", "Berlin")
# add_contact("Ahmed", "0176 222", "Hamburg")
# add_contact("Maria", "0176 333", "Munich")


# def find_contact(Sara):
#   if name in contacts:
#     info = contacts[name]
#     print("Name: " + name)
#     print("Phone: " + info["phone"])
#     print("City: " + info["city"])
#   else:
#     print(name + " not found in contacts.")

# def delete_contact(name):
#   if name in contacts:
#     del contacts[name]
#     print(name + " deleted.")
#   else:
#     print(name + " not found.")
#     find_contact("Sara")
#     delete_contact("Ahmed")

# country = {
#     "name": "Denmark",
#     "capital": "Copenhagen",
#     "population": 5800000,
#     "language": "Danish"
# }

# for key, value in country.items():
#     print(key + ": " + str(value))





