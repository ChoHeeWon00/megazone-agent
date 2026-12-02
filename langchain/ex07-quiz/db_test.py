import copy
from datetime import date, datetime
from sqlalchemy import JSON, Date, DateTime, Integer, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

DATEBASE_URL = "mysql+pymysql://root:mysql@localhost:3306/fastapi"
engine = create_engine(
    DATEBASE_URL, echo=False
)
class Base( DeclarativeBase ):
    pass

class Minutes(Base):
    __tablename__ = "minutes"

    id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title : Mapped[str] = mapped_column(String(100)) # 회의 이름 예) 주간회의
    meeting_date : Mapped[date] = mapped_column(Date) # 회의 날짜 2026-12-02
    attendees : Mapped[list] = mapped_column(JSON) # 참석자 목록 예)["김팀장","이대리"]
    summary : Mapped[str] = mapped_column(Text) # 한줄 요약
    decisions : Mapped[list] = mapped_column(JSON) # 정해진 일 목록
    action_items : Mapped[list] = mapped_column(JSON) # 할일 목록[{owner, task, due},{},,,]
    create_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now) #생성 날짜
MinutesTable = Minutes

SessionLocal = sessionmaker(autoflush=False, bind=engine)

def create_table():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    create_table()
    print("--테이블 확인--")
    print( list( Base.metadata.tables.keys()) )

    db = SessionLocal()
    try:
        row = MinutesTable(
            title="연습회의" ,
            meeting_date = date(2026,12,2),
            attendees = ["김부장", "고대리"],
            summary ="오늘의 회의 요약",
            decisions = ["회의에서 정해진것","장애 원인은 로그분석으로 확인"],
            action_items =[{"owner":"김부장","task":"로그분석","due":None}]
        )
        print("저장 전 id 확인 : ", row.id)
        #db.add( row )
        #db.commit()
        #db.refresh( row )
        print("저장 후 id 확인 : ", row.id)

        all_rows = db.query(MinutesTable).all()
        print("-- 목록 불러오기 --")
        print(len(all_rows), type(all_rows), type(all_rows[0]) )

        found = db.get(MinutesTable, 1)
        print( found )
        print( found.id )
        print( found.title )

        same = db.query(MinutesTable) \
                .filter(MinutesTable.title == "연습회의").first()
        print( same.summary )
        
    except:
        pass
    finally:
        db.close()