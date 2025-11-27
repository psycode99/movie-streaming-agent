import json
import random
from typing import Any, Dict
from uagents import Agent, Context, Field, Model, Protocol
from pydantic import BaseModel, Field
from utils.prompts import PROMPTS
 
agent = Agent(name="simple test agent",
              seed="your seed value alt",
              port=8001,
              endpoint=["http://127.0.0.1:8001/submit"]
              )

QUESTION = random.choice(PROMPTS)
 
 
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
 
 
@agent.on_event("startup")
async def ask_question(ctx: Context):
    ctx.logger.info(
        f"Telling Movie Agent what type of movie I want to watch: {QUESTION}"
    )
    await ctx.send(
        'agent1qvwlmcwg2jmwagyzj6z94m08wt9ak43g86f796wr0nth4m5yddj0z2qnzen', AIRequest(question=QUESTION)
    )
 
 
@agent.on_message(model=AIResponse)
async def handle_data(ctx: Context, sender: str, data: AIResponse):
    ctx.logger.info(
    "Got response from AI agent:\n\n"
    f"--- MOVIE 1 ---\n{json.dumps(data.movie_1, indent=4)}\n\n"
    f"--- MOVIE 2 ---\n{json.dumps(data.movie_2, indent=4)}\n\n"
    f"--- MOVIE 3 ---\n{json.dumps(data.movie_3, indent=4)}\n"
)
    
agent.run()