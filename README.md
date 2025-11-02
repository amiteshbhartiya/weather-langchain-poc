# 🌤️ LangChain Weather Agent with Google Gemini

A Python-based AI agent that uses LangChain framework and Google's Gemini model to provide weather information for any city in the world.

## 🎯 Features

- **AI-Powered Responses**: Uses Google's Gemini Pro model for natural language understanding
- **Real-time Weather Data**: Fetches current weather information from OpenWeatherMap API
- **Interactive CLI**: Easy-to-use command-line interface
- **Detailed Weather Info**: Temperature, humidity, wind speed, pressure, and weather conditions
- **Smart Agent**: Uses LangChain's ReAct agent pattern for intelligent decision-making

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- OpenWeatherMap API key (free tier available)

## 🚀 Installation

1. **Clone or navigate to the project directory:**
```bash
cd /home/amitesh/code/Langchain-weather
```

2. **Install required packages:**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables:**

Create a `.env` file in the project root directory using the template provided:
```bash
cp env_template.txt .env
```

Then edit `.env` and add your API keys:
```
GOOGLE_API_KEY=your_actual_google_api_key_here
OPENWEATHER_API_KEY=your_actual_openweather_api_key_here
```

## 🔑 Getting API Keys

### Google Gemini API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key

### OpenWeatherMap API Key
1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to "API keys" section
4. Copy your default API key (or create a new one)

## 💻 Usage

Run the weather agent:
```bash
python weather_agent.py
```

### Example Interactions

```
💬 Ask about weather: What's the weather in London?
💬 Ask about weather: Tell me the current temperature in Tokyo
💬 Ask about weather: How's the weather in New York today?
💬 Ask about weather: Is it raining in Mumbai?
```

The agent will:
1. Understand your query using Gemini
2. Extract the city name
3. Fetch weather data
4. Provide a formatted, detailed response

## 📊 Sample Output

```
Weather Information for London, GB:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌡️  Temperature: 15.5°C (Feels like: 14.2°C)
☁️  Conditions: Clouds - overcast clouds
💧 Humidity: 72%
🌬️  Wind Speed: 4.5 m/s
📊 Pressure: 1013 hPa
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## 🏗️ Project Structure

```
Langchain-weather/
├── weather_agent.py      # Main application file
├── requirements.txt      # Python dependencies
├── env_template.txt      # Template for environment variables
└── README.md            # This file
```

## 🛠️ Technologies Used

- **LangChain**: Framework for building LLM applications
- **Google Gemini Pro**: Large language model for natural language understanding
- **OpenWeatherMap API**: Real-time weather data provider
- **Python-dotenv**: Environment variable management
- **Requests**: HTTP library for API calls

## 🔧 Code Components

### WeatherTool Class
Handles communication with OpenWeatherMap API and formats weather data.

### create_weather_agent Function
Sets up the LangChain agent with:
- Gemini LLM configuration
- Tool definitions
- ReAct prompt template
- Agent executor with error handling

### main Function
Provides the interactive command-line interface.

## 📝 Notes

- The OpenWeatherMap free tier allows 60 calls per minute and 1,000,000 calls per month
- Weather data is in metric units (Celsius, meters/second)
- The agent uses the ReAct pattern: Reasoning + Acting in an interleaved manner
- Verbose mode is enabled by default to show the agent's thought process

## 🐛 Troubleshooting

**"API key not found" error:**
- Ensure `.env` file exists in the project root
- Check that API keys are correctly formatted without quotes
- Verify no extra spaces around the `=` sign

**"City not found" error:**
- Check the spelling of the city name
- Try adding the country code (e.g., "London,UK")
- Use English city names

**Import errors:**
- Ensure all packages are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and enhance this project!

---

Built with ❤️ using LangChain and Google Gemini

