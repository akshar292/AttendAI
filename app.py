
import streamlit as st
import pandas as pd
import os
from datetime import datetime

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AttendAI | Smart Attendance",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ATTENDANCE_FILE = os.path.join(BASE_DIR, "attendance.xlsx")

# ==================================================
# 2. CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background: #0b1020;
    color: #f1f5f9;
}

.main .block-container {
    padding: 2rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: #11182b;
    border-right: 1px solid #27334d;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.hero {
    background: linear-gradient(110deg, #18264a, #38236b);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #51428b;
    margin-bottom: 28px;
    box-shadow: 0 8px 30px rgba(75,50,160,0.15);
}

.hero h1 {
    color: white;
    font-size: 35px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #c4c9e8;
    font-size: 15px;
    margin: 0;
}

.metric-card {
    background: linear-gradient(145deg, #17223a, #111a2d);
    border: 1px solid #2b3b5b;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    transition: 0.3s;
}

.metric-card:hover {
    border-color: #8b5cf6;
    transform: translateY(-3px);
}

.metric-label {
    color: #a5b4cf;
    font-size: 13px;
    font-weight: 600;
    margin-top: 10px;
}

.metric-value {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-icon {
    font-size: 26px;
}

.section-title {
    color: white;
    font-size: 22px;
    font-weight: 700;
    margin: 30px 0 16px 0;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #293753;
    border-radius: 12px;
    overflow: hidden;
}

.stButton button,
.stDownloadButton button {
    background: linear-gradient(90deg, #6654df, #8b5cf6);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stTextInput input {
    background: #17223a;
    color: white;
    border: 1px solid #354568;
    border-radius: 9px;
}

hr {
    border-color: #293753;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. LOAD EXCEL DATA
# ==================================================

required_columns = [
    "Student ID",
    "Student Name",
    "Date",
    "Time",
    "Total Photos",
    "Status"
]

if os.path.exists(ATTENDANCE_FILE):

    try:
        df = pd.read_excel(ATTENDANCE_FILE)

    except Exception as e:
        st.error(f"Excel file error: {e}")
        st.stop()

else:
    df = pd.DataFrame(columns=required_columns)


for col in required_columns:
    if col not in df.columns:
        df[col] = None


# Clean data

df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
).dt.strftime("%Y-%m-%d")

df["Status"] = (
    df["Status"]
    .fillna("")
    .astype(str)
    .str.strip()
)

df["Student ID"] = (
    df["Student ID"]
    .fillna("")
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
)

today = datetime.now().strftime("%Y-%m-%d")


# ==================================================
# 4. CALCULATE STATISTICS
# ==================================================

registered = df[
    df["Status"].str.lower() == "registered"
]

registered_students = registered.drop_duplicates(
    subset=["Student ID"]
)

total_students = registered_students[
    "Student ID"
].nunique()


present_df = df[
    (df["Date"] == today) &
    (df["Status"].str.lower() == "present")
]

present_students = present_df.drop_duplicates(
    subset=["Student ID"]
)

total_present = present_students[
    "Student ID"
].nunique()

total_absent = max(
    0,
    total_students - total_present
)

attendance_rate = (
    (total_present / total_students) * 100
    if total_students > 0 else 0
)


# ==================================================
# 5. DARK TABLE FUNCTION
# ==================================================

def dark_table(data):

    return (
        data.style
        .set_properties(**{
            "background-color": "#111a2d",
            "color": "#f1f5f9",
            "border-color": "#293753"
        })
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", "#202d49"),
                    ("color", "#ffffff"),
                    ("border-color", "#354568"),
                    ("font-weight", "bold")
                ]
            },
            {
                "selector": "td",
                "props": [
                    ("border-color", "#293753")
                ]
            }
        ])
    )


# ==================================================
# 6. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 🎯 AttendAI")
    st.caption("SMART ATTENDANCE PLATFORM")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Attendance Records",
            "Analytics",
            "About Project"
        ]
    )

    st.divider()

    st.caption("POWERED BY")

    st.markdown("🤖 YOLOv8")
    st.markdown("🧠 FaceNet")
    st.markdown("⚡ Streamlit")
    st.markdown("🐍 Python")

    st.divider()

    st.caption("Version 2.1 | 2026")


# ==================================================
# 7. MAIN HEADER
# ==================================================

st.html("""
<div class="hero">
    <h1>🎯 AttendAI Dashboard</h1>
    <p>
        AI Powered Face Recognition &
        Smart Attendance Management System
    </p>
</div>
""")


# ==================================================
# 8. OVERVIEW PAGE
# ==================================================

