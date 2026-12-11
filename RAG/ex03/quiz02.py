from quiz02_product import product_llm

MENU = { "1": "상품안내", "2": "가입심사", }

def router(choice):
    if choice == "1":
        return product_llm()
    elif choice == "2":
        return "가입심사 agent 연결"
    else:
        print("잘못된 선택입니다. 번호를 다시 입력해 주세요.")
        return "INVALID"
def main():
    while True:
        print("\n========== 보험 상담 메뉴 ==========")
        for no, name in MENU.items():

            print(f"  {no}. {name}")
        print("  exit 종료") 
        choice = input("선택 > ")
        result = router(choice)
        print( result )
        if choice == "exit":
            break
    print("상담을 종료합니다.")
if __name__ == "__main__":
    main()
