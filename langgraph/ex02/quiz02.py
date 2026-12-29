messages =[
    {"type":"ai","tool_name":"multiply","tool_id":"a123","args":"a=3, b=4"}, #ai 가 툴 호출 예정
    {"type":"tool","content":"12", "id":"a123"}, #툴 실행 결과 확인
    {"type":"ai","tool_name":"multiply","tool_id":"a456","args":"a=12, b=2"}, #ai 가 툴 호출 예정
    #{"type":"tool","content":"툴 횟수 제한 에러발생", "id":"a456", "status":"error"}, #실패 : 툴 실행 결과 확인
    {"type":"tool","content":"24", "id":"a456"}, #성공 : 툴 실행 결과 확인
    {"type":"ai","content":"모두 성공 ai 추론 결과 - 3*4*2=24 입니다"}
]
def split_work(messages):
    status, answer, done, not_done = "","",[],[]
    requests = {}
    for m in messages:
        if m["type"] == "ai" and "tool_name" in m:
            requests[m["tool_id"]] = f"{m["tool_name"]}({m["args"]})"
    print( requests )

    print("--- tools ---")
    for m in messages:
        if m["type"] == "tool":
            call = requests.get(m["id"], "?")
            print(call, m.get("status", "success"))

            if m.get("status"):
                not_done.append( call )
                status = "부분완료"
            else:
                status = "완료"
                done.append( f"{call} - {m["content"]}" )
            print( status )
    if status == "완료":
        answer = messages[-1]["content"]
    else:
        answer = f"[완료된 작업] {done}\n[실행하지 못한 작업] {not_done}"

    return {"status":status, "answer":answer,"done":done, "not_done":not_done}

if __name__ == "__main__":
    print( split_work(messages) )