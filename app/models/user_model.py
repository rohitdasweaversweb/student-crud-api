from app.database.mongodb import database


user_collection = database["users"]

# Ek email ba ek phone diye duibar signup hobe na (database nijei atkabe)
user_collection.create_index("email", unique=True)
user_collection.create_index("phone", unique=True)


def user_helper(user) -> dict:
    # password kokhono response-e pathabo na
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "phone": user["phone"],
    }