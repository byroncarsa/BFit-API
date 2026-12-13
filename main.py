import os
from datetime import datetime
from fastapi import FastAPI, Query, Body, HTTPException, Path, status, Depends
from pydantic import BaseModel, Field, field_validator, EmailStr, ConfigDict
from typing import Optional, List, Union, Literal, Annotated
from math import ceil
from sqlalchemy import create_engine, Integer, String, Float, Text, DateTime, select, func, UniqueConstraint, ForeignKey, Table, Column
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase, Mapped, mapped_column, relationship, selectinload, joinedload
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./bfit.db")


engine_kwargs = {}
if DATABASE_URL.startswith("sqlite"):
    engine_kwargs["connect_args"] = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, echo=True, future=True, **engine_kwargs)

SessionLocal = sessionmaker(
    bind=engine, autoflush=False, autocommit=False, class_=Session)


class Base(DeclarativeBase):
    pass


class MemberORM(Base):
    __tablename__ = "members"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    birth_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    height: Mapped[float] = mapped_column(Float, nullable=False)
    target_weight: Mapped[float] = mapped_column(Float, nullable=False)
    
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    user: Mapped["UserORM"] = relationship(back_populates="members")
    weights: Mapped[list["WeightORM"]] = relationship(back_populates="member")
    

class WeightORM(Base):
    __tablename__ = "weights"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    weight: Mapped[float] = mapped_column(Float, nullable=False)
    measured_on: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    member_id: Mapped[int] = mapped_column(ForeignKey("members.id"), index=True)
    member: Mapped["MemberORM"] = relationship(back_populates="weights")


