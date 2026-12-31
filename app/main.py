import streamlit as st

from utils import clean_text
from portfolio import Portfolio
from chains import Chain

st.set_page_config(
    layout="wide",
    page_title="AI Cold Email Generator",
    page_icon="📧"
)

st.title("📧 AI Cold Email Generator")
st.write(
    "Generate personalized cold emails from job posting URLs "
    "using AI and your project portfolio."
)

url_input = st.text_input(
    "Enter Job URL:",
    placeholder="https://example.com/job-posting"
)

if st.button("Generate Email", type="primary"):
    if not url_input.strip():
        st.warning("Please enter a job URL.")
    else:
        try:
            with st.spinner("Reading job posting and generating your email..."):
                content = clean_text(url_input)

                if len(content) < 50:
                    raise ValueError(
                        "Not enough readable job description text was found."
                    )

                portfolio = Portfolio()
                portfolio.load_portfolio()

                links = portfolio.query_links(content)

                chain = Chain()
                email = chain.generate_email(content, links)

            st.subheader("Generated Email")
            st.text_area(
                "Review and edit your email",
                value=email,
                height=350
            )

            st.download_button(
                label="Download Email as TXT",
                data=email,
                file_name="cold_email.txt",
                mime="text/plain"
            )

        except Exception as error:
            st.error(f"Generation failed: {error}")
