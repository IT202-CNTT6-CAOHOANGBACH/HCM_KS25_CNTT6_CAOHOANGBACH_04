def menu():
    print('='*60)
    print("""
1.Hiện thi danh sách hóa đơn
2.Lập hóa đơn mới tại quầy
3.Cập nhập thông tin hóa đơn
4.Hủy hóa đơn
5.Tìm kiếm hóa đơn
6.Thống kê phân loại doanh thu
7.Thoát             
""")
    print('='*60)

def validate(prompt:str,type:str ='str'):
    while True:
        user_input = input(prompt)
        if not user_input:
            print('ko dc để trống')
            continue
        
        if type =='int':
            try:
                user = int(user_input)
                if user<0:
                    print('Phải lớn hơn 0')
                    continue
                return user
            except ValueError:
                print('Dữ liệu không hợp lệ')
                continue
        if type =='quantity':
            try:
                user = int(user_input)
                if user<1:
                    print('Phải lớn hơn hoặc bằng 1')
                    continue
                return user
            except ValueError:
                print('Dữ liệu không hợp lệ')
                continue
        
        return user_input

def validate_voucer(prompt:str,input_price,input_quantity,type:str ='str'):
    while True:
        user_input = input(prompt)
        if not user_input:
            print('ko dc để trống')
            continue
        
        if type =='voucher':
            try:
                user = int(user_input)
                if user<0 or user>(input_price*input_quantity):
                    print('Phải lớn hơn 0 và ko dc lớn hơn giá trị tr thuế')
                    continue
                return user
            except ValueError:
                print('Dữ liệu không hợp lệ')
                continue
        return user_input

def show_products(list_products):
    if not list_products:
        print('danh sách rỗng')
        return
    print(f"{'ID':<10}{'Tên sản phẩm':<20}{'Gía':<10}{'số lượng':<10}{'giảm giá':<10}{'tổng tiền thanh toán':<40}{'Phân loại giá trị':<20}")
    for item in list_products:
        print(f"{(item.get('id')):<10}{(item.get('name')):<20}{(item.get('price')):<10}{(item.get('quantity')):<10}{(item.get('voucher')):<10}{(item.get('total')):<40}{(item.get('type')):<20}")

def type_products(input_total):
    if input_total<1000000:
        return "Nhỏ"
    elif input_total<5000000:
        return "Vừa"
    elif input_total<15000000:
        return "Lớn"
    else:
        return "Cao cấp"
    

def add_products(list_products):
    while True:
        input_id = validate('Mời nhập id sản phẩm')
        for i in list_products:
            if input_id == i.get('id'):
                print('mã id bị trùng')
                break
        else:
            print('Ko thấy id nào trùng')
            break
    input_name =validate('Mời nhập tên sản phẩm')
    input_price =validate('Mời nhập giá tiền sản phẩm','int')
    input_quantity= validate('Mời nhập số lượng sản phẩm','quantity')
    input_voucher =validate_voucer('Mời nhập số tiền giảm giá',input_price,input_quantity,'voucher')
    input_total = ((input_price*input_quantity)-input_voucher)*1.1
    input_type = type_products(input_total)
    
    new_products= {
        "id":input_id,
        'name': input_name,
        'price':input_price,
        'quantity':input_quantity,
        'voucher':input_voucher,
        'total':input_total,
        'type':input_type
        }
    list_products.append(new_products)
    print('Đã cập nhập xong sản phẩm')
    
def uppdate_products(list_products):
    input_id = validate('Mời nhập id sản phẩm')
    for i in list_products:
        if input_id == i.get('id'):
            print('mã id dc tìm thấy tiến hành cập nhâp')
            i['price'] =validate('Mời nhập giá tiền sản phẩm','int')
            i['quantity'] =validate('Mời nhập số lượng sản phẩm','quantity')
            i['voucher'] =validate_voucer('Mời nhập số tiền giảm giá',i['price'],i['quantity'],'voucher')
            i['total']= ((i['price']*i['quantity'])-i['voucher'])*1.1
            i['type']=type_products(i['total'])
            print('Đã cập nhập xong đơn hàng')
            return
    else:
        print('Ko thấy id nào trùng')
        return
    
def delete_products(list_products):
    input_id = validate('Mời nhập id sản phẩm cần xóa')
    for i in list_products:
        if input_id == i.get('id'):
            print('mã id dc tìm thấy tiến hành xóa')
            list_products.remove(i)
            print('đã xóa sản phẩm')
            return
    else:
        print('Ko thấy id nào trùng')
        return

def search_products(list_products):
    input_values = validate('Mời nhập id sản phẩm cần tìm')
    display = []
    for i in list_products:
        if input_values == i.get('id') or input_values.strip().lower() in i.get('name').strip().lower():
            print('mã id hoặc tên dc tìm thấy')
            display.append(i)
            break
    if not display:
        print('Ko thấy id nào trùng')
        return
    else:
        print(display)

def show_type_products(list_products):
    small = 0
    medium = 0
    big= 0
    large= 0
    for i in list_products:
        if i.get('type')=='Nhỏ':
            small+=1
        elif i.get('type')=='Vừa':
            medium+=1
        elif i.get('type')=='Lớn':
            big+=1
        elif i.get('type') =='Cao cấp':
            large+=1
            
    print(f"Nhỏ:{small} Vừa:{medium} Lớn:{big} Cao cấp:{large}")
            
            
    
    

def main():
    list_products =[
        {"id":'HD001',
         'name':'ban phim co',
         'price':1800000,
         'quantity':2,
         'voucher':200000,
         'total':3740000,
         'type':'Lớn'
        }
    ]    
    while True:
        menu()
        choice = input('nhap lua chon: ')
        match choice:
            case '1':
                show_products(list_products)
                print()
            case '2':
                add_products(list_products)
                print()
            case '3':
                uppdate_products(list_products)
                print()
            case '4':
                delete_products(list_products)
                print()
            case '5':
                search_products(list_products)
                print()
            case '6':
                show_type_products(list_products)
                print()
            case '7':
                print('Thoat chuong trinh')
                print()
                return
            case _:
                print()
    
main()