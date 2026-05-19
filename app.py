import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import time
import json
import os

# --- CONFIGURE ---
st.set_page_config(page_title="Daily Task Manager", page_icon="🚀", layout="wide")

# File lưu trữ dữ liệu
DB_FILE = "tasks_db.json"

# --- CSS CAO CẤP ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .task-card {
        background-color: #1e2130;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        transition: transform 0.2s;
    }
    .task-card:hover { transform: translateY(-3px); }
    .urgent { border-left: 6px solid #ff4b4b; border-top: 1px solid #ff4b4b33; }
    .priority { border-left: 6px solid #ffa500; border-top: 1px solid #ffa50033; }
    .normal { border-left: 6px solid #00bfff; border-top: 1px solid #00bfff33; }
    .stButton>button { border-radius: 8px; font-weight: bold; }
    .metric-container { background: #262730; padding: 10px; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

# --- QUẢN LÝ DỮ LIỆU (PERSISTENCE) ---
def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Chuyển string timestamp lại thành datetime object
            for task in data['tasks']:
                task['created_at'] = datetime.fromisoformat(task['created_at'])
            return data
    return {"tasks": [], "completed_count": 0}

def save_data():
    data = {
        "tasks": st.session_state.tasks_list,
        "completed_count": st.session_state.completed_count
    }
    # Chuyển datetime sang string để save JSON
    json_ready_tasks = []
    for t in data['tasks']:
        copy_t = t.copy()
        copy_t['created_at'] = t['created_at'].isoformat()
        json_ready_tasks.append(copy_t)
    
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump({"tasks": json_ready_tasks, "completed_count": data['completed_count']}, f, ensure_ascii=False, indent=4)

# --- KHỞI TẠO STATE ---
if 'init' not in st.session_state:
    data = load_data()
    st.session_state.tasks_list = data['tasks']
    st.session_state.completed_count = data['completed_count']
    st.session_state.init = True

# --- LOGIC NGHIỆP VỤ ---
def add_task(title, level):
    new_task = {
        'id': int(time.time()),
        'title': title,
        'level': level,
        'created_at': datetime.now()
    }
    st.session_state.tasks_list.append(new_task)
    save_data()

def move_task(task_id, new_level):
    for task in st.session_state.tasks_list:
        if task['id'] == task_id:
            task['level'] = new_level
            break
    save_data()

def complete_task(task_id):
    st.session_state.tasks_list = [t for t in st.session_state.tasks_list if t['id'] != task_id]
    st.session_state.completed_count += 1
    save_data()

def get_remaining_time(task):
    now = datetime.now()
    limit_h = 2 if task['level'] == "Gấp (Cần làm ngay)" else 5 if task['level'] == "Cần ưu tiên" else None
    if limit_h is None: return None
    
    deadline = task['created_at'] + timedelta(hours=limit_h)
    return deadline - now

# --- SIDEBAR ---
with st.sidebar:
    st.header("🎯 Điều khiển")
    with st.expander("➕ Thêm Task Mới", expanded=True):
        new_title = st.text_input("Tên công việc:", key="input_task")
        new_level = st.selectbox("Mức độ:", ["Gấp (Cần làm ngay)", "Cần ưu tiên", "Không gấp"])
        if st.button("Xác nhận Thêm"):
            if new_title:
                add_task(new_title, new_level)
                st.toast("🚀 Đã thêm nhiệm vụ!", icon="✅")
                time.sleep(0.5)
                st.rerun()

    st.divider()
    st.subheader("📊 Thành tích hôm nay")
    st.metric("Công việc đã hoàn thành", st.session_state.completed_count)
    
    if st.button("🗑️ Reset dữ liệu (Xóa hết)"):
        st.session_state.tasks_list = []
        st.session_state.completed_count = 0
        if os.path.exists(DB_FILE): os.remove(DB_FILE)
        st.rerun()

# --- GIAO DIỆN CHÍNH ---
st.title("🚀 Dailytaskmanager")
st.caption("Công cụ quản lý thời gian thực theo tiêu chuẩn Senior")

cols = st.columns(3)
levels = ["Gấp (Cần làm ngay)", "Cần ưu tiên", "Không gấp"]
colors = ["urgent", "priority", "normal"]

for i, level in enumerate(levels):
    with cols[i]:
        st.markdown(f"### {'🔴' if i==0 else '🟡' if i==1 else '🔵'} {level}")
        
        tasks_in_col = [t for t in st.session_state.tasks_list if t['level'] == level]
        
        if not tasks_in_col:
            st.info("Chưa có việc nào ở đây.")
        
        for task in tasks_in_col:
            remaining = get_remaining_time(task)
            card_class = colors[i]
            
            # Card Container
            with st.container():
                st.markdown(f"""
                <div class="task-card {card_class}">
                    <div style='font-size: 1.1rem; font-weight: 600;'>{task['title']}</div>
                    <div style='color: #888; font-size: 0.8rem;'>Khởi tạo: {task['created_at'].strftime('%H:%M:%S')}</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Countdown Logic
                if remaining:
                    if remaining.total_seconds() > 0:
                        h, rem = divmod(int(remaining.total_seconds()), 3600)
                        m, s = divmod(rem, 60)
                        st.markdown(f"⏱️ Còn lại: **{h:02d}:{m:02d}:{s:02d}**")
                        
                        # Cảnh báo 1h
                        age = datetime.now() - task['created_at']
                        if level == levels[0] and age.total_seconds() > 3600:
                            st.warning("⚠️ Đã trễ 1 tiếng!")
                    else:
                        st.error("🚨 Đã hết hạn!")
                
                # Nút hành động
                b1, b2, b3 = st.columns([1,1,2])
                if i > 0:
                    if b1.button("⬅️", key=f"L_{task['id']}"):
                        move_task(task['id'], levels[i-1]); st.rerun()
                if i < 2:
                    if b2.button("➡️", key=f"R_{task['id']}"):
                        move_task(task['id'], levels[i+1]); st.rerun()
                if b3.button("✅ Xong", key=f"D_{task['id']}"):
                    complete_task(task['id'])
                    st.balloons()
                    time.sleep(1)
                    st.rerun()

# Tự động refresh nhẹ nhàng sau 10 giây (hoặc anh có thể nhấn F5 để manual refresh)
# Em không để 1s để anh gõ text không bị lag
time.sleep(10)
st.rerun()