class UserORM(Base):
    __tablename__ = "users"
    __table_args__ = (UniqueConstraint("email", name="unique_user_email"),)
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    email: Mapped[str] = mapped_column(String(100), nullable=False)
    password_hashed: Mapped[str] = mapped_column(String(225), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    members: Mapped[list["MemberORM"]] = relationship(back_populates="user")
   

Base.metadata.create_all(bind=engine)  # dev

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app = FastAPI(
    title="BFit", 
    description="Esta es una API para manejar pesos de usuarios", 
    version="1.0.0"
) 


# MODELOS USER ANTIGUOS
class UserBase(BaseModel):
    name: str = Field(index=True)
    email: str = Field(default=None, index=True)
    password_hashed: str = Field(default=None, index=True)
    created_at: datetime = Field(default=None, index=True)
    model_config = ConfigDict(from_attributes=True)
    
    
class UserPublic(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
    
    
class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    name: str = None
    email: str = None
    password_hashed: str = None
    created_at: datetime = None
    
    
# # MODELOS MEMBER
# class MemberBase(BaseModel):
#     name: str = Field(index=True)
#     birth_date: str = Field(default=None, index=True)
#     height: float = Field(default=None, index=True)
#     target_weight: float = Field(default=None, index=True)
    
    
# class MemberPublic(MemberBase):
#     id: int
#     user_id: int

# class MemberCreate(MemberBase):
#     user_id: int = Field(gt=0)

# class MemberUpdate(MemberBase):
#     name: str = None
#     birth_date: str = None
#     height: float = None
#     target_weight: float = None
    
    
# # MODELOS WEIGHT
# class WeightBase(BaseModel):
#     weight: float = Field(index=True)
#     date: str = Field(default=None, index=True)
    

# class WeightPublic(WeightBase):
#     id: int
#     member_id: int

# class WeightCreate(WeightBase):
#     member_id: int = Field(gt=0)

# class WeightUpdate(WeightBase):
#     weight: float = None
#     date: str = None


# CRUD USER
# Create User
@app.post("/users/", response_model=UserPublic, tags=["Users"], status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = UserORM(
        name = user.name,
        email = user.email,
        password_hashed = user.password_hashed,
        created_at = user.created_at
    )   
    
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409, detail="El correo ya existe intenta con otro"
        ) 
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al crear el usuario")
    

# Read Users
@app.get("/users/", tags=["Users"], response_model=list[UserPublic])
def read_users(
    db: Session = Depends(get_db),
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    
    statement = select(UserORM).order_by(UserORM.id).offset(offset).limit(limit)
    users = db.scalars(statement).all()
    return users
    
 

# Read Id User
@app.get("/users/{user_id}", tags=["Users"], response_model=UserPublic)
def read_user(
    user_id: Annotated[int, Path(title="Id of user to find", ge=1)], 
    db: Session = Depends(get_db)
):
    
    user_find = select(UserORM).where(UserORM.id == user_id)
    user = db.execute(user_find).scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    
    return UserPublic.model_validate(user, from_attributes=True)
    

# Update User
@app.put("/users/{user_id}", tags=["Users"], response_model=UserPublic)
def update_user(
    user_id: Annotated[int, Path(title="El id del usuario a editar", ge= 1)], 
    data: UserUpdate,
    db: Session = Depends(get_db)
):  
    
    user = db.get(UserORM, user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    updates = data.model_dump(exclude_unset=True)
    
    for key, value in updates.items():
        setattr(user, key, value)
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user


# Delete User
@app.delete("/users/{user_id}", tags=["Users"], status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.get(UserORM, user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(user)
    db.commit()
    return






# # CRUD MEMBER
# # Create Member
# @app.post("/members/", response_model=MemberPublic, tags=["Members"], status_code=status.HTTP_201_CREATED)
# def create_member(member: MemberCreate, session: SessionDep):
#     db_member = Member.model_validate(member)
#     session.add(db_member)
#     session.commit()
#     session.refresh(db_member)
#     return db_member


# # Read Members
# @app.get("/members/", tags=["Members"], response_model=list[MemberPublic])
# def read_members(
#     session: SessionDep,
#     offset: int = 0,
#     limit: Annotated[int, Query(le=100)] = 100
# ):
#     members = session.exec(select(Member).offset(offset).limit(limit)).all()
#     return members


# # Read Id Member
# @app.get("/members/{member_id}", tags=["Members"], response_model=MemberPublic)
# def read_member(
#     member_id: Annotated[int, Path(title="Id of member to find", ge=1)], 
#     session: SessionDep
# ):
#     member = session.get(Member, member_id)
#     if not member:
#         raise HTTPException(status_code=404, detail="Member not found")
#     return member


# # Update Member
# @app.patch("/members/{member_id}", tags=["Members"], response_model=MemberPublic)
# def update_member(
#     member_id: Annotated[int, Path(title="El id del member a editar", ge= 1)], 
#     member: MemberUpdate,
#     session: SessionDep
# ):  
#     member_db = session.get(Member, member_id)
#     if not member_db:
#         raise HTTPException(status_code=404, detail="User not found")
#     member_data = member.model_dump(exclude_unset=True)
#     member_db.sqlmodel_update(member_data)
#     session.add(member_db)
#     session.commit()
#     session.refresh(member_db)
#     return member_db


# # Delete Member
# @app.delete("/members/{member_id}", tags=["Members"])
# def delete_member(member_id: int, session: SessionDep):
#     member = session.get(Member, member_id)
#     if not member:
#         raise HTTPException(status_code=404, detail="Member not found")
#     session.delete(member)
#     session.commit()
#     return {"ok": True}


# # CRUD WEIGHT
# # Create Weight
# @app.post("/weights/", response_model=WeightPublic, tags=["Weight"], status_code=status.HTTP_201_CREATED)
# def create_user(weight: WeightCreate, session: SessionDep):
#     db_weight = Weight.model_validate(weight)
#     session.add(db_weight)
#     session.commit()
#     session.refresh(db_weight)
#     return db_weight


# # Read Weight
# @app.get("/weights/", tags=["Weight"], response_model=list[WeightPublic])
# def read_weights(
#     session: SessionDep,
#     offset: int = 0,
#     limit: Annotated[int, Query(le=100)] = 100
# ):
#     weights = session.exec(select(Weight).offset(offset).limit(limit)).all()
#     return weights


# # Read Id Weight
# @app.get("/weights/{weight_id}", tags=["Weight"], response_model=WeightPublic)
# def read_weight(
#     weight_id: Annotated[int, Path(title="Id of weight to find", ge=1)], 
#     session: SessionDep
# ):
#     weight = session.get(Weight, weight_id)
#     if not weight:
#         raise HTTPException(status_code=404, detail="Weight not found")
#     return weight


# # Update Weight
# @app.patch("/weights/{weight_id}", tags=["Weight"], response_model=WeightPublic)
# def update_weight(
#     weight_id: Annotated[int, Path(title="El id del weight a editar", ge= 1)], 
#     weight: WeightUpdate,
#     session: SessionDep
# ):  
#     weight_db = session.get(Weight, weight_id)
#     if not weight_db:
#         raise HTTPException(status_code=404, detail="User not found")
#     weight_data = weight.model_dump(exclude_unset=True)
#     weight_db.sqlmodel_update(weight_data)
#     session.add(weight_db)
#     session.commit()
#     session.refresh(weight_db)
#     return weight_db


# # Delete Weight
# @app.delete("/weights/{weight_id}", tags=["Weight"])
# def delete_weight(weight_id: int, session: SessionDep):
#     weight = session.get(Weight, weight_id)
#     if not weight:
#         raise HTTPException(status_code=404, detail="Weight not found")
#     session.delete(weight)
#     session.commit()
#     return {"ok": True}