"""
Module Calculator - Một module đơn giản để thực hiện các phép toán cơ bản
Tác giả: [Tên của bạn]
Ngày tạo: 2024
"""

def cong(a, b):
    """
    Thực hiện phép cộng hai số
    
    Tham số:
        a (int hoặc float): Số thứ nhất
        b (int hoặc float): Số thứ hai
    
    Trả về:
        int hoặc float: Tổng của a và b
    
    Ví dụ:
        >>> cong(5, 3)
        8
        >>> cong(2.5, 1.5)
        4.0
    """
    return a + b


def tru(a, b):
    """
    Thực hiện phép trừ hai số
    
    Tham số:
        a (int hoặc float): Số bị trừ
        b (int hoặc float): Số trừ
    
    Trả về:
        int hoặc float: Hiệu của a và b
    
    Ví dụ:
        >>> tru(10, 3)
        7
        >>> tru(5.5, 2.3)
        3.2
    """
    return a - b


def nhan(a, b):
    """
    Thực hiện phép nhân hai số
    
    Tham số:
        a (int hoặc float): Số thứ nhất
        b (int hoặc float): Số thứ hai
    
    Trả về:
        int hoặc float: Tích của a và b
    
    Ví dụ:
        >>> nhan(4, 5)
        20
        >>> nhan(2.5, 4)
        10.0
    """
    return a * b


def chia(a, b):
    """
    Thực hiện phép chia hai số
    
    Tham số:
        a (int hoặc float): Số bị chia
        b (int hoặc float): Số chia (phải khác 0)
    
    Trả về:
        float: Thương của a và b
    
    Ném ra:
        ValueError: Nếu b bằng 0
    
    Ví dụ:
        >>> chia(10, 2)
        5.0
        >>> chia(15, 4)
        3.75
        >>> chia(10, 0)
        ValueError: Không thể chia cho 0!
    """
    if b == 0:
        raise ValueError("Không thể chia cho 0!")
    return a / b


def luy_thua(co_so, so_mu):
    """
    Tính lũy thừa của một số
    
    Tham số:
        co_so (int hoặc float): Cơ số
        so_mu (int hoặc float): Số mũ
    
    Trả về:
        int hoặc float: Kết quả của co_so mũ so_mu
    
    Ví dụ:
        >>> luy_thua(2, 3)
        8
        >>> luy_thua(5, 2)
        25
        >>> luy_thua(2, -1)
        0.5
    """
    return co_so ** so_mu


def tinh_trung_binh(danh_sach):
    """
    Tính trung bình cộng của một danh sách các số
    
    Tham số:
        danh_sach (list): Danh sách các số (int hoặc float)
    
    Trả về:
        float: Trung bình cộng của các số trong danh sách
    
    Ném ra:
        ValueError: Nếu danh sách rỗng
        TypeError: Nếu danh sách chứa phần tử không phải số
    
    Ví dụ:
        >>> tinh_trung_binh([1, 2, 3, 4, 5])
        3.0
        >>> tinh_trung_binh([10.5, 20.3, 30.7])
        20.5
    """
    if not danh_sach:
        raise ValueError("Danh sách không được rỗng!")
    
    if not all(isinstance(x, (int, float)) for x in danh_sach):
        raise TypeError("Tất cả phần tử trong danh sách phải là số!")
    
    return sum(danh_sach) / len(danh_sach)


def tinh_giai_thua(n):
    """
    Tính giai thừa của một số nguyên dương
    
    Tham số:
        n (int): Số nguyên dương (n >= 0)
    
    Trả về:
        int: Giai thừa của n (n!)
    
    Ném ra:
        ValueError: Nếu n < 0
    
    Ví dụ:
        >>> tinh_giai_thua(5)
        120
        >>> tinh_giai_thua(0)
        1
    """
    if n < 0:
        raise ValueError("Giai thừa chỉ được định nghĩa cho số nguyên không âm!")
    if n == 0 or n == 1:
        return 1
    ket_qua = 1
    for i in range(2, n + 1):
        ket_qua *= i
    return ket_qua

