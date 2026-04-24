def todo_list_app():
    tasks = []
    print("Ứng dụng To-do List")
    print("Nhập công việc của bạn (để trống và nhấn Enter để kết thúc):")
    
    # Nhập công việc
    while True:
        task = input("> ")
        if not task: # Dừng nếu người dùng không nhập gì
            break
        tasks.append(task)
        
    # In ra màn hình và ghi vào file
    with open("todo_list.txt", "w", encoding="utf-8") as file:
        print("\nDanh sách công việc của bạn:")
        for i, task in enumerate(tasks, 1):
            line = f"{i}. {task}"
            print(line)
            file.write(line + "\n")
            
    print("\nĐã lưu danh sách vào file todo_list.txt thành công!")


todo_list_app()