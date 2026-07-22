import streamlit as st
import pandas as pd
import numpy as np

# 1. ตั้งค่าหน้าเว็บหลัก
st.set_page_config(page_title="Civil Engineering Tools", page_icon="👷‍♂️", layout="wide")

# 2. สร้างเมนูด้านข้าง (Sidebar) สำหรับเลือกโปรแกรม
with st.sidebar:
    st.title("🛠️ เมนูเครื่องมือ (CE Tools)")
    app_mode = st.radio(
        "เลือกโปรแกรมที่คุณต้องการใช้งาน:",
        ["🏗️ คำนวณคานช่วงเดียว (Beam)", "🐚 วิเคราะห์การปรับปรุงดิน (Soil)"]
    )
    st.divider()

# ==========================================
# โปรแกรมที่ 1: คำนวณคานช่วงเดียว
# ==========================================
if app_mode == "🏗️ คำนวณคานช่วงเดียว (Beam)":
    st.title("🏗️ โปรแกรมคำนวณคานช่วงเดียว (Simply Supported Beam)")
    st.write("แอปพลิเคชันสำหรับคำนวณโมเมนต์ดัดสูงสุดและระยะแอ่นตัวของคาน ที่รับน้ำหนักแบบจุด (Point Load) ตรงกึ่งกลางคาน")

    st.latex(r"M_{max} = \frac{P \cdot L}{4}")
    st.latex(r"\Delta_{max} = \frac{P \cdot L^3}{48 \cdot E \cdot I}")
    st.divider()

    st.header("📥 ป้อนข้อมูลคาน (Input)")
    col1, col2 = st.columns(2)

    with col1:
        L = st.number_input("ความยาวคาน, L (เมตร)", min_value=1.0, value=5.0, step=0.5)
        P = st.number_input("น้ำหนักกระทำ, P (กิโลนิวตัน)", min_value=1.0, value=10.0, step=1.0)

    with col2:
        E = st.number_input("โมดูลัสยืดหยุ่น, E (GPa)", min_value=1.0, value=200.0, step=10.0)
        I = st.number_input("โมเมนต์ความเฉื่อย, I (cm^4)", min_value=1.0, value=1000.0, step=50.0)

    if st.button("🧮 คำนวณผลลัพธ์คาน"):
        P_N = P * 1000        
        E_Pa = E * 1e9        
        I_m4 = I * 1e-8       
        
        M_max = (P_N * L) / 4
        Deflection = (P_N * (L**3)) / (48 * E_Pa * I_m4)
        
        st.success("คำนวณสำเร็จ!")
        
        st.header("📊 ผลลัพธ์ (Output)")
        col3, col4 = st.columns(2)
        with col3:
            st.metric(label="โมเมนต์ดัดสูงสุด (M_max)", value=f"{M_max/1000:.2f} kN.m")
        with col4:
            st.metric(label="ระยะแอ่นตัวสูงสุด (Max Deflection)", value=f"{Deflection*1000:.2f} mm")

