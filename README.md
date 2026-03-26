# WeatherWear

A Flask-based web application that provides AI-powered outfit recommendations based on current weather conditions.

## Features

- Real-time weather data fetching using OpenWeatherMap API
- AI-generated outfit suggestions using Groq's LLaMA model
- Support for different style preferences (casual, formal, sporty)
- Responsive web interface with Bootstrap styling
- Input validation and error handling

## Prerequisites

- Python 3.8 or higher
- API keys for:
  - OpenWeatherMap API
  - Groq API

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/WeatherWear.git
   cd WeatherWear
   ```

2. Create a virtual environment:
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the root directory and add your API keys:
   ```
   WEATHER_API_KEY=your_openweathermap_api_key_here
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Getting API Keys

### OpenWeatherMap API
1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Generate an API key in your dashboard

### Groq API
1. Go to [Groq](https://groq.com/)
2. Sign up and get your API key

## Usage

1. Activate the virtual environment (if not already activated)
2. Run the application:
   ```bash
   python app.py
   ```
3. Open your browser and go to `http://127.0.0.1:5000/`
4. Enter a location and optionally select a style preference
5. Click "Get Recommendation" to see weather-based outfit suggestions

## Environment Variables

You can set the following environment variables:

- `FLASK_DEBUG=true` - Enable Flask debug mode

## Project Structure

```
WeatherWear/
├── app.py                 # Main Flask application
├── recommendations.py     # Weather fetching and AI recommendation logic
├── config.py             # Configuration and API key loading
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html        # Web interface template
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## Technologies Used

- **Flask**: Web framework
- **OpenWeatherMap API**: Weather data
- **Groq API**: AI outfit recommendations
- **Bootstrap**: Frontend styling
- **Jinja2**: Template engine

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Weather data provided by OpenWeatherMap
- AI recommendations powered by Groq