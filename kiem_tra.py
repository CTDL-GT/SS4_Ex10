from dinh_dang_tien import format_money, receipt_line


def run_tests():
    print("KIEM TRA BAI 10")
    print("----------------")

    print("1. Kiem tra so duoi 1000")
    assert format_money(0) == "0"
    assert format_money(7) == "7"
    assert format_money(950) == "950"
    print("PASS")

    print("2. Kiem tra nhom co so 0 o dau")
    assert format_money(1005) == "1.005"
    assert format_money(1000005) == "1.000.005"
    print("PASS")

    print("3. Kiem tra so am")
    assert format_money(-1500000) == "-1.500.000"
    assert format_money(-999) == "-999"
    print("PASS")

    print("4. Kiem tra so tien lon")
    assert format_money(2500000000) == "2.500.000.000"
    print("PASS")

    print("5. Kiem tra ten nguoi nhan")
    assert receipt_line("  Nguyễn   Văn An  ", 1005000) == "Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"
    assert receipt_line("   ", 20000) == "Chuyển tiền cho Không rõ người nhận: 20.000đ"
    print("PASS")

    print("6. Kiem tra dong bien lai")
    assert receipt_line("Nguyễn Văn An", 45000) == "Chuyển tiền cho Nguyễn Văn An: 45.000đ"
    print("PASS")

    print("----------------")
    print("DA DAT CA 6 MUC KIEM TRA")


if __name__ == "__main__":
    run_tests()
