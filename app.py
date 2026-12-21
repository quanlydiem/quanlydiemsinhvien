
import streamlit as st
import pandas as pd

# TAO TIEU DE WEB APP

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# YEU CAU 1: TAO DANH SACH SINH VIEN

tieude = ("Họ và tên", "Điểm chuyên cần", "Điểm giữa kỳ", "Điểm cuối kỳ")

nguoi1 = ["Nguyễn Xuân Lan", 8, 7, 8]
nguoi2 = ["Huỳnh Thị Hoa", 9, 7, 7]
nguoi3 = ["Hà Thúy Xuân", 7, 8, 9]
nguoi4 = ["Nguyễn Vũ Nhật Hạ", 8, 4, 7]
nguoi5 = ["Nguyễn Thị Hồng Loan", 9, 9, 9]
nguoi6 = ["Ngô Đình Nam", 6, 5, 6]
nguoi7 = ["Huỳnh Hiểu Minh", 7, 6, 5]
nguoi8 = ["Trà Phương Linh", 8, 8, 8]
nguoi9 = ["Lâm Văn Hùng", 5, 4, 3]
nguoi10 = ["Phạm Xuân Mai", 9, 8, 10]

ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5,
      nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]

df = pd.DataFrame(ds, columns=tieude)

# YEU CAU 2: TINH DIEM TONG KET

tongket = []

for item in ds:
    dtb = (2*item[1] + 3*item[2] + 5*item[3])/10
    tongket.append(dtb)

df["Tổng kết"] = tongket

# YEU CAU 3: XEP LOAI SINH VIEN

xeploai = []

for dtb in tongket:
    if dtb >= 8.5:
        xeploai.append("Giỏi")
    elif dtb >= 7:
        xeploai.append("Khá")
    elif dtb >= 5:
        xeploai.append("Trung bình")
    else:
        xeploai.append("Yếu")

df["Xếp loại"] = xeploai

# YEU CAU 4: HIEN THI BANG DIEM

st.subheader("1. BẢNG ĐIỂM SINH VIÊN")

st.dataframe(df, hide_index=True)

# THONG KE DIEM TRUNG BINH

st.subheader("2. THỐNG KÊ KẾT QUẢ")

st.write("Điểm trung bình của lớp:", sum(tongket)/10)

# TIM DIEM CAO NHAT

caonhat = tongket[0]

for dtb in tongket:
    if dtb > caonhat:
        caonhat = dtb

for i in range(10):
    if tongket[i] == caonhat:
        st.write("Sinh viên có điểm cao nhất:", ds[i][0])
        st.write("Điểm tổng kết:", caonhat)

# TIM DIEM THAP NHAT

thapnhat = tongket[0]

for dtb in tongket:
    if dtb < thapnhat:
        thapnhat = dtb

for i in range(10):
    if tongket[i] == thapnhat:
        st.write("Sinh viên có điểm thấp nhất:", ds[i][0])
        st.write("Điểm tổng kết:", thapnhat)

# DEM SO SINH VIEN DAT

dem = 0

for dtb in tongket:
    if dtb >= 5:
        dem = dem + 1

st.write("Số sinh viên đạt:", dem)

# YEU CAU 5: CHON SINH VIEN

st.subheader("3. TRA CỨU ĐIỂM SINH VIÊN")

chon = st.selectbox("Chọn sinh viên:", df["Họ và tên"])

for i in range(10):
    if ds[i][0] == chon:
        st.write("Họ và tên:", ds[i][0])
        st.write("Điểm chuyên cần:", ds[i][1])
        st.write("Điểm giữa kỳ:", ds[i][2])
        st.write("Điểm cuối kỳ:", ds[i][3])
        st.write("Điểm tổng kết:", tongket[i])
        st.write("Xếp loại:", xeploai[i])

# YEU CAU 6: VE BIEU DO COT

st.subheader("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")

bieudo = pd.DataFrame({
    "Điểm tổng kết": tongket
}, index=df["Họ và tên"])

st.bar_chart(bieudo, horizontal=True)

# THONG TIN NGUOI TAO

st.caption("Người tạo: Nguyễn Thị Minh Ánh")
st.caption("MSSV: 049308008357")
