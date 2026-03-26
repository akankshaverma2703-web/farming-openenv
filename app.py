import streamlit as st
from env import FarmingEnv
from agent import agent

st.set_page_config(page_title="Farming AI", layout="wide")

st.title("🌾 Smart Irrigation AI Dashboard")

# Fix session bug
if "env" not in st.session_state:
    st.session_state.env = FarmingEnv()
    st.session_state.state = st.session_state.env.reset()
    st.session_state.step = 0

env = st.session_state.env

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌱 Farm Status")
    st.metric("Soil Moisture", st.session_state.state["moisture"])
    st.metric("Crop Health", st.session_state.state["health"])
    st.metric("Rain", "🌧️ Yes" if st.session_state.state["rain"] else "☀️ No")

with col2:
    st.subheader("🎮 Control Panel")

    action = st.radio(
        "Choose Action",
        [0, 1],
        format_func=lambda x: "💧 Irrigate" if x == 1 else "⏸️ Do Nothing"
    )

    if st.button("Run Step 🚀"):
        state, reward, done = env.step(action)
        st.session_state.state = state
        st.session_state.step += 1

        if reward > 0:
            st.success(f"✅ Good Decision! Reward: {reward}")
        else:
            st.warning(f"⚠️ Bad Decision! Reward: {reward}")

        if done:
            st.error("❌ Crop Died! Resetting...")
            st.session_state.state = env.reset()

st.divider()

st.subheader("🤖 AI Auto Mode")

if st.button("Run AI (5 Steps)"):
    for i in range(5):
        action = agent(st.session_state.state)
        state, reward, done = env.step(action)
        st.session_state.state = state

        st.write(f"Step {i+1} → Reward: {reward}")

        if done:
            st.error("❌ Crop Failed")
            break