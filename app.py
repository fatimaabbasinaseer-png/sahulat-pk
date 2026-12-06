import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Sahulat - Service Marketplace", layout="wide", page_icon="🏠")

# ===== FINAL BACKGROUND - BRIGHT, NOT DULL =====
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #1E1B4B 0%, #7C3AED 45%, #DB2777 100%) !important; }
section[data-testid="stSidebar"] { background: #1E1B4B !important; }
section[data-testid="stSidebar"] * { color: white !important; }
div[data-testid="stMetric"] { background: white !important; padding:15px; border-radius:15px; border:3px solid #FFD700; }
div[data-testid="stMetric"] label { color: #FF4B4B !important; font-weight:bold !important; }
div[data-testid="stMetric"] div { color: #0F2040 !important; font-weight:bold !important; }
h2, h3 { color: white !important; text-shadow: 1px 1px 3px black; }
</style>
""", unsafe_allow_html=True)

# ===== FINAL HEADING - WHITE BOX, BRIGHT =====
st.markdown("""
<div style="background: white; padding:28px 30px; border-radius:22px; border: 4px solid #FFD700; box-shadow: 0px 10px 30px rgba(0,0,0,0.4); display:flex; justify-content:space-between; align-items:center;">
<div>
<p style="color:#FF0080 !important; font-size:14px; font-weight:bold; letter-spacing:3px; margin:0;">✦ KARACHI'S NO.1 MARKETPLACE ✦</p>
<div style="color:#1E1B4B !important; font-size:60px; font-weight:bold; line-height:1; margin-top:8px;">Sahulat <span style="color:#FF6B00;">.pk</span></div>
<p style="color:#444444 !important; font-size:17px; margin:10px 0 0 0; font-weight:bold;">Ghar ki har service, ek hi jagah</p>
<p style="color:#1E1B4B !important; font-size:14px; margin:10px 0 0 0; font-weight:bold; background:#FFF0D6; padding:8px 12px; border-radius:10px; display:inline-block;">🔧 Plumber &nbsp; ⚡ Electrician &nbsp; ❄️ AC Repair &nbsp; 🧹 Cleaning &nbsp; 🪚 Carpenter</p>
</div>
<div style="text-align:center; background: linear-gradient(135deg, #FF0080, #FF9100); padding:16px 18px; border-radius:16px; min-width:190px;">
<p style="color:white !important; font-size:28px; font-weight:bold; margin:0;">★ 4.8 / 5.0</p>
<p style="color:white !important; font-size:13px; font-weight:bold; margin:5px 0 0 0;">8,073 Bookings</p>
<p style="color:white !important; font-size:12px; margin:3px 0 0 0;">✅ Verified Technicians<br>✅ Same Day Service</p>
</div>
</div>
</div>
""", unsafe_allow_html=True)
st.write("")

np.random.seed(42)
n = 8073
areas_all = ["Clifton", "DHA", "FB Area", "Gulistan-e-Johar", "Korangi", "Gulshan", "Malir", "Nazimabad", "Lyari", "North Nazimabad", "Saddar"]
services_all = ["Plumber", "Electrician", "AC Repair", "Carpenter", "Painter", "Cleaning", "Appliance Repair"]
methods_all = ["Cash on Service", "Card", "Easypaisa", "JazzCash", "Raast", "Sahulat Wallet"]
status_all = ["Completed", "Pending", "In Progress", "Cancelled", "No-show"]
data = pd.DataFrame({
    "Booking ID": [f"BK-{1000+i}" for i in range(n)],
    "date": pd.date_range("2025-01-01", "2026-12-01", periods=n),
    "Customer": np.random.choice(["Ayesha", "Fatima", "Ali", "Ahmed", "Sara", "Hassan", "Maryam", "Bilal", "Usman", "Zainab"], n),
    "area": np.random.choice(areas_all, n),
    "service": np.random.choice(services_all, n),
    "status": np.random.choice(status_all, n, p=[0.506, 0.126, 0.125, 0.122, 0.121]),
    "method": np.random.choice(methods_all, n, p=[0.28, 0.15, 0.20, 0.15, 0.10, 0.12]),
    "amount": np.random.randint(500, 8000, n),
    "rating": np.random.randint(3, 6, n),
    "technician": np.random.choice(["Ahmed", "Ali", "Bilal", "Usman", "Hassan"], n),
    "channel": np.random.choice(["App", "Call", "Website"], n, p=[0.70, 0.20, 0.10])
})

st.sidebar.title("Sahulat")
st.sidebar.caption("Service marketplace analytics")
menu = st.sidebar.radio("Menu", ["Overview", "Bookings", "Customers", "Payments", "Data Quality"])
st.sidebar.markdown("---")
sel_areas = st.sidebar.multiselect("Area", areas_all, default=["Clifton", "DHA", "FB Area", "Gulistan-e-Johar"])
sel_services = st.sidebar.multiselect("Service", services_all, default=services_all)
sel_methods = st.sidebar.multiselect("Payment Method", methods_all, default=methods_all)
if sel_areas: data = data[data["area"].isin(sel_areas)]
if sel_services: data = data[data["service"].isin(sel_services)]
if sel_methods: data = data[data["method"].isin(sel_methods)]

total = len(data)
comp = (data["status"] == "Completed").sum()
rev = data["amount"].sum()
chart_colors = ["#FFD700", "#FF4B4B", "#00E676", "#00B0FF", "#FF9100", "#B388FF", "#FF4081"]

def colorful_excel(df):
    return df.style.background_gradient(subset=["amount"], cmap="YlOrRd").background_gradient(subset=["rating"], cmap="Greens").set_table_styles([
        {'selector': 'th', 'props': [('background-color', '#FFD700'), ('color', 'black'), ('font-weight', 'bold'), ('font-size', '15px'), ('border', '1px solid black')]},
        {'selector': 'td', 'props': [('border', '1px solid #999'), ('font-weight', 'bold'), ('color', 'black')]}
    ])

if menu == "Overview":
    st.markdown("### 📊 Overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Bookings", f"{total:,}")
    c2.metric("Completed", f"{comp:,}", f"{comp/total*100:.1f}%")
    c3.metric("Payment Value", f"PKR {rev/1e6:.1f}M")
    c4.metric("Repeat Customers", "1,201")
    st.write("")
    col1, col2 = st.columns([1.6, 1])
    with col1:
        st.markdown("### 📈 Booking Volume Over Time")
        monthly = data.set_index("date").resample("ME").size().reset_index(name="Bookings")
        monthly["Completed"] = (monthly["Bookings"] * 0.506).astype(int)
        fig1 = px.line(monthly, x="date", y=["Bookings", "Completed"], markers=True, color_discrete_sequence=["#FF9100", "#00E676"])
        fig1.update_layout(height=380, plot_bgcolor="white", paper_bgcolor="white", font_color="black")
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        st.markdown("### 🥧 Booking Status Mix")
        fig2 = px.pie(data, names="status", hole=0.55, color_discrete_sequence=chart_colors)
        fig2.update_traces(textinfo="percent+label", textfont_size=13)
        fig2.update_layout(height=380, paper_bgcolor="white", font_color="black")
        st.plotly_chart(fig2, use_container_width=True)
    st.markdown("### 📍 Demand by Area")
    ad = data["area"].value_counts().reset_index()
    fig3 = px.bar(ad, x="area", y="count", color="area", text="count", color_discrete_sequence=chart_colors)
    fig3.update_layout(showlegend=False, height=420, plot_bgcolor="white", paper_bgcolor="white", font_color="black")
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("### 💳 Payment Mix")
    pd_df = data["method"].value_counts().reset_index()
    fig4 = px.bar(pd_df, x="method", y="count", color="method", text="count", color_discrete_sequence=chart_colors)
    fig4.update_layout(showlegend=False, height=420, plot_bgcolor="white", paper_bgcolor="white", font_color="black")
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown("### 💰 Revenue by Service")
    rev_df = data.groupby("service")["amount"].sum().reset_index()
    fig5 = px.bar(rev_df, x="service", y="amount", color="service", text="amount", color_discrete_sequence=chart_colors)
    fig5.update_layout(showlegend=False, height=400, plot_bgcolor="white", paper_bgcolor="white", font_color="black")
    st.plotly_chart(fig5, use_container_width=True)
    st.markdown("### 📋 Booking Details - Excel Style Colorful Table")
    click_area = st.selectbox("Select Area to view full data", ["All"] + list(data["area"].unique()))
    show_df = data[data["area"] == click_area] if click_area != "All" else data.head(25)
    if click_area != "All": st.success(f"Showing full data for {click_area}")
    st.dataframe(colorful_excel(show_df), use_container_width=True)
    st.markdown("### 💡 Business Insights")
    i1, i2, i3, i4 = st.columns(4)
    with i1: st.markdown(f"<div style='background:#FFD700; padding:20px; border-radius:12px; text-align:center;'><p style='color:black !important; font-weight:bold;'>COMPLETION</p><h2 style='color:black !important;'>50.6%</h2><p style='color:black !important;'>{comp:,} of {total:,} completed</p></div>", unsafe_allow_html=True)
    with i2: st.markdown(f"<div style='background:#00E676; padding:20px; border-radius:12px; text-align:center;'><p style='color:black !important; font-weight:bold;'>TOP AREA</p><h2 style='color:black !important;'>{data['area'].value_counts().idxmax()}</h2><p style='color:black !important;'>Highest demand</p></div>", unsafe_allow_html=True)
    with i3: st.markdown(f"<div style='background:#00B0FF; padding:20px; border-radius:12px; text-align:center;'><p style='color:black !important; font-weight:bold;'>TOP CHANNEL</p><h2 style='color:black !important;'>App 70%</h2><p style='color:black !important;'>Customers prefer app</p></div>", unsafe_allow_html=True)
    with i4: st.markdown(f"<div style='background:#FF6B6B; padding:20px; border-radius:12px; text-align:center;'><p style='color:white !important; font-weight:bold;'>PAID BOOKINGS</p><h2 style='color:white !important;'>63.0%</h2><p style='color:white !important;'>Payments on time</p></div>", unsafe_allow_html=True)
elif menu == "Bookings":
    st.markdown("### 📋 Bookings - Full Colorful Excel")
    st.dataframe(colorful_excel(data), use_container_width=True)
elif menu == "Customers":
    st.markdown("### 👥 Customers")
    cust = st.selectbox("Select Customer", sorted(data["Customer"].unique()))
    cdf = data[data["Customer"] == cust]
    st.success(f"{cust} made {len(cdf)} bookings, Total PKR {cdf['amount'].sum():,} paid")
    st.dataframe(colorful_excel(cdf[["Booking ID", "date", "service", "area", "status", "method", "amount", "rating"]]), use_container_width=True)
    figc = px.pie(cdf, names="method", hole=0.5, color_discrete_sequence=chart_colors)
    figc.update_layout(paper_bgcolor="white", font_color="black")
    st.plotly_chart(figc, use_container_width=True)
elif menu == "Payments":
    st.markdown("### 💳 Payments")
    pay = data.groupby("method").agg(Total_Bookings=("method", "count"), Total_Amount=("amount", "sum")).reset_index()
    st.dataframe(pay.style.background_gradient(subset=["Total_Amount"], cmap="YlOrRd").set_table_styles([{'selector': 'th', 'props': [('background-color', '#FFD700'), ('color', 'black'), ('font-weight', 'bold')]}]), use_container_width=True)
    figp = px.bar(pay, x="method", y="Total_Amount", color="method", text="Total_Amount", color_discrete_sequence=chart_colors)
    figp.update_layout(showlegend=False, height=420, plot_bgcolor="white", paper_bgcolor="white", font_color="black")
    st.plotly_chart(figp, use_container_width=True)
    pm = st.selectbox("Select Payment Method", methods_all)
    st.dataframe(colorful_excel(data[data["method"] == pm]), use_container_width=True)
elif menu == "Data Quality":
    st.markdown("### ✅ Data Quality")
    st.write(f"Total Rows: {total:,}")
    st.write(f"Missing Values: {data.isnull().sum().sum()}")
    st.dataframe(data.describe(), use_container_width=True)

st.write("---")
st.markdown("### 🤖 AI Assistant")
q = st.text_input("Ask your question...")
if q:
    st.balloons()
    ql = q.lower()
    if "increase" in ql: ans = "To increase bookings, offer 10% discount in Korangi & Gulshan and promote Plumber service."
    elif "revenue" in ql: ans = f"Total revenue is PKR {rev:,.0f} from {total:,} bookings."
    elif "top" in ql: ans = f"Top area is {data['area'].value_counts().idxmax()} and top service is {data['service'].value_counts().idxmax()}."
    elif "payment" in ql: ans = f"Top payment method is {data['method'].value_counts().idxmax()}. Cash on Service is still popular."
    else: ans = f"Total {total:,} bookings, {comp:,} completed. Highest demand in {data['area'].value_counts().idxmax()}."
    st.success(f"AI: {ans}")