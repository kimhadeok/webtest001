def print_gugudan():
    # 2단부터 9단까지 전체 구구단을 출력합니다.
    for i in range(2, 10):
        print(f"--- {i}단 시작 ---")
        for j in range(1, 10):
            # i * j:2d는 결과값을 2자리로 맞춰서 정렬이 깔끔하게 보이도록 합니다.
            print(f"{i} x {j} = {i * j:2d}")
        print()  # 단이 끝날 때마다 빈 줄을 출력하여 구분합니다.

#if __name__ == "__main__":
print_gugudan()
