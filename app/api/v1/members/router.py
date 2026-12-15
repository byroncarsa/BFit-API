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


