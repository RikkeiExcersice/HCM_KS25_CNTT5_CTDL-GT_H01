"""Mục 4.3 và 4.4: danh sách lịch bảo hành trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichBaoHanh:
    def __init__(self):
        self.ds_bao_hanh = []              # mã bảo hành theo thứ tự đặt trong lịch bảo hành
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_bao_hanh(self, ma_bao_hanh):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã bảo hành vào cuối danh sách, ghi ("dat", ma_bao_hanh).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_bao_hanh.append(ma_bao_hanh)
        self._lich_su.push(("dat", ma_bao_hanh))
        self._lam_lai()

    def huy_bao_hanh(self, ma_bao_hanh):
        if ma_bao_hanh not in self.ds_bao_hanh:
            return False
        vi_tri = self.ds_bao_hanh.index(ma_bao_hanh)
        self.ds_bao_hanh.pop(vi_tri)
        self._lich_su.push(("huy", ma_bao_hanh, vi_tri))
        self._lam_lai()
        return True


    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
            ma = thao_tac[1]
            self.ds_bao_hanh.pop()
        else:
            ma = thao_tac[1]
            vi_tri = thao_tac[2]
            self.ds_bao_hanh.insert(vi_tri, ma)
        self._lam_lai.push(thao_tac)
        return ma
    


    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            ma = thao_tac[1]
            self._lich_su.append(ma)
            self._lich_su.push(("dat",ma))
        else:
            ma = thao_tac[1]
            vi_tri = thao_tac[2]
            self.ds_bao_hanh.pop(vi_tri)
            self._lich_su.push(("huy",ma, vi_tri))
        return ma
        
