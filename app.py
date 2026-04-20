import streamlit as st
import random
from gtts import gTTS

# =========================
# Unicode完全対応データ
# =========================

# 初声（19個・順序厳守）
choseong = [
    ("ㄱ","g"),("ㄲ","kk"),("ㄴ","n"),("ㄷ","d"),("ㄸ","tt"),
    ("ㄹ","r"),("ㅁ","m"),("ㅂ","b"),("ㅃ","pp"),
    ("ㅅ","s"),("ㅆ","ss"),("ㅇ",""),
    ("ㅈ","j"),("ㅉ","jj"),("ㅊ","ch"),
    ("ㅋ","k"),("ㅌ","t"),("ㅍ","p"),("ㅎ","h")
]

# 中声（21個）
jungseong = [
    ("ㅏ","a"),("ㅐ","ae"),("ㅑ","ya"),("ㅒ","yae"),
    ("ㅓ","eo"),("ㅔ","e"),("ㅕ","yeo"),("ㅖ","ye"),
    ("ㅗ","o"),("ㅘ","wa"),("ㅙ","wae"),("ㅚ","oe"),
    ("ㅛ","yo"),
    ("ㅜ","u"),("ㅝ","wo"),("ㅞ","we"),("ㅟ","wi"),
    ("ㅠ","yu"),
    ("ㅡ","eu"),("ㅢ","ui"),("ㅣ","i")
]

# 終声（28個・0はなし）
jongseong = [
    ("",""),
    ("ㄱ","k"),("ㄲ","k"),("ㄳ","k"),
    ("ㄴ","n"),("ㄵ","n"),("ㄶ","n"),
    ("ㄷ","t"),
    ("ㄹ","l"),("ㄺ","k"),("ㄻ","m"),("ㄼ","p"),
    ("ㄽ","l"),("ㄾ","l"),("ㄿ","p"),("ㅀ","l"),
    ("ㅁ","m"),
    ("ㅂ","p"),("ㅄ","p"),
    ("ㅅ","t"),("ㅆ","t"),
    ("ㅇ","ng"),
    ("ㅈ","t"),("ㅊ","t"),
    ("ㅋ","k"),("ㅌ","t"),("ㅍ","p"),("ㅎ","t")
]

# =========================
# 初期化
# =========================

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.total = 0
    st.session_state.hangul = None
    st.session_state.correct = None
    st.session_state.choices = None

# =========================
# ハングル生成（完全一致）
# =========================

def make_hangul(c, v, j):
    return chr(0xAC00 + (c * 21 + v) * 28 + j)

def generate_problem(use_batchim):
    c = random.randint(0, len(choseong)-1)
    v = random.randint(0, len(jungseong)-1)
    j = random.randint(0, len(jongseong)-1) if use_batchim else 0
    
    hangul = make_hangul(c, v, j)
    
    correct = (
        choseong[c][1] +
        jungseong[v][1] +
        jongseong[j][1]
    )
    
    return hangul, correct

# =========================
# 問題生成
# =========================

def new_problem(use_batchim):
    hangul, correct = generate_problem(use_batchim)
    
    st.session_state.hangul = hangul
    st.session_state.correct = correct

    choices = set([correct])
    while len(choices) < 4:
        _, fake = generate_problem(use_batchim)
        choices.add(fake)
    
    st.session_state.choices = random.sample(list(choices), len(choices))

# =========================
# UI
# =========================

st.title("韓国語トレーニング（完全版）")

mode = st.radio("モード", ["4択", "タイピング", "リスニング"])
use_batchim = st.checkbox("パッチムON")

if st.session_state.hangul is None:
    new_problem(use_batchim)

st.subheader(f"問題: {st.session_state.hangul}")

# =========================
# 4択
# =========================

if mode == "4択":
    selected = st.radio("選択", st.session_state.choices)
    
    if st.button("回答"):
        st.session_state.total += 1
        
        if selected == st.session_state.correct:
            st.success("正解！")
            st.session_state.score += 1
        else:
            st.error(f"不正解 → {st.session_state.correct}")
    
    if st.button("次の問題"):
        new_problem(use_batchim)
        st.rerun()

# =========================
# タイピング
# =========================

elif mode == "タイピング":
    ans = st.text_input("入力")
    
    if st.button("回答"):
        st.session_state.total += 1
        
        if ans == st.session_state.correct:
            st.success("正解！")
            st.session_state.score += 1
        else:
            st.error(f"不正解 → {st.session_state.correct}")
    
    if st.button("次の問題"):
        new_problem(use_batchim)
        st.rerun()

# =========================
# リスニング
# =========================

elif mode == "リスニング":
    if st.button("音声"):
        tts = gTTS(text=st.session_state.hangul, lang='ko')
        tts.save("voice.mp3")
        st.audio("voice.mp3")
    
    ans = st.text_input("入力")
    
    if st.button("回答"):
        st.session_state.total += 1
        
        if ans == st.session_state.correct:
            st.success("正解！")
            st.session_state.score += 1
        else:
            st.error(f"不正解 → {st.session_state.correct}")
    
    if st.button("次の問題"):
        new_problem(use_batchim)
        st.rerun()

# =========================
# スコア
# =========================

if st.session_state.total > 0:
    st.write(
        f"スコア: {st.session_state.score}/{st.session_state.total} "
        f"({round(st.session_state.score/st.session_state.total*100,1)}%)"
    )