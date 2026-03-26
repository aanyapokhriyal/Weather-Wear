import re
import requests
from config import WEATHER_API_KEY, GROQ_API_KEY, GROQ_MODEL, WEATHER_API_TIMEOUT, GROQ_API_TIMEOUT


def format_outfit_response(text):
    """
    Converts markdown-style bullet points (* item) into an HTML structure:
    - Introductory sentences become a <p>
    - Bullet lines become a <ul><li> list
    - Closing sentences become a <p>
    """
    lines = text.strip().split("\n")
    intro, items, outro = [], [], []
    in_list = False

    for line in lines:
        line = line.strip()
        if not line:
            continue
        if re.match(r"^\*\s+\*{0,2}(.+?)\*{0,2}:", line) or re.match(r"^\*\s+", line):
            in_list = True
            clean = re.sub(r"^\*\s+\*{0,2}", "", line)
            clean = re.sub(r"\*{0,2}:", ":", clean, count=1)
            # Remove repeated item name after the colon
            # e.g. "Top: Flannel Shirt, a flannel shirt is..." -> "Top: Flannel Shirt — a flannel shirt is..."
            # but also "Top: Flannel Shirt, a flannel shirt" -> "Top: Flannel Shirt"
            if ":" in clean:
                label, _, description = clean.partition(":")
                description = description.strip().lstrip(",").strip()
                # Check if description starts with a repeat of the last word(s) of the label
                label_words = label.strip().lower().split()
                desc_lower = description.lower()
                # If first few words of description match the label, remove them
                for length in range(len(label_words), 0, -1):
                    phrase = " ".join(label_words[-length:])
                    if desc_lower.startswith(phrase):
                        description = description[len(phrase):].lstrip(" ,").strip()
                        description = description[0].upper() + description[1:] if description else ""
                        break
                clean = f"{label.strip()}: {description}" if description else label.strip()
            items.append(f"<li>{clean}</li>")
        elif in_list:
            outro.append(f"<p>{line}</p>")
        else:
            intro.append(f"<p>{line}</p>")

    html = ""
    html += "".join(intro)
    if items:
        html += "<ul>" + "".join(items) + "</ul>"
    html += "".join(outro)
    return html


def get_outfit_recommendation(location, style=None):
    """
    Fetches weather for the given location and returns an AI-generated
    outfit recommendation based on the conditions and preferred style.

    Returns:
        (weather_summary: str | None, outfit_suggestion: str)
    """
    # --- 1. Fetch weather data ---
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": location,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    try:
        weather_response = requests.get(base_url, params=params, timeout=WEATHER_API_TIMEOUT)
        weather_response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return None, f"Could not fetch weather data. Error: {e}"

    weather_data = weather_response.json()

    if "main" not in weather_data:
        return None, "Weather data not found. Please check the location and try again."

    temp = weather_data["main"]["temp"]
    humidity = weather_data["main"]["humidity"]
    wind_speed = weather_data["wind"]["speed"]
    condition = weather_data["weather"][0]["description"]
    city = weather_data["name"]

    # --- 2. Build prompt ---
    context = (
        f"Temperature: {temp}°C\n"
        f"Humidity: {humidity}%\n"
        f"Wind Speed: {wind_speed} m/s\n"
        f"Condition: {condition}"
    )

    prompt = (
        f"Based on the following weather conditions, recommend an outfit "
        f"for someone who prefers a {style or 'casual'} style.\n\n"
        f"Weather:\n{context}\n\n"
        "Start with one short, friendly intro sentence about the weather and outfit vibe.\n\n"
        "Then list exactly these four items:\n"
        "- Top\n"
        "- Bottom\n"
        "- Footwear\n"
        "- Accessories\n\n"
        "For each item: state the item name, then after a dash write one friendly sentence explaining why it suits the weather. "
        "Do not repeat the item name in the explanation. No closing sentence.\n"
        "Example format: Top: Grey Crewneck Sweatshirt - keeps you warm without overheating on a mild day."
    )

    # --- 3. Get outfit suggestion from Groq ---
    groq_api_key_clean = GROQ_API_KEY.strip() if GROQ_API_KEY else ""

    if not groq_api_key_clean:
        outfit_suggestion = (
            f"Mock suggestion for {style or 'casual'} style: "
            "Try a light jacket over a breathable shirt, paired with comfortable trousers and sneakers — "
            "great for staying comfortable across varying weather conditions."
        )
    else:
        try:
            groq_url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {groq_api_key_clean}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": GROQ_MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a friendly and stylish outfit advisor. "
                            "Be warm and conversational but keep each item description to one sentence. "
                            "No closing remarks or sign-offs."
                        )
                    },
                    {"role": "user", "content": prompt}
                ]
            }
            groq_response = requests.post(groq_url, headers=headers, json=payload, timeout=GROQ_API_TIMEOUT)
            groq_response.raise_for_status()
            groq_data = groq_response.json()
            raw = groq_data["choices"][0]["message"]["content"].strip()
            outfit_suggestion = format_outfit_response(raw)
        except requests.exceptions.RequestException as e:
            outfit_suggestion = f"Could not generate outfit suggestion right now. Error: {e}"

    weather_summary = f"{city}: {temp}°C, {condition} (Humidity: {humidity}%, Wind: {wind_speed} m/s)"
    return weather_summary, outfit_suggestion