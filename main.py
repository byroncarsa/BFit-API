# IMPORTACIONES
from typing import Annotated, TypeAlias
from fastapi import FastAPI, Path, Query, Body, status, HTTPException, Depends
# from pydantic import BaseModel, Field
from sqlmodel import Field, Session, SQLModel, create_engine, select, Relationship


# CREACION Y CONEXION DE BASE DE DATOS
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

# SessionDep = Annotated[Session, Depends(get_session)]
# Después de definir get_session()
SessionDep: TypeAlias = Annotated[Session, Depends(get_session)]

app = FastAPI(
    title="BFit", 
    description="Esta es una API para manejar pesos de usuarios", 
    version="1.0.0"
) 

@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    
    
# MODELOS USER
class UserBase(SQLModel):
    name: str = Field(index=True)
    email: str = Field(default=None, index=True)
    password_hashed: str = Field(default=None, index=True)
    created_at: str = Field(default=None, index=True)
    
class User(UserBase, table=True):
    # __tablename__ = "users"
    
    id: int | None = Field(default=None, primary_key=True)
    members: list["Member"] = Relationship(back_populates="Member")

class UserPublic(UserBase):
    id: int

class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    name: str = None
    email: str = None
    password_hashed: str = None
    created_at: str = None
    
    
# MODELOS MEMBER
class MemberBase(SQLModel):
    name: str = Field(index=True)
    birth_date: str = Field(default=None, index=True)
    height: float = Field(default=None, index=True)
    target_weight: float = Field(default=None, index=True)
    
class Member(MemberBase, table=True):
    # __tablename__ = "members"
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    
    user: User = Relationship(back_populates="members")
    weights: list["Weight"] = Relationship(back_populates="member")

class MemberPublic(MemberBase):
    id: int
    user_id: int

class MemberCreate(MemberBase):
    user_id: int = Field(gt=0)

class MemberUpdate(MemberBase):
    name: str = None
    birth_date: str = None
    height: float = None
    target_weight: float = None
    
    
# MODELOS WEIGHT
class WeightBase(SQLModel):
    weight: float = Field(index=True)
    date: str = Field(default=None, index=True)
    
class Weight(WeightBase, table=True):
    # __tablename__ = "weights"
    
    id: int | None = Field(default=None, primary_key=True)
    member_id: int = Field(foreign_key="member.id", index=True)

    member: Member = Relationship(back_populates="weights")

class WeightPublic(WeightBase):
    id: int
    member_id: int

class WeightCreate(WeightBase):
    member_id: int = Field(gt=0)

class WeightUpdate(WeightBase):
    weight: float = None
    date: str = None


# CRUD USER
# Create User
@app.post("/users/", response_model=UserPublic, tags=["Users"], status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, session: SessionDep):
    db_user = User.model_validate(user)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


# Read Users
@app.get("/users/", tags=["Users"], response_model=list[UserPublic])
def read_users(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    users = session.exec(select(User).offset(offset).limit(limit)).all()
    return users


# Read Id User
@app.get("/users/{user_id}", tags=["Users"], response_model=UserPublic)
def read_user(
    user_id: Annotated[int, Path(title="Id of user to find", ge=1)], 
    session: SessionDep
):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# Update User
@app.patch("/users/{user_id}", tags=["Users"], response_model=UserPublic)
def update_user(
    user_id: Annotated[int, Path(title="El id del usuario a editar", ge= 1)], 
    user: UserUpdate,
    session: SessionDep
):  
    user_db = session.get(User, user_id)
    if not user_db:
        raise HTTPException(status_code=404, detail="User not found")
    user_data = user.model_dump(exclude_unset=True)
    user_db.sqlmodel_update(user_data)
    session.add(user_db)
    session.commit()
    session.refresh(user_db)
    return user_db


# Delete User
@app.delete("/users/{user_id}", tags=["Users"])
def delete_user(user_id: int, session: SessionDep):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return {"ok": True}


# CRUD MEMBER
# Create Member
@app.post("/members/", response_model=MemberPublic, tags=["Members"], status_code=status.HTTP_201_CREATED)
def create_member(member: MemberCreate, session: SessionDep):
    db_member = Member.model_validate(member)
    session.add(db_member)
    session.commit()
    session.refresh(db_member)
    return db_member


# Read Members
@app.get("/members/", tags=["Members"], response_model=list[MemberPublic])
def read_members(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    members = session.exec(select(Member).offset(offset).limit(limit)).all()
    return members


# Read Id Member
@app.get("/members/{member_id}", tags=["Members"], response_model=MemberPublic)
def read_member(
    member_id: Annotated[int, Path(title="Id of member to find", ge=1)], 
    session: SessionDep
):
    member = session.get(Member, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member


# Update Member
@app.patch("/members/{member_id}", tags=["Members"], response_model=MemberPublic)
def update_member(
    member_id: Annotated[int, Path(title="El id del member a editar", ge= 1)], 
    member: MemberUpdate,
    session: SessionDep
):  
    member_db = session.get(Member, member_id)
    if not member_db:
        raise HTTPException(status_code=404, detail="User not found")
    member_data = member.model_dump(exclude_unset=True)
    member_db.sqlmodel_update(member_data)
    session.add(member_db)
    session.commit()
    session.refresh(member_db)
    return member_db


# Delete Member
@app.delete("/members/{member_id}", tags=["Members"])
def delete_member(member_id: int, session: SessionDep):
    member = session.get(Member, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    session.delete(member)
    session.commit()
    return {"ok": True}


# CRUD WEIGHT
# Create Weight
@app.post("/weights/", response_model=WeightPublic, tags=["Weight"], status_code=status.HTTP_201_CREATED)
def create_user(weight: WeightCreate, session: SessionDep):
    db_weight = Weight.model_validate(weight)
    session.add(db_weight)
    session.commit()
    session.refresh(db_weight)
    return db_weight


# Read Weight
@app.get("/weights/", tags=["Weight"], response_model=list[WeightPublic])
def read_weights(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    weights = session.exec(select(Weight).offset(offset).limit(limit)).all()
    return weights


# Read Id Weight
@app.get("/weights/{weight_id}", tags=["Weight"], response_model=WeightPublic)
def read_weight(
    weight_id: Annotated[int, Path(title="Id of weight to find", ge=1)], 
    session: SessionDep
):
    weight = session.get(Weight, weight_id)
    if not weight:
        raise HTTPException(status_code=404, detail="Weight not found")
    return weight


# Update Weight
@app.patch("/weights/{weight_id}", tags=["Weight"], response_model=WeightPublic)
def update_weight(
    weight_id: Annotated[int, Path(title="El id del weight a editar", ge= 1)], 
    weight: WeightUpdate,
    session: SessionDep
):  
    weight_db = session.get(Weight, weight_id)
    if not weight_db:
        raise HTTPException(status_code=404, detail="User not found")
    weight_data = weight.model_dump(exclude_unset=True)
    weight_db.sqlmodel_update(weight_data)
    session.add(weight_db)
    session.commit()
    session.refresh(weight_db)
    return weight_db


# Delete Weight
@app.delete("/weights/{weight_id}", tags=["Weight"])
def delete_weight(weight_id: int, session: SessionDep):
    weight = session.get(Weight, weight_id)
    if not weight:
        raise HTTPException(status_code=404, detail="Weight not found")
    session.delete(weight)
    session.commit()
    return {"ok": True}