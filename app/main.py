from fastapi import FastAPI, Query, Path, HTTPException, Body
from app.database import user_collection  
from app.models import UserModel
from bson import ObjectId


app = FastAPI()  

@app.get("/")
async def read_root():
    return {"message": "API FastAPI + MongoDB funcionando!"}

@app.get("/test-mongo")
async def test_mongo():
    count = await user_collection.count_documents({})
    return {"user_count": count}

@app.post("/users", status_code=201)
async def create_user(user: UserModel):
    # verifica se email já existe
    if await user_collection.find_one({"email": user.email}):
        raise HTTPException(status_code=409, detail="Email já cadastrado")
    
    user_dict = user.dict()
    result = await user_collection.insert_one(user_dict)
    user_dict["_id"] = str(result.inserted_id)
    return user_dict

@app.get("/users")
async def list_users(
    q: str = Query(None, description="Busca por nome"),
    min_age: int = Query(None, ge=0),
    max_age: int = Query(None, ge=0),
    is_active: bool = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1)
):
    query = {}

    if q:
        query["name"] = {"$regex": q, "$options": "i"} 

    if min_age is not None or max_age is not None:
        age_filter = {}
        if min_age is not None:
            age_filter["$gte"] = min_age
        if max_age is not None:
            age_filter["$lte"] = max_age
        query["age"] = age_filter

    if is_active is not None:
        query["is_active"] = is_active

    skip = (page - 1) * limit
    cursor = user_collection.find(query).sort("name", 1).skip(skip).limit(limit)
    users = []
    async for user in cursor:
        user["_id"] = str(user["_id"])
        users.append(user)

    return users 
    
@app.get("/users/{id}")
async def get_user(id: str = Path(..., description="ID do usuário")):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    
    user = await user_collection.find_one({"_id": ObjectId(id)})
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    user["_id"] = str(user["_id"])
    return user      

@app.put("/users/{id}")
async def update_user(
    id: str,
    user: UserModel = Body(...)
):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")

    existing_user = await user_collection.find_one({"_id": ObjectId(id)})
    if not existing_user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    email_user = await user_collection.find_one({"email": user.email, "_id": {"$ne": ObjectId(id)}})
    if email_user:
        raise HTTPException(status_code=409, detail="Email já cadastrado para outro usuário")

    updated_data = user.dict()
    await user_collection.update_one({"_id": ObjectId(id)}, {"$set": updated_data})
    
    updated_user = await user_collection.find_one({"_id": ObjectId(id)})
    updated_user["_id"] = str(updated_user["_id"])
    return updated_user     

@app.delete("/users/{id}", status_code=204)
async def delete_user(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    
    result = await user_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    return None     