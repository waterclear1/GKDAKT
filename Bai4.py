import random
import time

def mini_hangman():
    words = ["python", "apple", "river", "student", "computer"]
    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_attempts = 0
    max_attempts = 5
    
    start_time = time.time()
    
    print("--- Trò chơi đoán chữ cái ---")
    
    while wrong_attempts < max_attempts:
        # Hiển thị các chữ cái đã đoán đúng, các chữ chưa đúng thì in dấu '_'
        display_word = "".join([char if char in guessed_letters else "_" for char in secret_word])
        print(f"\nTừ bí mật: {display_word}")
        
        # Kiểm tra nếu đã đoán xong toàn bộ từ
        if "_" not in display_word:
            print("Chúc mừng! Bạn đã đoán đúng từ:", secret_word)
            break
            
        guess = input("Đoán một chữ cái: ").lower()
        
        # Validate đầu vào
        if len(guess) != 1 or not guess.isalpha():
            print("Vui lòng nhập đúng 1 chữ cái.")
            continue
            
        if guess in guessed_letters:
            print("Bạn đã đoán chữ này rồi!")
            continue
            
        guessed_letters.add(guess)
        
        # Xử lý kết quả đoán
        if guess not in secret_word:
            wrong_attempts += 1
            print(f"Sai rồi! Bạn còn {max_attempts - wrong_attempts} lượt.")
    else:
        print(f"\nGame Over! Từ bí mật là: {secret_word}")
        
    # Ghi nhận kết quả
    end_time = time.time()
    time_taken = round(end_time - start_time, 2)
    
    with open("game_log.txt", "a", encoding="utf-8") as f:
        f.write(f"Thời gian: {time_taken}s | Số lượt sai còn lại: {max_attempts - wrong_attempts}\n")
    print("Đã ghi log trò chơi vào game_log.txt")

mini_hangman()