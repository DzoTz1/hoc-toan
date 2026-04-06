import streamlit as st

st.set_page_config(page_title="Toán 10 & Sinh học", layout="wide")

st.title("🧬 Trang Web Hỗ Trợ Học Toán 10 - Thực Hành Sinh")
st.markdown("---")

menu = st.sidebar.radio("Chọn nội dung:", ["Trang chủ", "Máy tính Di truyền", "Nguồn học liệu"])

if menu == "Trang chủ":
    st.header("Chào mừng bạn!")
    st.write("Trang web này giúp bạn kết nối các kiến thức Toán học lớp 10 vào bài thực hành Sinh học.")

elif menu == "Máy tính Di truyền":
    st.header("🧮 Công cụ tính xác suất Di truyền")
    p = st.number_input("Nhập tỷ lệ alen trội (ví dụ 0.5):", min_value=0.0, max_value=1.0, value=0.5)
    st.write(f"Tỷ lệ kiểu hình mang tính trạng trội dự kiến: **{p * 100}%**")

elif menu == "Nguồn học liệu":
    st.header("📚 Các trang web học Toán 10 uy tín")
    st.write("- [Khan Academy](https://vi.khanacademy.org/)")
    st.write("- [VietJack - Toán 10](https://vietjack.com/toan-lop-10/index.jsp)")
    st.write("- [Desmos (Vẽ đồ thị)](https://www.desmos.com/calculator)")
