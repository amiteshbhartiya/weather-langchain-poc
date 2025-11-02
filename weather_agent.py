"""
LangChain Weather Agent using Google Gemini
This agent can fetch and provide weather information for any city.
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
import requests
from typing import Optional

# Load environment variables
load_dotenv()

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
###  curl "http://api.openweathermap.org/data/2.5/weather?q=Bengaluru&appid=017438c6020b35178b05911c61e45ec3&units=metric"


class WeatherTool:
    """Tool to fetch weather information from OpenWeatherMap API"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        
    
    def get_weather(self, city: str) -> str:
        """
        Fetch current weather for a given city.
        
        Args:
            city: Name of the city
            
        Returns:
            Weather information as a formatted string
        """
        try:
            params = {
                "q": city,
                "appid": self.api_key,
                "units": "metric"  # Use metric units (Celsius)
            }
            
            response = requests.get(self.base_url, params=params)
            print("Response:", response.status_code, response.text)
            response.raise_for_status()
            
            data = response.json()
            
            # Extract relevant information
            weather_info = {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "pressure": data["main"]["pressure"],
                "weather": data["weather"][0]["main"],
                "description": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"],
            }
            
            # Format the output
            result = f"""
Weather Information for {weather_info['city']}, {weather_info['country']}:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌡️  Temperature: {weather_info['temperature']}°C (Feels like: {weather_info['feels_like']}°C)
☁️  Conditions: {weather_info['weather']} - {weather_info['description']}
💧 Humidity: {weather_info['humidity']}%
🌬️  Wind Speed: {weather_info['wind_speed']} m/s
📊 Pressure: {weather_info['pressure']} hPa
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
            return result.strip()
            
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                return f"Error: City '{city}' not found. Please check the spelling and try again."
            else:
                return f"Error fetching weather data: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"


def create_weather_agent():
    """Create and configure the LangChain agent with Gemini model"""
    
    # Initialize Gemini model
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.7,
        convert_system_message_to_human=True
    )
    
    # Initialize weather tool
    weather_tool = WeatherTool(OPENWEATHER_API_KEY)
    
    # Create tools list
    tools = [
        Tool(
            name="GetWeather",
            func=weather_tool.get_weather,
            description="""
            Useful for getting current weather information for a specific city.
            Input should be the name of the city (e.g., 'London', 'New York', 'Tokyo').
            Returns detailed weather information including temperature, humidity, conditions, etc.
            """
        )
    ]
    
    # Create a prompt template for ReAct agent
    template = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought: {agent_scratchpad}"""
    
    prompt = PromptTemplate.from_template(template)
    
    # Create the agent
    agent = create_react_agent(llm, tools, prompt)
    
    # Create an agent executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=5
    )
    
    return agent_executor


def main():
    """Main function to run the weather agent"""
    
    print("=" * 60)
    print("🌤️  LangChain Weather Agent with Google Gemini 🌤️")
    print("=" * 60)
    print()
    
    # Check if API keys are set
    if not GOOGLE_API_KEY:
        print("❌ Error: GOOGLE_API_KEY not found in environment variables.")
        print("Please set your Google API key in the .env file.")
        return
    
    if not OPENWEATHER_API_KEY:
        print("❌ Error: OPENWEATHER_API_KEY not found in environment variables.")
        print("Please set your OpenWeatherMap API key in the .env file.")
        return
    
    # Create the agent
    print("🤖 Initializing AI agent with Gemini model...")
    agent_executor = create_weather_agent()
    print("✅ Agent ready!\n")
    
    # Interactive loop
    while True:
        print("-" * 60)
        user_input = input("\n💬 Ask about weather (or type 'quit' to exit): ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if not user_input:
            print("⚠️  Please enter a valid question.")
            continue
        
        try:
            print("\n🔍 Processing your request...\n")
            result = agent_executor.invoke({"input": user_input})
            print("\n" + "=" * 60)
            print("📋 FINAL ANSWER:")
            print("=" * 60)
            print(result["output"])
            print("=" * 60)
            
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Please try again with a different question.")


if __name__ == "__main__":
    main()

