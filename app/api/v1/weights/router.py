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