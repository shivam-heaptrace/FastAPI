from fastapi import FastAPI
from schemas import User

app = FastAPI()

users = [    
    {
        "name" : "admin-1", 
        "email" : "admin-1@example.com", 
        "age" : "29", 
        "role" : "admin"       
    },
    {
        "name" : "user-2", 
        "email" : "user-2@example.com", 
        "age" : "39", 
        "role" : "user"       
    },{
        "name" : "user-1", 
        "email" : "user-1@example.com", 
        "age" : "29", 
        "role" : "user"       
    },{
        "name" : "admin-3", 
        "email" : "admin-3@example.com", 
        "age" : "29", 
        "role" : "admin"       
    },    
]


@app.get("/filter_users")
def filter_users(role:str|None = None) -> list[User]:
    if role:
        return [user for user in users if user["role"].lower() == role.lower()]

    return users


@app.post("/create_user")
def create_user(user: User) -> list[User]:
    users.append(user)
    return users