if page == "Overview":

    st.markdown("### Welcome to AttendAI 👋")
    st.caption(f"Dashboard Overview • {today}")

    c1, c2, c3, c4 = st.columns(4)

    cards = [
        (c1, "👨‍🎓", "REGISTERED STUDENTS", total_students),
        (c2, "✅", "PRESENT TODAY", total_present),
        (c3, "❌", "ABSENT TODAY", total_absent),
        (c4, "📊", "ATTENDANCE RATE", f"{attendance_rate:.1f}%")
    ]

    for col, icon, label, value in cards:

        with col:

            st.html(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """)

    # Recent Attendance

    st.html("""
    <div class="section-title">
        📋 Recent Attendance
    </div>
    """)

    recent = df[
        df["Status"].str.lower() == "present"
    ].sort_values(
        by=["Date", "Time"],
        ascending=False
    ).head(10)

    if not recent.empty:

        st.dataframe(
            dark_table(recent),
            width="stretch",
            hide_index=True
        )

    else:

        st.info("No attendance records available.")

    # Attendance Overview

    st.html("""
    <div class="section-title">
        📈 Attendance Overview
    </div>
    """)

    chart_data = pd.DataFrame({
        "Category": ["Present", "Absent"],
        "Students": [total_present, total_absent]
    }).set_index("Category")

    st.bar_chart(
        chart_data,
        color="#8b5cf6",
        width="stretch"
    )


# ==================================================
# 9. ATTENDANCE RECORDS
# ==================================================

elif page == "Attendance Records":

    st.subheader("📑 Attendance Records")

    st.caption("Search and view student attendance history.")

    search = st.text_input(
        "🔍 Search Student",
        placeholder="Enter student name or ID"
    )

    available_dates = sorted(
        df["Date"].dropna().unique().tolist(),
        reverse=True
    )

    selected_date = st.selectbox(
        "📅 Filter by Date",
        ["All Dates"] + available_dates
    )

    filtered = df.copy()

    if search:

        filtered = filtered[
            filtered["Student Name"].astype(str).str.contains(
                search, case=False, na=False
            )
            |
            filtered["Student ID"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

    if selected_date != "All Dates":

        filtered = filtered[
            filtered["Date"] == selected_date
        ]

    if not filtered.empty:

        st.dataframe(
            dark_table(filtered),
            width="stretch",
            hide_index=True
        )

    else:

        st.warning("No matching records found.")

    csv = filtered.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv,
        file_name="attendance_report.csv",
        mime="text/csv",
        width="stretch"
    )


# ==================================================
# 10. ANALYTICS
# ==================================================

elif page == "Analytics":

    st.subheader("📊 Attendance Analytics")

    if not df.empty:

        attendance_only = df[
            df["Status"].str.lower() == "present"
        ].copy()

        attendance_only["Date"] = pd.to_datetime(
            attendance_only["Date"],
            errors="coerce"
        )

        attendance_only = attendance_only.dropna(
            subset=["Date"]
        )

        # Daily Attendance Trend

        daily = attendance_only.groupby(
            attendance_only["Date"].dt.strftime("%Y-%m-%d")
        )["Student ID"].nunique()

        st.markdown("### 📈 Daily Attendance Trend")

        if not daily.empty:

            st.line_chart(
                daily,
                color="#8b5cf6",
                width="stretch"
            )

        else:

            st.info("No daily attendance data available.")

        # Status Distribution

        st.markdown("### 📊 Attendance Status Distribution")

        status_counts = df["Status"].value_counts()

        st.bar_chart(
            status_counts,
            color="#22c55e",
            width="stretch"
        )

        # Student-wise Attendance

        st.markdown("### 👨‍🎓 Student-wise Attendance")

        if not attendance_only.empty:

            student_attendance = (
                attendance_only
                .groupby("Student Name")["Date"]
                .nunique()
                .sort_values(ascending=False)
            )

            st.bar_chart(
                student_attendance,
                color="#8b5cf6",
                width="stretch"
            )

        else:

            st.info("No student attendance available.")

    else:

        st.info("No analytics data available yet.")


# ==================================================
# 11. ABOUT PROJECT
# ==================================================

elif page == "About Project":

    st.subheader("🤖 About AttendAI")

    st.write("""
    AttendAI is an AI-powered student attendance
    management system using computer vision and
    face recognition technology.
    """)

    st.markdown("### 🚀 Technologies Used")

    technologies = {
        "YOLOv8": "Real-time face detection",
        "FaceNet": "Face recognition and embeddings",
        "OpenCV": "Webcam and image processing",
        "Python": "Core application logic",
        "Pandas": "Attendance data management",
        "Excel": "Attendance record storage",
        "Streamlit": "Interactive dashboard"
    }

    for tech, description in technologies.items():
        st.markdown(f"**{tech}** — {description}")

    st.divider()

    st.markdown("### ✨ Project Features")

    features = [
        "Student Registration",
        "YOLOv8 Face Detection",
        "FaceNet Face Recognition",
        "Automatic Attendance",
        "Unknown Face Rejection",
        "Duplicate Attendance Prevention",
        "Attendance History",
        "Analytics Dashboard",
        "CSV Report Download"
    ]

    for feature in features:
        st.markdown(f"✅ {feature}")

    st.success("AttendAI Dashboard is running successfully!")


# ==================================================
# 12. FOOTER
# ==================================================

st.divider()

st.html("""
<div style="
    text-align:center;
    color:#8190ad;
    padding:15px;
">
    🎯 AttendAI | Smart Face Recognition Attendance System
    <br>
    Powered by YOLOv8 • FaceNet • Python • Streamlit
</div>
""")
