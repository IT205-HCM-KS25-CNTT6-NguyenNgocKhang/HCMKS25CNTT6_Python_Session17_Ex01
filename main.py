raw_logs = []
processed_logs = []

def load_logs():
    global raw_logs
    print("--- NẠP DỮ LIỆU LOG ---")
    log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    table = str.maketrans("", "", "!@#$")
    clean_logs = log_input.translate(table)
    raw_logs = clean_logs.split(";")
    for i in range(len(raw_logs)):
        raw_logs[i] = raw_logs[i].strip()
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_logs():
    global processed_logs
    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    processed_logs = [
        log for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]
    print("--- LỌC CẢNH BÁO ---")
    if len(processed_logs) == 0:
        print("Không tìm thấy cảnh báo nguy hiểm.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print("-", log)

def mask_ip():
    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    if len(processed_logs) == 0:
        print("Chưa có dữ liệu cảnh báo để mã hóa.")
        return
    masked_logs = []
    for log in processed_logs:
        words = log.split()
        for i in range(len(words)):
            if "." in words[i]:
                ip_parts = words[i].split(".")
                if len(ip_parts) == 4:
                    words[i] = ".".join(ip_parts[:2]) + ".*.*"
        masked_logs.append(" ".join(words))
    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for i in range(len(masked_logs)):
        print(f"{i + 1}. {masked_logs[i]}")
    return masked_logs

def display_menu():
    print("\n============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")

def main():
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                load_logs()

            case "2":
                filter_logs()

            case "3":
                mask_ip()

            case "4":
                print("Đóng hệ thống thành công!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")

main()