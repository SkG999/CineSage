# 🎬 CineSage — AI Movie Information Extractor

CineSage is a simple **GenAI-powered application** that extracts structured movie information from a paragraph using **LangChain + Google Gemini + Pydantic** and displays the results through a **clean Streamlit UI**.

Instead of manually reading a paragraph and identifying movie details, CineSage automatically extracts key information like title, genre, director, cast, rating, and summary.

---

# 🚀 Features

- Extracts structured movie information from raw text
- Uses **Google Gemini LLM** via LangChain
- Ensures structured output using **Pydantic schema validation**
- Clean **Streamlit UI**
- Displays movie information in organized sections
- Handles missing fields gracefully

---

# 🧠 How It Works

The system follows a simple **LLM pipeline architecture**:


The paragraph is first sent to the LLM with a prompt that instructs it to return structured data.  
The **Pydantic parser** then validates the output and converts it into a Python object.

---

# 🛠 Tech Stack

| Technology | Purpose |
|-------------|--------|
| Python | Core programming language |
| LangChain | LLM orchestration |
| Google Gemini | Language model |
| Pydantic | Structured output validation |
| Streamlit | Web UI |
| Python-dotenv | API key management |

---


---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/cinesage.git
cd cinesage
```
## Example input  : 
Interstellar is a visually stunning science fiction epic directed by Christopher Nolan. Released in 2014, the film stars Matthew McConaughey, Anne Hathaway, Jessica Chastain, and Michael Caine. The story revolves around a group of astronauts who travel through a wormhole near Saturn in search of a new home for humanity as Earth faces environmental collapse.
## Example output : 
 - Title: Interstellar
 - Release Year: 2014
 - Genre: Science Fiction
 - Director: Christopher Nolan
 - Cast: Matthew McConaughey, Anne Hathaway, Jessica Chastain, Michael Caine
 - Rating: 8.6
 - Summary: A group of astronauts travel through a wormhole to find a new habitable planet for humanity as Earth faces environmental collapse.
