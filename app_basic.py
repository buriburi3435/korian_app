import streamlit as st
import random

# =========================
# データ（基礎のみ）
# =========================

vowels = [
    ("ㅏ","a"),("ㅣ","i"),("ㅜ","u"),
    ("ㅓ","eo"),("ㅗ","o")
]

consonants = [
    ("ㄱ","k"),("ㄴ","n"),("ㄷ","t"),
    ("ㄹ","r"),("ㅁ","m"),("ㅂ","p"),
    ("ㅅ","s"),("ㅇ","")
]

# =========================
# 初期化
# =========================

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.total = 0
    st.session_state.char = None
    st.session_state.correct = None
    st.session_state.choices = None

# =========================
# 問題生成
# =========================

def new_problem(mode):
    if mode == "母音":
        data = vowels
    else:
        data = consonants
    
    char, correct = random.choice(data)
    
    st.session_state.char = char
    st.session_state.correct = correct
    
    # 4択生成
    choices = set([correct])
    while len(choices) < 4:
        _, fake = random.choice(data)
        choices.add(fake)
    
    choices = list(choices)
    random.shuffle(choices)
    st.session_state.choices = choices

# =========================
# UI
# =========================

st.title("韓国語 基礎トレーニング")

mode = st.radio("学習内容", ["母音", "子音"])
quiz_type = st.radio("形式", ["4択", "タイピング"])

# 初回生成
if st.session_state.char is None:
    new_problem(mode)

st.subheader(f"問題: {st.session_state.char}")

# =========================
# 4択
# =========================

if quiz_type == "4択":
    selected = st.radio("選択", st.session_state.choices)
    
    if st.button("回答"):
        st.session_state.total += 1
        
        if selected == st.session_state.correct:
            st.success("正解！")
            st.session_state.score += 1
        else:
            st.error(f"不正解 → {st.session_state.correct}")
    
    if st.button("次の問題"):
        new_problem(mode)
        st.rerun()

# =========================
# タイピング
# =========================

else:
    ans = st.text_input("ローマ字入力")
    
    if st.button("回答"):
        st.session_state.total += 1
        
        if ans == st.session_state.correct:
            st.success("正解！")
            st.session_state.score += 1
        else:
            st.error(f"不正解 → {st.session_state.correct}")
    
    if st.button("次の問題"):
        new_problem(mode)
        st.rerun()

# =========================
# スコア
# =========================

if st.session_state.total > 0:
    st.write(
        f"スコア: {st.session_state.score}/{st.session_state.total} "
        f"({round(st.session_state.score/st.session_state.total*100,1)}%)"
    )