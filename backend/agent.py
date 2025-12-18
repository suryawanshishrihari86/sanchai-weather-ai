import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import Tool, initialize_agent
from tools.weather import get_weather

load_dotenv()

def get_agent():
    llm = ChatOpenAI(
        model="openai/gpt-3.5-turbo",
        openai_api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1"
    )

    weather_tool = Tool(
        name="WeatherTool",
        func=get_weather,
        description="Get current weather for a city"
    )

    agent = initialize_agent(
        tools=[weather_tool],
        llm=llm,
        agent="zero-shot-react-description",
        verbose=False
    )

    return agent
