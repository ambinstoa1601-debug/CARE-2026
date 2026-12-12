#Indication des tupes ( list,valeur facultatif)
from typing import List, Optional
#Creation de l'applicaiton et renvoie des erreurs 
from fastapi import FastAPI, HTTPException
#Description de la forme des données
from pydantic import BaseModel


#Creation de l'application 
app = FastAPI()


#Forme des données
class User(BaseModel):
    id: int
    name: str
    age: float
    number: int


# Modèle pour la mise à jour partielle (PATCH) où tous les champs sont optionnels
class UserUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[float] = None
    number: Optional[int] = None


#Liste d'utilisateurs
users: List[User] = [
    User(id=1, name="Ali", age=16, number=2),
    User(id=3, name="Nomena ", age=14, number=1),

]


# Voir tout le mmonde 
@app.get("/users")
def get_users():
    return users

# Voir un utilisateur grace à son ID
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")



# POST : Ajouter un nouvel utilisateur
@app.post("/users", status_code=201)
def create_user(user: User):
    # Vérifier si l'ID existe déjà
    for u in users:
        if u.id == user.id:
            raise HTTPException(status_code=400, detail="Un utilisateur avec cet ID existe déjà")
    
    users.append(user)
    return {
        "message": "User created!!!!!",
        "user": user
    }



# PUT : Remplacer totalement un utilisateur existant
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for i, user in enumerate(users):
        if user.id == user_id:
            users[i] = updated_user
            return {
                "message": "Utilisateur remplacé avec succès",
                "user": updated_user
            }
    raise HTTPException(status_code=404, detail="User not found")



# Modifier un utilisateur
@app.patch("/users/{user_id}")
def patch_user(user_id: int, user_update: UserUpdate):
    for i, user in enumerate(users):
        if user.id == user_id:
            # Récupérer les données envoyées sans les valeurs non définies (None)
            update_data = user_update.model_dump(exclude_unset=True)
            
            # Créer un nouvel utilisateur avec les champs mis à jour
            updated_user = user.model_copy(update=update_data)
            users[i] = updated_user
            
            return {
                "message": "Utilisateur mis à jour partiellement",
                "user": updated_user
            }
    raise HTTPException(status_code=404, detail="User not found")



# DELETE : Supprimer un utilisateur
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for i, user in enumerate(users):
        if user.id == user_id:
            deleted_user = users.pop(i)
            return {
                "message": "User already deleted",
                "user": deleted_user
            }
    raise HTTPException(status_code=404, detail="User not found")

 