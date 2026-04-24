import matplotlib.pyplot as plt

def inventory_management():

    inventory = {'Balo': 150, 'Tui xach': 80, 'Vali': 120}
    
   
    try:
        vi_da_qty = int(input("Nhập số lượng cho 'Vi da': "))
        inventory['Vi da'] = vi_da_qty
    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ! Mặc định gán là 0.")
        inventory['Vi da'] = 0

    if 'Balo' in inventory:
        inventory['Balo'] -= 30
        
    print("\nKho hàng hiện tại:", inventory)
    

    labels = list(inventory.keys())
    sizes = list(inventory.values())
    
    plt.figure(figsize=(7, 7))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
    plt.title("Tỷ trọng phần trăm các mặt hàng trong kho")
    plt.axis('equal')
    plt.show()

inventory_management()