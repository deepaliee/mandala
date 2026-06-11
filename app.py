import streamlit as st
from openai import OpenAI
import base64

# -----------------------------------
# Page Configuration
# -----------------------------------

st.set_page_config(
    page_title="AI Art Inspiration Generator",
    page_icon="🎨",
    layout="wide"
)

# -----------------------------------
# Header
# -----------------------------------

st.title("🎨 AI Art Inspiration Generator")

st.write("""
Generate AI artwork based on themes, art styles, and color preferences.

### Supported Styles
- 🌸 Mandala
- 🌿 Gond Art
- 🌺 Madhubani Art
- 🌀 Warli Art
- 🎨 Contemporary Digital Art
""")

# -----------------------------------
# API Key Input
# -----------------------------------

api_key = st.text_input(
    "OpenAI API Key",
    type="password",
    help="Enter your OpenAI API key securely."
)

# -----------------------------------
# User Inputs
# -----------------------------------

col1, col2 = st.columns(2)

with col1:

    inspiration_word = st.text_input(
        "✨ Inspiration Theme",
        placeholder="Example: Harmony, Nature, Growth"
    )

    art_style = st.selectbox(
        "🎨 Select Art Style",
        [
            "Mandala",
            "Gond Art",
            "Madhubani Art",
            "Warli Art",
            "Contemporary Digital Art"
        ]
    )

with col2:

    colour_theme = st.selectbox(
        "🌈 Select Colour Theme",
        [
            "Vibrant Colors",
            "Pastel Colors",
            "Earthy Natural Colors",
            "Traditional Indian Colors",
            "Monochrome Black & White"
        ]
    )

    complexity = st.selectbox(
        "🔍 Detail Level",
        [
            "Beginner Friendly",
            "Medium Detail",
            "Highly Intricate"
        ]
    )

# -----------------------------------
# Image Size
# -----------------------------------

image_size = st.selectbox(
    "🖼️ Image Size",
    [
        "1024x1024",
        "1536x1024",
        "1024x1536"
    ]
)

# -----------------------------------
# Prompt Builder
# -----------------------------------


def build_prompt(theme, style, color, detail):

    prompt = f"""
Create a professional AI artwork.

Theme:
{theme}

Art Style:
{style}

Color Theme:
{color}

Complexity:
{detail}

Artwork Requirements:
- High-quality professional artwork
- Strong visual storytelling
- Balanced composition
- Suitable for inspiration and education
- No text or letters
"""

    if style == "Mandala":

        prompt += """
Style Instructions:
- Traditional and modern fusion mandala
- Circular symmetry
- Sacred geometry
- Radial patterns
- Multiple concentric layers
- Intricate ornamental details
- Meditation-inspired aesthetic
"""

    elif style == "Gond Art":

        prompt += """
Style Instructions:
- Authentic Gond tribal art
- Traditional Indian folk patterns
- Nature-inspired storytelling
- Birds, animals, trees, and forests
- Fine repetitive decorative patterns
- Dot and line artwork
- Hand-painted village art feeling
"""

    elif style == "Madhubani Art":

        prompt += """
Style Instructions:
- Traditional Mithila painting style
- Bold outlines
- Decorative floral motifs
- Nature symbolism
- Intricate filling patterns
- Traditional border design
"""

    elif style == "Warli Art":

        prompt += """
Style Instructions:
- Traditional Warli tribal art
- White figures on earthy background
- Geometric human forms
- Village life storytelling
- Nature and community scenes
- Simple yet expressive composition
"""

    else:

        prompt += """
Style Instructions:
- Modern digital illustration
- Contemporary artistic expression
- Creative composition
- Professional visual design
- High-end digital artwork
"""

    prompt += """
Avoid:
- Text
- Words
- Numbers
- Logos
- Watermarks
- Blurry details
- Distorted anatomy
- Low-quality rendering

Generate a high-resolution masterpiece.
"""

    return prompt


# -----------------------------------
# Generate Image
# -----------------------------------


def generate_image(client, prompt, size):

    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size=size
    )

    image_base64 = response.data[0].b64_json

    return base64.b64decode(image_base64)


# -----------------------------------
# Generate Button
# -----------------------------------

if st.button("✨ Generate Artwork", use_container_width=True):

    if not api_key:
        st.error("Please enter your OpenAI API key.")
        st.stop()

    if not inspiration_word:
        st.error("Please enter an inspiration theme.")
        st.stop()

    try:

        client = OpenAI(api_key=api_key)

        final_prompt = build_prompt(
            inspiration_word,
            art_style,
            colour_theme,
            complexity
        )

        with st.expander("View Generated Prompt"):
            st.code(final_prompt)

        with st.spinner("🎨 Creating artwork..."):

            image = generate_image(
                client,
                final_prompt,
                image_size
            )

        st.success("Artwork generated successfully!")

        st.image(
            image,
            caption=f"{art_style} | {inspiration_word}",
            use_container_width=True
        )

        st.download_button(
            label="⬇️ Download Artwork",
            data=image,
            file_name=f"{inspiration_word.replace(' ','_')}_{art_style.replace(' ','_')}.png",
            mime="image/png"
        )

    except Exception as e:

        st.error(f"Error: {str(e)}")