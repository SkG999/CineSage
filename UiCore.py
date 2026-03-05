import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

# Load env
load_dotenv()

# Initialize model
model = init_chat_model("google_genai:gemini-2.5-flash-lite")

# Schema
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system",
"""
Extract movie information from the paragraph.

{format_instruction}
"""
),
    ("human", "{paragraph}")
])


# ---------------- UI ----------------

st.set_page_config(
    page_title="🎬 CineSage",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 CineSage")
st.caption("AI Movie Information Extractor")

st.divider()

paragraph = st.text_area(
    "Paste your movie paragraph here",
    height=200,
    placeholder="Example: Interstellar is a visually stunning science fiction epic..."
)

extract_button = st.button("🎥 Extract Movie Information")

if extract_button:

    if paragraph.strip() == "":
        st.warning("Please enter a paragraph first.")
    else:

        with st.spinner("Analyzing movie details..."):

            final_prompt = prompt.invoke({
                "paragraph": paragraph,
                "format_instruction": parser.get_format_instructions()
            })

            response = model.invoke(final_prompt)

            movie = parser.parse(response.content)

        st.success("Extraction Complete")

        st.subheader("📊 Movie Information")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("🎬 Title", movie.title)
            st.metric("📅 Release Year", movie.release_year if movie.release_year else "Not Mentioned")
            st.metric("⭐ Rating", movie.rating if movie.rating else "Not Mentioned")

        with col2:
            st.metric("🎥 Director", movie.director if movie.director else "Not Mentioned")

        st.markdown("### 🎭 Genre")
        st.write(", ".join(movie.genre))

        st.markdown("### 👥 Cast")
        st.write(", ".join(movie.cast))

        st.markdown("### 📖 Story Summary")
        st.info(movie.summary)