"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    thong_bao = "Giá phải là số nguyên từ 1.000 đến 10.000.000"
    try:
        gia = int(str(text).strip())
    except ValueError:
        raise ValueError(thong_bao)
    if gia < 1000 or gia > 10000000:
        raise ValueError(thong_bao)
    prices.append(gia)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if len(prices) == 0 or k <= 0:
        return [], None
    if k > len(prices):
        ds_gan_nhat = prices[:]
    else:
        ds_gan_nhat = prices[-k:]
    tong = sum(ds_gan_nhat)
    trung_binh = tong // len(ds_gan_nhat)
    return ds_gan_nhat, trung_binh


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None
    gia_thap_nhat = prices[0]
    phien_mua_thap_nhat = 1
    lai_tot_nhat = 0
    phien_mua_tot_nhat = 0
    phien_ban_tot_nhat = 0

    for i in range(1, len(prices)):
        gia_hom_nay = prices[i]
        lai = gia_hom_nay - gia_thap_nhat
        # chỉ cập nhật khi lãi lớn hơn hẳn để giữ phiên bán sớm nhất
        if lai > lai_tot_nhat:
            lai_tot_nhat = lai
            phien_mua_tot_nhat = phien_mua_thap_nhat
            phien_ban_tot_nhat = i + 1
        # chỉ cập nhật giá thấp nhất khi nhỏ hơn hẳn để giữ phiên mua sớm nhất
        if gia_hom_nay < gia_thap_nhat:
            gia_thap_nhat = gia_hom_nay
            phien_mua_thap_nhat = i + 1

    if lai_tot_nhat <= 0:
        return None
    return (phien_mua_tot_nhat, phien_ban_tot_nhat, lai_tot_nhat)


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    ket_qua = []
    for n in sizes:
        ds_gia = make_big_prices(n)
        thoi_gian_giay = timeit.timeit(lambda: best_trade(ds_gia), number=number)
        thoi_gian_ms = (thoi_gian_giay / number) * 1000
        bo_nho = sys.getsizeof(ds_gia)
        ket_qua.append((n, thoi_gian_ms, bo_nho))
    return ket_qua
