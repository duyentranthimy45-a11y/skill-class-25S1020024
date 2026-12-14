HOC_PHI = 10000 * (4 + 1)

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_luong = len(item["ds_sv"])
        print(
            f"Mã lớp: {item['ma']} | Tên lớp: {item['ten']} | "
            f"Đã đăng ký: {so_luong}/{item['si_so']}"
        )
    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    obj_cu = None
    obj_moi = None
    for item in lop:
        if item["ma"] == lop_cu:
            obj_cu = item
        if item["ma"] == lop_moi:
            obj_moi = item

    if obj_cu is None or obj_moi is None:
        return False

    obj_cu["ds_sv"].remove(ma_sv)
    obj_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
