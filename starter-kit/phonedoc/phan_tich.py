"""Mục 4.1: các hàm có sẵn của hệ thống cửa hàng PhoneDoc. Không sửa file này.

Mỗi máy là một dict, ví dụ {"ma_bao_hanh": "BH-305", "dong_may": "Galaxy", "pin": 80}.
n là số máy trong danh sách.
"""


def tim_may(ds_may, ma_bao_hanh):
    """Trả về chỉ số của máy có mã bảo hành ma_bao_hanh, không có thì trả None."""
    for i in range(len(ds_may)):
        if ds_may[i]["ma_bao_hanh"] == ma_bao_hanh:
            return i
    return None
"""Do phuc tap xau nhat: O(n)
        Danh sách được duyệt từ đầu đến cuối, số bước dựa trên số phần tử, nếu phần tử nằm cuối, ta phải tốn n bước để tìm"""

def loc_trung(ds_may):
    """Trả về list mã bảo hành, bỏ các mã bảo hành bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for may in ds_may:
        if may["ma_bao_hanh"] not in ket_qua:
            ket_qua.append(may["ma_bao_hanh"])
    return ket_qua
"""Do phuc tap xau nhat: O(n)
        Danh sách được duyệt từ đầu đến cuối, số bước dựa trên số phần tử, nếu phần tử nằm cuối, ta phải tốn n bước để tìm"""


def goi_het(ds_cho):
    """Gọi lần lượt từng máy ở đầu danh sách chờ vào bàn kỹ thuật cho đến khi hết máy."""
    da_goi = []
    while len(ds_cho) > 0:
        may = ds_cho.pop(0)
        da_goi.append(may["ma_bao_hanh"])
    return da_goi
"""Do phuc tap xau nhat: O(n)
        Danh sách được duyệt từ đầu đến cuối, số bước dựa trên số phần tử, nếu phần tử nằm cuối, ta phải tốn n bước để tìm"""