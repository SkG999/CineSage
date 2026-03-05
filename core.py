from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
#create a parser
from langchain_core.output_parsers import PydanticOutputParser

model = init_chat_model("google_genai:gemini-2.5-flash-lite")

# Defnie schema
class Movie(BaseModel):
    title:str
    release_year:Optional[int]
    genre:List[str]
    director:Optional[str]
    cast:List[str]
    rating:Optional[float]
    summary:str

parser = PydanticOutputParser(pydantic_object=Movie) # This op parser checks is it everything okk or not !

# Prompt template generation
prompt = ChatPromptTemplate.from_messages([
    ("system","""
     Extract movie information from the paragraph
     {format_instruction}
     
     """),
    ("human","{paragraph}")
    
])
para = input("Enter you para : 💬")
final_prompt = prompt.invoke(
    {
        "paragraph":para,
        "format_instruction" : parser.get_format_instructions()
    }
)

response = model.invoke(final_prompt)
print(response.content)