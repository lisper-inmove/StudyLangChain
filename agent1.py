import os
import requests
import json
import pandas as pd
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.rate_limiters import InMemoryRateLimiter
from langchain_tavily import TavilySearch
from langchain_core.tools import tool
import requests, json
from pydantic import BaseModel, Field

# pip install langchain-deepseek
DeepSeekBaseURL = "https://api.deepseek.com"
ds_api_key = os.environ['DEEPSEEK_API_KEY']  # deepseek
tavily_api_key = os.environ.get("TAVILY_API_KEY")
langsmith_api_key = os.environ["LANG_SMITH_API_KEY"]

# ## ----------------------------------------------------------------------- ###

rate_limiter = InMemoryRateLimiter(
    requests_per_second=5,
    check_every_n_seconds=1.0,
)

def load_chat_model(model: str, provider: str, temperature: float = 0.7, max_tokens: int | None = None, base_url: str | None = None):
    return init_chat_model(model=model,
                           model_provider=provider,
                           temperature=temperature,
                           max_tokens=max_tokens,
                           base_url=base_url,
                           rate_limiter=rate_limiter)


search_tool = TavilySearch(max_results=3, topic="general")
class WeatherQuery(BaseModel):
    city: str = Field(description="The location name of the city")


@tool(args_schema=WeatherQuery)
def get_weather(city):
    """查询即时天气函数"""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=25229da0378fdebd1bcc96b9712e451a"
    response = requests.get(url)
    print(response.text)
    data = response.json()
    return json.dumps(data)

model = load_chat_model(model="deepseek-chat", provider="deepseek")

agent = create_agent(
    model=model,
    tools=[search_tool, get_weather],
    system_prompt="你是一个天气预报小助手，使用工具查询天气，回答要友好且准确。",
)
