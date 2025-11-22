import streamlit as st
import requests

st.title("Combumpit – Cross-Industry Partnership Finder")
st.subheader("A data-driven tool designed to help organizations identify high-impact partnership opportunities beyond their own industry. Input your business profile to receive actionable, AI-generated insights on partner fit, shared value potential, and collaboration scenarios.")
text = st.text_area(
    label="Please tell me about your company:",
    height=200, 
    placeholder="Ebay is an e-commerce company that facilitates consumer-to-consumer and business-to-consumer sales through its website."
)

url = "https://wkx.app.n8n.cloud/webhook/madison-partner-finder"


if st.button("Generate"):
    if text.strip():
        with st.spinner("Generating insights..."):
            try:
                response = requests.post(url, json={
                    "chatInput": f"{text}"
                    }
                )
                if response.status_code == 200:
                    data = response.json()
                    content = data.get("content")
                    if content:
                        st.write(content)
                    else:
                        st.error("Error: No content found in the response.")
                else:
                    st.error(f"Error: Unable to fetch data from the server. Status code: {response.status_code}")

            except Exception as e:
                st.error(f"An error occurred")
    else:
        st.error("Please enter your company information before generating insights.")