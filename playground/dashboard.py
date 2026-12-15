import streamlit as st
import asyncio
from src.axios_core.orchestrator import AxiosCore

st.set_page_config(page_title="AXIOS OS Playground")
st.title("AXIOS OS: Cognitive Playground")

if 'axios' not in st.session_state:
    st.session_state.axios = AxiosCore()

prompt = st.text_input("Human Input:")
if st.button("Transmit"):
    with st.spinner("Meditating..."):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        response = loop.run_until_complete(st.session_state.axios.process_request(prompt))
        
        st.write("### Response")
        st.write(response.response)
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Resonance", response.resonance_quotient)
        col2.metric("Ascension", response.ascension_delta)
        col3.metric("Sovereignty", "Yes" if response.sovereignty_maintained else "No")
