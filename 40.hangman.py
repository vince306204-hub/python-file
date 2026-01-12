import random
import os

animal = ["dog", "cat", "cow", "lion", "tiger", "zebra", "elephant", "crocodile"]
fruit = ["apple", "banana", "melon", "pear", "kiwi", "watermelon", "mango", "strawberry"]

ranking = "ranking.txt"  # 랭킹 파일

def choose_word(category, difficulty):
    if category == "animal":
        words = animal
    else:
        words = fruit

    list = []
    if difficulty == "쉬움":
        for w in words:
            if len(w) <= 4:
                list.append(w)
    elif difficulty == "보통":
        for w in words:
            if 5 <= len(w) <= 6:
                list.append(w)
    else:  
        for w in words:
            if len(w) >= 7:
                list.append(w)

    return random.choice(list)


def hangman(answer):
    show = ["_" for _ in answer]
    tries = 6
    trash = []

    while tries > 0 and "_" in show:
        print("\n입력단어: ", " ".join(show))
        print(f"남은 시도: {tries}")
        print("이미 입력한 글자:", ", ".join(trash))
        guess = input("한 글자 입력: ").lower()

        if guess in trash:
            print("이미 입력한 글자입니다.")
            continue

        trash.append(guess)

        if guess in answer:
            print("맞았습니다!")
            for i in range(len(answer)):
                if answer[i] == guess:
                    show[i] = guess
        else:
            print("틀렸습니다!")
            tries -= 1

    if "_" not in show:
        print(f"축하합니다! 정답은 '{answer}'입니다!")
        score = tries * 10
        print(f"점수: {score}")
        name = input("이름을 입력하세요: ")
        save_ranking(score, name)
    else:
        print(f"실패했습니다. 정답은 '{answer}'였습니다.")


def save_ranking(score, name):
    with open(ranking, "a", encoding="utf-8") as f:
        f.write(f"{score},{name}\n")


def show_ranking():
    if not os.path.exists(ranking):
        print("랭킹 기록이 없습니다.")
        return

    with open(ranking, "r", encoding="utf-8") as f:
        lines = f.readlines()

    rankings = []
    for line in lines:
        line = line.strip()
        if line:
            s, n = line.split(",")
            rankings.append((int(s), n))

    rankings.sort(reverse=True)  
    print("\n랭킹")
    for i, (score, name) in enumerate(rankings[:10], 1):
        print(f"{i}위: {name} - {score}점")


def game(category, difficulty):
    answer = choose_word(category, difficulty)
    hangman(answer)


def menu():
    while True:
        print("\n=== 행맨 메뉴 ===")
        u = int(input("1.게임시작 2. 랭킹보기 3.도움말 4.관리자모드 5.종료: "))

        if u == 1:
            category = input("카테고리 선택 (animal / fruit): ").lower()
            difficulty = input("난이도 선택 (쉬움 / 보통 / 어려움): ")
            game(category, difficulty)
        elif u == 2:
            show_ranking()
        elif u == 3:
            print("도움말: 단어를 한 글자씩 맞혀서 완성하세요. 틀릴 때마다 남은 시도가 1 감소합니다. 남은 시도 ×10점이 최종 점수입니다.")
        elif u == 4:
            print("관리자모드 랭킹초기화")
        elif u == 5:
            print("게임 종료")
            break
        else:
            print("잘못된 선택입니다.")

menu()