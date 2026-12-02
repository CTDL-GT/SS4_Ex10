
def format_money(amount):
    # Trường hợp cơ sở: số tiền nhỏ hơn 1000 không cần tách nhóm.
    if amount < 0:
        return "-" + format_money(-amount)

    if amount < 1000:
        return str(amount)

    # Phần ghép: định dạng phần đầu rồi nối nhóm 3 chữ số cuối.
    first_part = amount // 1000
    last_part = amount % 1000

    if last_part < 10:
        last_text = "00" + str(last_part)
    elif last_part < 100:
        last_text = "0" + str(last_part)
    else:
        last_text = str(last_part)

    return format_money(first_part) + "." + last_text


def receipt_line(name, amount):
    clean_name = " ".join(name.split())

    if clean_name == "":
        clean_name = "Không rõ người nhận"

    return "Chuyển tiền cho " + clean_name + ": " + format_money(amount) + "đ"


if __name__ == "__main__":
    test_amounts = [0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000, -1500000]

    for amount in test_amounts:
        print(format_money(amount))

    print(receipt_line("  Nguyễn   Văn An  ", 1005000))
    print(receipt_line("   ", 20000))
