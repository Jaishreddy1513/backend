from fastapi import FastAPI,Depends
from database import Base,engine,get_db,Diary,Diarypage
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError,DataError
import random
import uuid
app = FastAPI()

Base.metadata.create_all(bind=engine)


class user(BaseModel):
    username : str
    useremail : str
    userpassword : str
    
class login(BaseModel):
    useremail : str
    userpassword : str
    

class notes(BaseModel):
    date:str
    note:str
    
class note_update(BaseModel):
    note:str


@app.post("/api/v1/resistor/")
def resistor(user:user,db:Session=Depends(get_db)):
    try:
        id=f"{uuid.uuid4()}"
        new_user = Diary(id=id,username=user.username,useremail=user.useremail,userpassword=user.userpassword)
        db.add(new_user)
        db.commit()
        return {
            "Status":200,
            "userid":id
        }
    except IntegrityError:
        return {
            "Status":403,
            "msg":"user email already exist"
        }

@app.post("/api/v1/login/")
def login(user:login,db:Session=Depends(get_db)):
    userdata=db.query(Diary).where(Diary.useremail==user.useremail).all()
    if len(userdata)==0:
        return {
            "Status":404,
            "msg":"User does not exist"
        }
    else:
        if userdata[0].userpassword == user.userpassword:
            return {
                "Status":201,
                "id":userdata[0].id
            }
        else:
            return {
                "Status":404,
            }
            
            
@app.get("/api/v1/book/{user_id}/")
def data_user(user_id:str,db:Session=Depends(get_db)):
    userdata=db.query(Diarypage).where(Diarypage.user_id==user_id).all()
    if userdata:
        out=[]
        for i in userdata:
            out.append({"date":i.date,"id":i.id,"note":i.note})
        return {
            "Status":201,
            "Result":out
        }
    else:
        return {
            "Status":404,
            "Result":"no data Found"
        }
    

@app.get("/api/v1/book/{user_id}/{notes_id}")
def data_user(user_id:str,notes_id:str,db:Session=Depends(get_db)):
    userdata=db.query(Diarypage).where(Diarypage.user_id==user_id,Diarypage.id==notes_id).first()
    if userdata:
        return {
            "Status":201,
            "Result":{"date":userdata.date,"id":userdata.id,"note":userdata.note}
        }
    else:
        return {
            "Status":404,
            "Result":"no data Found"
        }
        
@app.post("/api/v1/notes/{user_id}/")
def notes_day(notes:notes,user_id:str,db:Session=Depends(get_db)):
    try:
        id=f"{uuid.uuid4()}"
        new_notes = Diarypage(id=id,user_id=user_id,date=notes.date,note=notes.note)
        db.add(new_notes)
        db.commit()
        return {
            "Status":200,
            "msg":"your day has be saved"
        }
    except DataError:
        return {
            "Status":501,
            "msg":"invalid date"
        }
              
@app.patch("/api/v1/update_book/{user_id}/{notes_id}")
def data_user(user_id:str,notes_id:str,note_update:note_update,db:Session=Depends(get_db)):
    userdata=db.query(Diarypage).where(Diarypage.user_id==user_id,Diarypage.id==notes_id).first()
    if userdata:
        userdata.note=note_update.note
        db.commit()
        return{
            "Status":202,
            "msg":"saved"
        }
    else:
        return {
            "Status":404,
            "Result":"no data Found"
        }
        
@app.delete("/api/v1/login/delete/{user_id}")
def delete_user(user_id:str,db:Session=Depends(get_db)):
    userdata=db.query(Diary).where(Diary.id==user_id).first()
    # print(userdata)
    db.delete(userdata)
    db.commit()
    return{
            "Status":200,
            "msg":"user delete it successfully"
        }