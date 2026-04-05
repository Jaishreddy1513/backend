from sqlalchemy import create_engine,Column,Integer,String,ForeignKey,DATE
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL="sqlite:///textbase.db"
engine=create_engine(DATABASE_URL,echo=True)
sessionLocal=sessionmaker(autoflush=False,bind=engine,autocommit=False)
session=sessionLocal()





Base=declarative_base()

def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()




class Diary(Base):
    __tablename__="diarydata"
    
    id = Column(String,primary_key=True,index=True)
    username = Column(String(30),nullable=False)
    useremail = Column(String,unique=True,index=True)
    userpassword = Column(String,nullable=False)
    
    
class Diarypage(Base):
    __tablename__="diarypage"
    
    id = Column(String,primary_key=True,index=True)
    user_id = Column(String,ForeignKey(Diary.id,ondelete="CASCADE"),nullable=False)
    date=Column(DATE)
    note = Column(String)