"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        try:
            chon = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if chon == "1":
            gia_nhap = input("Giá đóng cửa (đồng): ")
            try:
                tong_phien = add_price(prices, gia_nhap)
                print(f"Đã thêm phiên {tong_phien}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif chon == "2":
            k_nhap = input("Số phiên: ").strip()
            try:
                k = int(k_nhap)
                if k <= 0:
                    raise ValueError
            except ValueError:
                print("Lỗi: Số phiên phải là số nguyên dương")
                continue

            ds_gan_nhat, trung_binh = recent_average(prices, k)
            if trung_binh is None:
                print("Chưa có dữ liệu phiên nào.")
            else:
                chuoi_gia = []
                for g in ds_gan_nhat:
                    chuoi_gia.append(money(g))
                print(", ".join(chuoi_gia))
                print(f"Trung bình {len(ds_gan_nhat)} phiên: {money(trung_binh)}")

        elif chon == "3":
            ket_qua = best_trade(prices)
            if ket_qua is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                phien_mua, phien_ban, lai = ket_qua
                print(f"Mua phiên {phien_mua}, bán phiên {phien_ban}: lãi {money(lai)} mỗi cổ phiếu.")

        elif chon == "4":
            ket_qua_do = benchmark(SIZES)
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            ms_truoc = None
            for n, ms, byte in ket_qua_do:
                if ms_truoc is not None and ms_truoc > 0:
                    he_so = ms / ms_truoc
                    print(f"{n} | {ms:.2f} (x{he_so:.1f}) | {byte}")
                else:
                    print(f"{n} | {ms:.2f} | {byte}")
                ms_truoc = ms

        elif chon == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
