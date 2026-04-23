# To implement basic authentication and authorization using Python.
# a. To implement password-based authentication.

# b. To demonstrate the concept of Role Based Access Control (RBAC).

import hashlib 

user_db = {} 

def haash(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(user , password):
    if user in user_db :
        print("User already Exist") 
    else :
        user_db[user] = haash(password) 

def authenticate(user , password):
    if user not in user_db :
        print("User does not exist") 
        return False 
    if user_db[user] != haash(password)  :
        print("Invalid Credencials") 
        return False 
    print("Log in succesfully") 
    return True 

def authorize(user , password):
    # print("jkfvdsnv")
    if user not in user_db :
        print("User does not exist") 
        return False 
    if user_db[user] != haash(password)  :
        print("Invalid Credencials") 
        return False 
    if user[0] == 'a' :
        print("You are Authorize") 
        return True 
    print("You are not authorize") 
    return False 

user = input("Enter username : ") 
print(type(user))
password = input("Enter Password : ") 
register(user , password)
password = input("Enter password again : ") 
flag = authenticate(user , password)
print(flag)

if flag:
    authorize(user , password)
