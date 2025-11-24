import streamlit as st
from datetime import datetime, timedelta
import requests
import folium
from streamlit_folium import st_folium
import json

# Page configuration
st.set_page_config(
    page_title="Vietnam Travel 2025",
    page_icon="🇻🇳",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown(
    """
    <style>
    .main {
        background-color: #fff8f0;
    }
    
    @media (prefers-color-scheme: dark) {
        .main {
            background-color: #0e1117;
        }
    }
    .countdown-container {
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #DA251D 0%, #FFCD00 100%);
        border-radius: 15px;
        margin: 2rem 0;
        color: white;
    }
    .countdown-number {
        font-size: 5rem;
        font-weight: bold;
        margin: 1rem 0;
    }
    .weather-card {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
        color: #1a1a1a;
    }
    
    @media (prefers-color-scheme: dark) {
        .weather-card {
            background-color: rgba(50, 50, 50, 0.9);
            color: #ffffff;
            box-shadow: 0 2px 4px rgba(255,255,255,0.1);
        }
    }
    .image-container {
        text-align: center;
        padding: 1rem;
    }
    .stButton>button {
        background-color: #DA251D;
        color: white;
        border-radius: 20px;
        padding: 0.5rem 2rem;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #b51f17;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Initialize session state
if "current_image_index" not in st.session_state:
    st.session_state.current_image_index = 0

# Vietnam images data with locations - Expanded collection
VIETNAM_IMAGES = [
    {
        "url": "https://statics.vinpearl.com/ha-long-bay-in-vietnam-1_1689180838.jpg",
        "location": "Ha Long Bay",
        "lat": 20.9101,
        "lon": 107.1839,
    },
    {
        "url": "https://catbaexpress.com/upload/images/ho-chi-minh.jpg",
        "location": "Ho Chi Minh City",
        "lat": 10.7797,
        "lon": 106.6990,
    },
    {
        "url": "https://images.contentstack.io/v3/assets/blt06f605a34f1194ff/bltb8ed1b59a96e7505/67ae4c9ba40f668e9fb32bca/pexels-hoa-le-dinh-1615807371-28448335-HEADER_MOBILE.jpg?format=webp&quality=60&width=1440",
        "location": "Hanoi",
        "lat": 21.0285,
        "lon": 105.8542,
    },
    {
        "url": "https://media.tacdn.com/media/attractions-splice-spp-674x446/16/b2/f4/ab.jpg",
        "location": "Hoi An",
        "lat": 15.8801,
        "lon": 108.3380,
    },
    {
        "url": "https://images.unsplash.com/photo-1528127269322-539801943592",
        "location": "Phong Nha Cave",
        "lat": 17.5833,
        "lon": 106.2833,
    },
    {
        "url": "https://hanoiexploretravel.com/wp-content/uploads/2024/02/sapa-rice-fields-at-muong-hoa-valley.jpg",
        "location": "Sapa Rice Terraces",
        "lat": 22.3364,
        "lon": 103.8438,
    },
    {
        "url": "https://images.unsplash.com/photo-1552465011-b4e21bf6e79a",
        "location": "Mekong Delta",
        "lat": 10.0340,
        "lon": 105.7890,
    },
    {
        "url": "https://images.unsplash.com/photo-1588668214407-6ea9a6d8c272",
        "location": "Phu Quoc Island",
        "lat": 10.2265,
        "lon": 103.9672,
    },
    {
        "url": "https://d2e5ushqwiltxm.cloudfront.net/wp-content/uploads/sites/48/2024/08/16031426/Marble-Mountains-Da-Nang.png",
        "location": "Da Nang",
        "lat": 16.0544,
        "lon": 108.2022,
    },
    {
        "url": "https://www.vietnamairlines.com/~/media/SEO-images/2025%20SEO/Traffic%20TA/MB/Things%20to%20do%20in%20ninh%20binh/things-to-do-in-ninh-binh-thumb.jpg",
        "location": "Ninh Binh",
        "lat": 20.2506,
        "lon": 105.9745,
    },
    {
        "url": "https://images.unsplash.com/photo-1540611025311-01df3cef54b5",
        "location": "Nha Trang",
        "lat": 12.2388,
        "lon": 109.1967,
    },
    {
        "url": "https://statics.vinwonders.com/hue-imperial-city-1_1678383446.jpg",
        "location": "Hue Imperial City",
        "lat": 16.4637,
        "lon": 107.5909,
    },
]

# Video content data - Vietnam travel shorts
VIETNAM_VIDEOS = [
    {
        "title": "Vietnam Street Food Heaven 🍜",
        "embed_url": "https://www.youtube.com/embed/TqFJcWlMLfY",
        "category": "Food",
        "views": "2.4M",
        "likes": "142K",
    },
    {
        "title": "Ha Long Bay Boat Tour 🚤",
        "embed_url": "https://www.youtube.com/embed/bH6OCEToFgk",
        "category": "Adventure",
        "views": "1.8M",
        "likes": "95K",
    },
    {
        "title": "Hanoi Night Market Vibes 🌃",
        "embed_url": "https://www.youtube.com/embed/r1Hb4d-RO8w",
        "category": "Culture",
        "views": "3.2M",
        "likes": "178K",
    },
    {
        "title": "Motorbike Through Sapa 🏍️",
        "embed_url": "https://www.youtube.com/embed/5i9g8frG0pE",
        "category": "Adventure",
        "views": "890K",
        "likes": "67K",
    },
    {
        "title": "Hoi An Lantern Festival 🏮",
        "embed_url": "https://www.youtube.com/embed/jJPMnTXl63E",
        "category": "Culture",
        "views": "2.1M",
        "likes": "124K",
    },
    {
        "title": "Best Vietnamese Coffee ☕",
        "embed_url": "https://www.youtube.com/embed/qmfE9Zmub04",
        "category": "Food",
        "views": "1.5M",
        "likes": "89K",
    },
    {
        "title": "Mekong Delta River Tour 🛶",
        "embed_url": "https://www.youtube.com/embed/VuMSSHK4kpp",
        "category": "Adventure",
        "views": "1.2M",
        "likes": "73K",
    },
    {
        "title": "Saigon City Tour 24 Hours 🏙️",
        "embed_url": "https://www.youtube.com/embed/hn1VkLqCUM8",
        "category": "Travel Guide",
        "views": "4.1M",
        "likes": "256K",
    },
    {
        "title": "Vietnamese Banh Mi Guide 🥖",
        "embed_url": "https://www.youtube.com/embed/xqy5iG8r-QM",
        "category": "Food",
        "views": "2.8M",
        "likes": "167K",
    },
    {
        "title": "Phu Quoc Beach Paradise 🏖️",
        "embed_url": "https://www.youtube.com/embed/E7MJ_Y2JqMA",
        "category": "Beach",
        "views": "1.9M",
        "likes": "112K",
    },
]


def get_weather_data(city, lat, lon, start_date, end_date):
    """Fetch weather data from Open-Meteo API (free, no API key needed)"""
    try:
        # Format dates as YYYY-MM-DD
        start = start_date.strftime("%Y-%m-%d")
        end = end_date.strftime("%Y-%m-%d")

        # First try to get forecast data
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,weathercode&timezone=Asia/Bangkok&start_date={start}&end_date={end}"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            if "daily" in data and len(data["daily"]["time"]) > 0:
                return data, "forecast"

        # If forecast not available, get historical averages for March
        # Open-Meteo historical API: get data from March 2023 (most recent complete year)
        hist_start = "2023-03-03"
        hist_end = "2023-03-18"
        hist_url = f"https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}&start_date={hist_start}&end_date={hist_end}&daily=temperature_2m_max,temperature_2m_min,weathercode&timezone=Asia/Bangkok"
        hist_response = requests.get(hist_url, timeout=5)

        if hist_response.status_code == 200:
            hist_data = hist_response.json()
            if "daily" in hist_data:
                # Adjust dates to 2026 for display
                adjusted_data = hist_data.copy()
                adjusted_data["daily"]["time"] = [
                    date.replace("2023", "2026") for date in hist_data["daily"]["time"]
                ]
                return adjusted_data, "historical"

        return None, None
    except:
        return None, None


def get_weather_emoji(code):
    """Convert weather code to emoji"""
    weather_emojis = {
        0: "☀️",  # Clear sky
        1: "🌤️",  # Mainly clear
        2: "⛅",  # Partly cloudy
        3: "☁️",  # Overcast
        45: "🌫️",  # Fog
        48: "🌫️",  # Depositing rime fog
        51: "🌦️",  # Light drizzle
        61: "🌧️",  # Slight rain
        63: "🌧️",  # Moderate rain
        65: "🌧️",  # Heavy rain
        80: "🌦️",  # Slight rain showers
        95: "⛈️",  # Thunderstorm
    }
    return weather_emojis.get(code, "🌤️")


def home_page():
    """Home page with countdown and weather"""
    st.title("🇻🇳 Vietnam Adventure 2025")

    # Countdown section
    travel_date = datetime(2026, 3, 3)
    return_date = datetime(2026, 3, 18)
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    travel_date_normalized = travel_date.replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    days_until = (travel_date_normalized - today).days

    if days_until > 0:
        countdown_text = f"""
            <div class="countdown-container">
                <h1>Countdown to Vietnam!</h1>
                <div class="countdown-number">{days_until}</div>
                <h2>Days Until Departure</h2>
                <p style="font-size: 1.2rem; margin-top: 1rem;">
                    📅 March 3 - March 18, 2026<br>
                    🏙️ Ho Chi Minh City → Hanoi
                </p>
            </div>
        """
    elif days_until == 0:
        countdown_text = f"""
            <div class="countdown-container">
                <h1>🎉 TODAY IS THE DAY!</h1>
                <div class="countdown-number">✈️</div>
                <h2>Have an Amazing Trip!</h2>
                <p style="font-size: 1.2rem; margin-top: 1rem;">
                    📅 March 3 - March 18, 2026<br>
                    🏙️ Ho Chi Minh City → Hanoi
                </p>
            </div>
        """
    else:
        days_into_trip = abs(days_until)
        countdown_text = f"""
            <div class="countdown-container">
                <h1>🌴 Enjoying Vietnam!</h1>
                <div class="countdown-number">{days_into_trip}</div>
                <h2>Days Into Your Adventure</h2>
                <p style="font-size: 1.2rem; margin-top: 1rem;">
                    📅 March 3 - March 18, 2026<br>
                    🏙️ Ho Chi Minh City → Hanoi
                </p>
            </div>
        """

    st.markdown(countdown_text, unsafe_allow_html=True)

    # Weather forecast section
    st.header("🌤️ Weather Forecast for Your Trip")

    col1, col2 = st.columns(2)

    # Define travel dates
    travel_start = datetime(2026, 3, 3)
    travel_end = datetime(2026, 3, 18)

    # Track if we're showing historical data
    showing_historical = False

    with col1:
        st.subheader("Ho Chi Minh City")
        weather_hcm, data_type = get_weather_data(
            "Ho Chi Minh City", 10.8231, 106.6297, travel_start, travel_end
        )

        if data_type == "historical":
            showing_historical = True

        if weather_hcm and "daily" in weather_hcm:
            daily = weather_hcm["daily"]
            for i in range(len(daily["time"])):
                date = daily["time"][i]
                temp_max = daily["temperature_2m_max"][i]
                temp_min = daily["temperature_2m_min"][i]
                weather_code = daily["weathercode"][i]
                emoji = get_weather_emoji(weather_code)

                # Convert date string to readable format
                date_obj = datetime.strptime(date, "%Y-%m-%d")
                formatted_date = date_obj.strftime("%b %d, %Y")

                st.markdown(
                    f"""
                    <div class="weather-card">
                        <strong>{formatted_date}</strong> {emoji}<br>
                        🌡️ High: {temp_max}°C | Low: {temp_min}°C
                    </div>
                """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("Weather data temporarily unavailable")

    with col2:
        st.subheader("Hanoi")
        weather_hanoi, data_type_hanoi = get_weather_data(
            "Hanoi", 21.0285, 105.8542, travel_start, travel_end
        )

        if data_type_hanoi == "historical":
            showing_historical = True

        if weather_hanoi and "daily" in weather_hanoi:
            daily = weather_hanoi["daily"]
            for i in range(len(daily["time"])):
                date = daily["time"][i]
                temp_max = daily["temperature_2m_max"][i]
                temp_min = daily["temperature_2m_min"][i]
                weather_code = daily["weathercode"][i]
                emoji = get_weather_emoji(weather_code)

                # Convert date string to readable format
                date_obj = datetime.strptime(date, "%Y-%m-%d")
                formatted_date = date_obj.strftime("%b %d, %Y")

                st.markdown(
                    f"""
                    <div class="weather-card">
                        <strong>{formatted_date}</strong> {emoji}<br>
                        🌡️ High: {temp_max}°C | Low: {temp_min}°C
                    </div>
                """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("Weather data temporarily unavailable")

    # Show info banner about data type
    if showing_historical:
        st.info(
            "📊 Showing historical weather data from March 2023 as reference. Actual forecasts will be available closer to your travel date (March 2026)."
        )
    else:
        st.success("✅ Showing weather forecast for March 3-18, 2026")


def gallery_page():
    """Interactive image gallery with map - simplified"""
    st.title("📸 Discover Vietnam")
    st.markdown("Browse beautiful destinations and see where they are on the map!")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Beautiful Places")

        current_image = VIETNAM_IMAGES[st.session_state.current_image_index]

        # Display image
        st.image(
            f"{current_image['url']}?w=800&h=600&fit=crop", use_container_width=True
        )

        # Image location name - larger and centered
        st.markdown(
            f"<h2 style='text-align: center;'>📍 {current_image['location']}</h2>",
            unsafe_allow_html=True,
        )

        # Navigation buttons
        col_prev, col_counter, col_next = st.columns([1, 1, 1])

        with col_prev:
            if st.button("⬅️ Previous", use_container_width=True):
                st.session_state.current_image_index = (
                    st.session_state.current_image_index - 1
                ) % len(VIETNAM_IMAGES)
                st.rerun()

        with col_counter:
            st.markdown(
                f"<p style='text-align: center; padding-top: 8px;'><strong>{st.session_state.current_image_index + 1} / {len(VIETNAM_IMAGES)}</strong></p>",
                unsafe_allow_html=True,
            )

        with col_next:
            if st.button("Next ➡️", use_container_width=True):
                st.session_state.current_image_index = (
                    st.session_state.current_image_index + 1
                ) % len(VIETNAM_IMAGES)
                st.rerun()

    with col2:
        st.subheader("📍 Interactive Map")

        # Create map centered on Vietnam
        m = folium.Map(location=[16.0, 108.0], zoom_start=6, tiles="OpenStreetMap")

        # Add markers for all locations
        for i, img in enumerate(VIETNAM_IMAGES):
            is_current = i == st.session_state.current_image_index

            # Highlight current image location
            if is_current:
                icon_color = "red"
                icon = "star"
                popup_text = f"<b>📍 YOU ARE HERE</b><br><h4>{img['location']}</h4>"
            else:
                icon_color = "blue"
                icon = "camera"
                popup_text = f"<b>{img['location']}</b>"

            folium.Marker(
                location=[img["lat"], img["lon"]],
                popup=popup_text,
                tooltip=img["location"],
                icon=folium.Icon(color=icon_color, icon=icon, prefix="fa"),
            ).add_to(m)

        # Add a line showing the route from HCMC to Hanoi
        folium.PolyLine(
            locations=[
                [10.8231, 106.6297],  # Ho Chi Minh City
                [21.0285, 105.8542],  # Hanoi
            ],
            color="#DA251D",
            weight=3,
            opacity=0.7,
            popup="Your Travel Route: South to North",
        ).add_to(m)

        # Display map
        st_folium(m, width=700, height=600)

        st.info("🔴 Red star = Current image | 📷 Blue = Other destinations")


def videos_page():
    """Video inspiration page - YouTube Shorts style"""
    st.title("🎬 Vietnam Travel Shorts")

    st.markdown(
        """
        <div style="text-align: center; margin-bottom: 1rem;">
            <p style="font-size: 1.1rem;">Watch Vietnam travel content on YouTube! 📱</p>
        </div>
    """,
        unsafe_allow_html=True,
    )

    st.info(
        "💡 Use the player controls to navigate through the video. For the full YouTube Shorts experience with auto-scroll, click the button below!"
    )

    # Embed YouTube video that will auto-continue to related content
    # Using a direct embed with autoplay and related videos enabled
    st.markdown(
        """
        <div style="display: flex; justify-content: center; margin-top: 2rem;">
            <iframe 
                width="400" 
                height="700" 
                src="https://www.youtube.com/embed/i0KXnXDyMKw?autoplay=1&mute=0&rel=1&loop=1" 
                frameborder="0" 
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen" 
                allowfullscreen
                style="border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.3);">
            </iframe>
        </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="text-align: center; margin-top: 2rem; padding: 1rem;">
            <p style="opacity: 0.8;">📺 Content courtesy of YouTube</p>
            <p style="opacity: 0.8;">🇻🇳 All videos are about Vietnam travel, food, and culture</p>
        </div>
    """,
        unsafe_allow_html=True,
    )

    # Alternative: Open in full YouTube Shorts
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(
            """
            <div style="text-align: center;">
                <a href="https://www.youtube.com/shorts/i0KXnXDyMKw" target="_blank" 
                   style="display: inline-block; background-color: #FF0000; color: white; 
                          padding: 12px 24px; text-decoration: none; border-radius: 24px; 
                          font-weight: bold; font-size: 1.1rem;">
                    📱 Open in YouTube Shorts
                </a>
            </div>
        """,
            unsafe_allow_html=True,
        )


# Main app navigation
def main():
    st.sidebar.title("🧭 Navigation")
    page = st.sidebar.radio(
        "Go to:", ["🏠 Home & Countdown", "🗺️ Photo Gallery", "🎬 Video Inspiration"]
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("### Trip Details")
    st.sidebar.markdown("**Dates:** March 3-18, 2026")
    st.sidebar.markdown("**Start:** Ho Chi Minh City")
    st.sidebar.markdown("**End:** Hanoi")

    if page == "🏠 Home & Countdown":
        home_page()
    elif page == "🗺️ Photo Gallery":
        gallery_page()
    elif page == "🎬 Video Inspiration":
        videos_page()


if __name__ == "__main__":
    main()
