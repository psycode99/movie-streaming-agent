from typing import Any, Dict
from pydantic import BaseModel, Field
from uagents import Agent, Context, Protocol, Model
import utils.credentials as credentials
from utils import helpers
 

GEMINI_API_KEY = credentials.GEMINI_API_KEY
 
agent = Agent(name="movie-streaming-agent",
              seed=credentials.MOVIE_STREAMING_AGENT_SEED,
              port=8000,
              endpoint=["http://127.0.0.1:8000/submit"]
              )
 
 
class AIRequest(BaseModel):
    question: str = Field(
        description="The type of movie the user feels like watching"
    )
    country_iso: str = Field(
        default="us",
        description="The 2-letter ISO code for the country. Defaults to 'us'."
    )
 
class AIResponse(BaseModel):
    movie_1: Dict[str, Any]
    movie_2: Dict[str, Any]
    movie_3: Dict[str, Any]

 
PROMPT_TEMPLATE = """
{question}.Suggest a list of only 3 movies that match this description. The only output must be a single, valid Python list of strings containing the movie titles, and nothing else.
"""
 
@agent.on_event("startup")
async def print_address(ctx: Context):
    ctx.logger.info(agent.address)
 
 
@agent.on_message(model=AIRequest, replies=AIResponse)
async def answer_question(ctx: Context, sender: str, msg: AIRequest):
    ctx.logger.info(f"Received question from {sender}: {msg.question}")
    prompt = PROMPT_TEMPLATE.format(question=msg.question)
    response = helpers.query_gemini(prompt)
    movie_data = helpers.get_movies_from_api(response, msg.country_iso)
    ctx.logger.info(f"{response}")
    await ctx.send(
        sender, AIResponse(movie_1=movie_data[0], movie_2=movie_data[1], movie_3=movie_data[2])
    )
 
agent.run()