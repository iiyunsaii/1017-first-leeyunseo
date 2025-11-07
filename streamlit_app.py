import random
import streamlit as st

st.title("덧셈·뺄셈 연습 앱 �")
st.write("3문제를 연속으로 풀고, 몇 문제를 맞췄는지 알려줍니다.")


def generate_questions(n=3, min_val=1, max_val=20):
    qs = []
    for _ in range(n):
        op = random.choice(["+", "-"])
        a = random.randint(min_val, max_val)
        b = random.randint(min_val, max_val)
        # 뺄셈은 음수가 되지 않도록 큰 수에서 작은 수를 뺌
        if op == "-" and a < b:
            a, b = b, a
        question = f"{a} {op} {b}"
        answer = a + b if op == "+" else a - b
        qs.append({"a": a, "b": b, "op": op, "question": question, "answer": answer})
    return qs


def reset():
    for k in ["questions", "index", "score", "last_feedback"]:
        if k in st.session_state:
            del st.session_state[k]
    st.experimental_rerun()


if "questions" not in st.session_state:
    st.session_state.questions = generate_questions(3)
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.last_feedback = None


st.sidebar.header("설정")
if st.sidebar.button("다시 시작"):
    reset()

idx = st.session_state.index
questions = st.session_state.questions
total = len(questions)

if idx < total:
    q = questions[idx]
    st.markdown(f"### 문제 {idx+1} / {total}")
    st.markdown(f"**{q['question']} = ?**")

    with st.form(key=f"form_{idx}"):
        user_ans = st.number_input("답을 입력하세요", value=0, step=1)
        submitted = st.form_submit_button("제출")
        if submitted:
            if int(user_ans) == q["answer"]:
                st.session_state.score += 1
                st.session_state.last_feedback = "정답! 🎉"
            else:
                st.session_state.last_feedback = f"틀렸어요. 정답은 **{q['answer']}** 입니다."
            st.session_state.index += 1
            st.experimental_rerun()

    if st.session_state.last_feedback:
        st.info(st.session_state.last_feedback)
else:
    st.success("모든 문제를 완료했습니다!")
    st.write(f"맞힌 개수: **{st.session_state.score} / {total}**")
    if st.button("다시 풀기"):
        reset()

