import db_test
from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field

class ActionItem(BaseModel):
    owner : str = Field(description="담당자 이름. 메모에 없으면 '미정'")
    task :str = Field(description="해야 할 일")
    due : date | None = Field(None, description="마감일 YYYY-MM-DD. 없으면 null")
class Minutes(BaseModel):
    title:str = Field(description="회의 종류. 예:주간회의, 고객사 미팅, 회고")
    meeting_date:date = Field(description="회의 날짜 YYYY-MM-DD. 연도가 없으면 올해")
    
    attendees:list[str] = Field(description="참석자 이름 목록. '전원'이면 ['팀원 전원']")
    summary:str = Field(description="회의 내용 한 문장 요약")
    
    decisions:list[str] = Field(description="확정된 결정 사항 목록")
    action_items:list[ActionItem] = Field(description="담다자별 할 일 목록")

db = db_test.SessionLocal()
def save_minutes_to_db( minutes : Minutes ):
    print("--- save ---")
    #print(minutes)
    data = minutes.model_dump( mode="json" )
    #data['meeting_date'] = minutes.meeting_date
    print( data )
    
    save_data = db_test.MinutesTable( **data )
    print("--- save_data ---")
    print( save_data )
    print( save_data.id )
    
    db.add( save_data )
    db.commit()
    db.refresh( save_data )

    print("---저장 후 save_data ---")
    print( save_data.id )

if __name__ == "__main__":
    row = Minutes(
        title="연습회의" ,
        meeting_date = date(2026,12,2),
        attendees = ["김부장", "고대리"],
        summary ="오늘의 회의 요약",
        decisions = ["회의에서 정해진것","장애 원인은 로그분석으로 확인"],
        action_items =[{"owner":"김부장","task":"1로그분석","due":"2026-12-02"}]
    )
    #print( row )
    save_minutes_to_db( row )
    