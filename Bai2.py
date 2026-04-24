import string

def text_analyzer():
    text = input("Nhập đoạn văn bản: ")
    
    # Loại bỏ dấu câu cơ bản và chuyển thành chữ thường
    for punctuation in string.punctuation:
        text = text.replace(punctuation, "")
    
    # Tách thành danh sách các từ
    words = text.lower().split()
    
    if not words:
        print("Không có từ nào được nhập.")
        return

    # Đếm tổng số từ
    total_words = len(words)
    print(f"Tổng số từ: {total_words}")
    

    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    
    max_count = max(word_counts.values())
    
    if max_count == 1:
        print("Mỗi từ chỉ xuất hiện 1 lần.")
    else:
        most_frequent_word = max(word_counts, key=word_counts.get)
        print(f"Từ xuất hiện nhiều nhất: '{most_frequent_word}' (xuất hiện {max_count} lần)")


text_analyzer()