import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# 2. Tạo DataFrame

data = {
    "Ho_ten": ["Hoa", "Tuấn", "Lan", "My", "Minh",
               "Hùng", "Ngọc", "Phương", "An", "Bình"],

    "Chuyen_can": [9, 8, 10, 9, 7, 8, 9, 6, 7, 5],

    "Giua_ky": [8, 7, 8, 9, 6, 7, 8, 5, 4, 4],

    "Cuoi_ky": [9, 9, 8, 9, 8, 6, 7, 6, 5, 3]
}

df = pd.DataFrame(data)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.dataframe(df, use_container_width=True)

# 3. Tính điểm tổng kết

df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

st.subheader("BẢNG ĐIỂM SAU KHI TÍNH TỔNG KẾT")
st.dataframe(df, use_container_width=True)

# 4. Xếp loại sinh viên

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

print("BẢNG ĐIỂM VÀ XẾP LOẠI")
st.dataframe(df, use_container_width=True)

# 5. Thống kê

diem_tb = df["Tong_ket"].mean()

sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]

sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]

so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

print("Điểm trung bình của lớp:", round(diem_tb, 2))

print("Sinh viên cao nhất:")
print(sinh_vien_cao_nhat)

print("Sinh viên thấp nhất:")
print(sinh_vien_thap_nhat)

print("Số sinh viên đạt:", so_sinh_vien_dat)

# 6. Trực quan hóa dữ liệu

plt.figure(figsize=(10, 5))

plt.bar(df["Ho_ten"], df["Tong_ket"])

plt.title("BIEU DO DIEM TONG KET CUA 10 SINH VIEN")

plt.xlabel("Ho va ten sinh vien")

plt.ylabel("Diem tong ket")

plt.ylim(0, 10)

plt.xticks(rotation=45)

plt.show()
