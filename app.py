import streamlit as st
from groq import Groq

# 🔐 Secure your API Key
groq_api_key = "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"  # Replace with st.secrets["groq_api_key"] in production
client = Groq(api_key=groq_api_key)

# 🌟 App Configuration
st.set_page_config(page_title="Fashion Pitch Generator", page_icon="👗", layout="wide")

# 🧠 App Title
st.title("👗 AI Fashion Brand Pitch Generator")
st.markdown("Craft compelling, audience-focused sales pitches for your fashion brand with AI.")

# 📝 Function to generate fashion sales pitch
def generate_fashion_pitch(brand_name, target_audience, product_types, regional_styles, tone, seasonality, occasion):
    prompt = f"""
    Write a short, stylish, and {tone.lower()} sales pitch for a fashion brand using the details below. Keep it crisp, engaging, and natural — no need for formal intros.

    Brand: {brand_name}  
    Audience: {target_audience}  
    Products: {product_types}  
    Regional Styles: {regional_styles}  
    Season: {seasonality}  
    Occasion: {occasion}

    Blend uniqueness, tradition, and modern appeal naturally into the pitch. Focus on storytelling, emotion, and cultural flair — but don’t explain or break it down. Just flow with a cool, confident voice.
    """

    try:
        response = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "system", "content": "You are a skilled fashion marketing copywriter."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=250,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"⚠️ Error generating pitch: {e}"


# 🎛️ Layout: Form on left, pitch on right
col1, col2 = st.columns([1, 2])

# 🧑‍💼 Left Column: Input Form
with col1:
    with st.form("fashion_pitch_form"):
        st.subheader("📋 Enter Fashion Brand Details")

        brand_name = st.text_input("Brand Name", value="Ramraj")
        target_audience = st.text_input("Target Audience", value="Men and women aged 28–50.")
        product_types = st.text_input("Product Types", value="dhotis.")
        regional_styles = st.text_input("Style", value="Tamil Nadu's veshti.")
        seasonality = st.selectbox("Seasonality", ["Festive Season", "Wedding Season", "Summer Collection", "Winter Collection"])
        occasion = st.text_input("Occasion", value="Diwali celebrations")
        tone = st.selectbox("Tone of the Pitch", ["Friendly", "Professional"])

        submitted = st.form_submit_button("Generate Sales Pitch")

# 📣 Right Column: AI-Generated Pitch Output
with col2:
    if submitted:
        with st.spinner("Crafting your fashion sales pitch..."):
            pitch = generate_fashion_pitch(
                brand_name, target_audience, product_types,
                regional_styles, tone, seasonality, occasion
            )
        st.subheader("📣 Your AI-Generated Sales Pitch")
        st.success(pitch)

# 📌 Footer
st.markdown("---")
st.markdown("© 2025 Balla Surya Kranthi Vardhan")