# ==========================================
# โปรแกรมที่ 2: วิเคราะห์กำลังดิน (ปูนขาว vs เปลือกหอย)
# ==========================================
elif app_mode == "🐚 วิเคราะห์การปรับปรุงดิน (Soil)":
    
    with st.sidebar:
        st.header("🎯 1. ตั้งค่ามาตรฐานเป้าหมาย")
        target_ucs = st.number_input("ค่า UCS เป้าหมายที่ต้องการ (kPa)", min_value=0.0, value=300.0, step=10.0)
        
        st.header("💰 2. ข้อมูลราคาวัสดุ")
        price_lime = st.number_input("ราคาปูนขาว (บาท/กก.)", min_value=0.1, value=3.5, stepเพื่อที่จะให้เปลือกหอยสามารถทำปฏิกิริยาและเกิดความแข็งแรงได้ใกล้เคียงกับปูนขาว (Lime) เราต้องนำเปลือกหอยไปผ่านกระบวนการเผา (Calcination) เพื่อเปลี่ยนแคลเซียมคาร์บอเนต ($CaCO_3$) ให้กลายเป็นควิกไลม์หรือปูนสุก ($CaO$) ก่อนครับ

ผมได้เพิ่ม **โมดูลประเมินอุณหภูมิการเผาเปลือกหอย** เข้าไปในโปรแกรมวิเคราะห์ดินให้แล้วครับ โดยโปรแกรมจะให้ผู้ใช้ลองปรับค่าอุณหภูมิ และจะวิเคราะห์ให้ทันทีว่าอุณหภูมินั้นเหมาะสมหรือไม่ (ป้องกันปัญหาเผาไม่สุก หรือเผาไฟแรงเกินไปจนเสื่อมสภาพ)

คุณสามารถก๊อปปี้โค้ดทั้งหมดนี้ไปวางทับในไฟล์ `app.py` ได้เลยครับ:

```python
import streamlit as st
import pandas as pd
import numpy as np

# 1. ตั้งค่าหน้าเว็บหลัก
st.set_page_config(page_title="Civil Engineering Tools", page_icon="👷‍♂️", layout="wide")

# 2. สร้างเมนูด้านข้าง (Sidebar) สำหรับเลือกโปรแกรม
with st.sidebar:
    st.title("🛠️ เมนูเครื่องมือ (CE Tools)")
    app_mode = st.radio(
        "เลือกโปรแกรมที่คุณต้องการใช้งาน:",
        ["🏗️ คำนวณคานช่วงเดียว (Beam)", "🐚 วิเคราะห์การปรับปรุงดิน (Soil)"]
    )
    st.divider()

# ==========================================
# โปรแกรมที่ 1: คำนวณคานช่วงเดียว
# ==========================================
if app_mode == "🏗️ คำนวณคานช่วงเดียว (Beam)":
    st.title("🏗️ โปรแกรมคำนวณคานช่วงเดียว (Simply Supported Beam)")
    st.write("แอปพลิเคชันสำหรับคำนวณโมเมนต์ดัดสูงสุดและระยะแอ่นตัวของคาน ที่รับน้ำหนักแบบจุด (Point Load) ตรงกึ่งกลางคาน")

    st.latex(r"M_{max} = \frac{P \cdot L}{4}")
    st.latex(r"\Delta_{max} = \frac{P \cdot L^3}{48 \cdot E \cdot I}")

    st.divider()
    st.header("📥 ป้อนข้อมูลคาน (Input)")
    col1, col2 = st.columns(2)
    with col1:
        L = st.number_input("ความยาวคาน, L (เมตร)", min_value=1.0, value=5.0, step=0.5)
        P = st.number_input("น้ำหนักกระทำ, P (กิโลนิวตัน)", min_value=1.0, value=10.0, step=1.0)
    with col2:
        E = st.number_input("โมดูลัสยืดหยุ่น, E (GPa)", min_value=1.0, value=200.0, step=10.0)
        I = st.number_input("โมเมนต์ความเฉื่อย, I (cm^4)", min_value=1.0, value=1000.0, step=50.0)

    if st.button("🧮 คำนวณผลลัพธ์คาน"):
        P_N, E_Pa, I_m4 = P * 1000, E * 1e9, I * 1e-8       
        M_max = (P_N * L) / 4
        Deflection = (P_N * (L**3)) / (48 * E_Pa * I_m4)
        
        st.success("คำนวณสำเร็จ!")
        st.header("📊 ผลลัพธ์ (Output)")
        col3, col4 = st.columns(2)
        with col3:
            st.metric(label="โมเมนต์ดัดสูงสุด (M_max)", value=f"{M_max/1000:.2f} kN.m")
        with col4:
            st.metric(label="ระยะแอ่นตัวสูงสุด (Max Deflection)", value=f"{Deflection*1000:.2f} mm")

# ==========================================
# โปรแกรมที่ 2: วิเคราะห์กำลังดิน (ปูนขาว vs เปลือกหอย)
# ==========================================
elif app_mode == "🐚 วิเคราะห์การปรับปรุงดิน (Soil)":
    
    with st.sidebar:
        st.header("🎯 1. ตั้งค่ามาตรฐานเป้าหมาย")
        target_ucs = st.number_input("ค่า UCS เป้าหมายที่ต้องการ (kPa)", min_value=0.0, value=300.0, step=10.0)
        
        st.header("💰 2. ข้อมูลราคาวัสดุ")
        price_lime = st.number_input("ราคาปูนขาว (บาท/กก.)", min_value=0.1, value=3.5, step=0.5)
        price_shell = st.number_input("ราคาเปลือกหอยบด (บาท/กก.)", min_value=0.1, value=1.0, step=0.5)

    st.title("🐚 โปรแกรมวิเคราะห์กำลังและต้นทุน: ดินผสมเปลือกหอย vs ปูนขาว")
    st.markdown("วิเคราะห์ค่า **กำลังรับแรงอัดแกนเดียว (UCS)** ประเมิน **ความคุ้มค่าทางเศรษฐศาสตร์** และตรวจสอบ **อุณหภูมิการเผาเปลือกหอย**")

    # Mock-up Data
    default_data = {
        "% ส่วนผสม (โดยน้ำหนัก)": [0, 3, 6, 9, 12, 15],
        "UCS ดิน + ปูนขาว (kPa)": [100, 220, 380, 450, 480, 490],
        "UCS ดิน + เปลือกหอย (kPa)": [100, 140, 200, 280, 340, 390]
    }
    df_initial = pd.DataFrame(default_data)

    st.header("📊 1. ป้อนข้อมูลผลการทดสอบ (Lab Data)")
    edited_df = st.data_editor(df_initial, num_rows="dynamic", use_container_width=True)
    st.divider()

    col1, col2 = st.columns([2, 1])
    with col1:
        st.header("📈 2. กราฟเปรียบเทียบการพัฒนากำลัง")
        chart_data = edited_df.set_index("% ส่วนผสม (โดยน้ำหนัก)")
        st.line_chart(chart_data)

    with col2:
        st.header("💡 3. สรุปผลการวิเคราะห์กำลัง")
        seashell_pass = edited_df[edited_df["UCS ดิน + เปลือกหอย (kPa)"] >= target_ucs]
        lime_pass = edited_df[edited_df["UCS ดิน + ปูนขาว (kPa)"] >= target_ucs]
        
        min_lime = lime_pass["% ส่วนผสม (โดยน้ำหนัก)"].min() if not lime_pass.empty else None
        min_shell = seashell_pass["% ส่วนผสม (โดยน้ำหนัก)"].min() if not seashell_pass.empty else None
        
        if min_lime is not None:
            st.success(f"**ปูนขาว:** ผ่านเกณฑ์ที่ขั้นต่ำ **{min_lime}%**")
        else:
            st.error("**ปูนขาว:** ยังไม่ผ่านเกณฑ์")
            
        if min_shell is not None:
            st.success(f"**เปลือกหอย:** ผ่านเกณฑ์ที่ขั้นต่ำ **{min_shell}%**")
        else:
            st.warning("**เปลือกหอย:** ยังไม่ผ่านเกณฑ์เป้าหมาย")

        # วิเคราะห์ความคุ้มค่า
        if min_lime is not None and min_shell is not None:
            st.divider()
            st.subheader("⚖️ วิเคราะห์ความคุ้มค่า (ต่อดิน 1 ตัน)")
            cost_lime = (min_lime / 100) * 1000 * price_lime
            cost_shell = (min_shell / 100) * 1000 * price_shell
            
            col_a, col_b = st.columns(2)
            col_a.metric("ค่าปูนขาว", f"{cost_lime:,.0f} ฿")
            col_b.metric("ค่าเปลือกหอย", f"{cost_shell:,.0f} ฿")
            
            if cost_shell < cost_lime:
                st.info(f"✨ ใช้เปลือกหอยประหยัดกว่า **{cost_lime - cost_shell:,.0f} บาท**")
            elif cost_shell > cost_lime:
                st.warning(f"⚠️ ปูนขาวคุ้มกว่า (เปลือกหอยแพงกว่า **{cost_shell - cost_lime:,.0f} บาท**)")
            else:
                st.info("✨ ต้นทุนวัสดุเท่ากัน")

    st.divider()

    # -----------------------------------------
    # ส่วนที่เพิ่มเข้ามาใหม่: วิเคราะห์อุณหภูมิการเผา
    # -----------------------------------------
    st.header("🔥 4. ประเมินอุณหภูมิการเผาเปลือกหอย (Calcination)")
    st.markdown("ในการทำให้เปลือกหอยมีคุณสมบัติเชื่อมประสานเหมือนปูนขาว ต้องผ่านความร้อนเพื่อสลายก๊าซคาร์บอนไดออกไซด์ตามสมการ:")
    st.latex(r"CaCO_3 \xrightarrow{\Delta} CaO + CO_2 \uparrow")
    
    calcine_temp = st.slider("ระบุอุณหภูมิที่ใช้เผาเปลือกหอย (°C)", min_value=500, max_value=1200, value=900, step=50)
    
    if calcine_temp < 800:
        st.error(f"❌ อุณหภูมิ {calcine_temp} °C: **ต่ำเกินไป (Under-calcination)**\n\nเปลือกหอยยังสลายตัวไม่หมด ส่วนใหญ่ยังคงเป็นแคลเซียมคาร์บอเนต ($CaCO_3$) ทำให้ไม่เกิดปฏิกิริยาปอซโซลานกับดินเหนียว กำลังรับแรงอัดจะต่ำมาก")
    elif 800 <= calcine_temp <= 950:
        st.success(f"✅ อุณหภูมิ {calcine_temp} °C: **เหมาะสมที่สุด (Optimal)**\n\nเปลือกหอยเปลี่ยนเป็นควิกไลม์ ($CaO$) อย่างสมบูรณ์ มีรูพรุนสูง และมีความไวต่อปฏิกิริยา (High Reactivity) เหมาะสำหรับการนำมาบดผสมเพื่อปรับปรุงคุณภาพดิน")
    else:
        st.warning(f"⚠️ อุณหภูมิ {calcine_temp} °C: **สูงเกินไป (Dead-burned lime)**\n\nแม้จะเปลี่ยนเป็น $CaO$ ได้หมด แต่โครงสร้างจะหดตัว รูพรุนลดลง และเกิดการหลอมติดกัน ทำให้ปฏิกิริยาทางเคมีกับดินเกิดขึ้นได้ช้าลง (Low Reactivity) และสิ้นเปลืองพลังงานเปล่าประโยชน์")
