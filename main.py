print("=== TẠO THẺ GIỚI THIỆU ===\n")

ho_ten = input("Họ và tên: ").strip().title()
nam_sinh = int(input("Năm sinh: "))
thanh_pho = input("Thành phố: ").strip().title()
so_thich = input("Sở thích: ").strip()

nam_hien_tai = 2026
tuoi = nam_hien_tai - nam_sinh
so_ky_tu_ten = len(ho_ten)

print(f"""
{'='*30}
        THẺ GIỚI THIỆU
{'='*30}
Họ tên:     {ho_ten}
Tuổi:       {tuoi}
Thành phố:  {thanh_pho}
Sở thích:   {so_thich}
{'='*30}
""")
print(f"Xin chào {ho_ten}, rất vui được làm quen")