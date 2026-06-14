

import streamlit as st
from itertools import combinations


if "history" not in st.session_state:
    st.session_state.history = []
if "favorites" not in st.session_state:
    st.session_state.favorites = []

def hex_to_rgb(hex_color):
    hex_color = hex_color.replace("#", "")

    return tuple(
        int(hex_color[i:i+2], 16)
        for i in (0, 2, 4)
    )


def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(*rgb)
def mix_colors(color1, color2, ratio1, ratio2):

    rgb1 = hex_to_rgb(color1)
    rgb2 = hex_to_rgb(color2)

    total = ratio1 + ratio2

    mixed_rgb = tuple(
        round(
            (rgb1[i] * ratio1 + rgb2[i] * ratio2)
            / total
        )
        for i in range(3)
    )

    return rgb_to_hex(mixed_rgb)


st.title("🎨 Color Palette Generator")

# Number of colors
num_colors = st.number_input(
    "Number of Colors",
    min_value=2,
    max_value=20,
    value=3,
    step=1
)

# Dynamic color pickers
colors = []

st.subheader("Select Colors")

for i in range(num_colors):
    color = st.color_picker(
        f"Color {i+1}",
        value="#FFFFFF",
        key=f"color_{i}"
    )
    colors.append(color)

# Generate button
if st.button("Generate Combinations"):

    st.success(
        f"Generated combinations for {len(colors)} colors"
    )

    pair_count = 0

    for color1, color2 in combinations(colors, 2):

        pair_count += 1

        st.markdown("---")

        st.subheader(
            f"Pair {pair_count}: {color1} + {color2}"
        )

        for percent in range(0, 101, 10):

            mixed = mix_colors(
                color1,
                color2,
                percent,
                100 - percent
            )

            col1, col2, col3 = st.columns(
                [1, 1, 3]
            )

            with col1:
                st.write(
                    f"{percent}:{100-percent}"
                )

            with col2:
                st.write(mixed)

            with col3:
                st.markdown(
                    f"""
                    <div style="
                        background:{mixed};
                        height:40px;
                        border-radius:6px;
                        border:1px solid #999;
                    ">
                    </div>
                    """,
                    unsafe_allow_html=True
                )

st.title("Color Mixer")

color1 = st.color_picker("Color 1", "#19E374")
color2 = st.color_picker("Color 2", "#EBE64D")

ratio = st.slider(
    "Color 1 %",
    min_value=0,
    max_value=100,
    value=50
)

# Calculate ratios FIRST
color1_ratio = ratio
color2_ratio = 100 - ratio

# Show color boxes
c1, c2 = st.columns(2)

with c1:
    st.markdown(
        f"""
        <div style="
            background:{color1};
            padding:20px;
            border-radius:8px;
            text-align:center;
        ">
            <b>Color 1</b><br>
            {color1_ratio}%<br>
            {color1}
        </div>
        """,
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        f"""
        <div style="
            background:{color2};
            padding:20px;
            border-radius:8px;
            text-align:center;
        ">
            <b>Color 2</b><br>
            {color2_ratio}%<br>
            {color2}
        </div>
        """,
        unsafe_allow_html=True
    )

mixed = mix_colors(
    color1,
    color2,
    color1_ratio,
    color2_ratio
)

st.subheader(f"Result: {mixed}")

record = {
    "color1": color1,
    "color2": color2,
    "ratio1": color1_ratio,
    "ratio2": color2_ratio,
    "result": mixed
}

if record not in st.session_state.history:
    st.session_state.history.append(record)

st.subheader("🕒 History")

for i, item in enumerate(reversed(st.session_state.history)):
    st.write(
        f"{item['color1']} ({item['ratio1']}%) + "
        f"{item['color2']} ({item['ratio2']}%) "
        f"= {item['result']}"
    )

if st.button("Clear History"):
    st.session_state.history = []

st.markdown(
    f"""
    <div style="
        background:{mixed};
        height:100px;
        border-radius:10px;
        border:1px solid black;
    ">
    </div>
    """,
    unsafe_allow_html=True
)

if st.button("⭐ Add to Favorites"):
    fav = {
        "color1": color1,
        "color2": color2,
        "ratio1": color1_ratio,
        "ratio2": color2_ratio,
        "result": mixed
    }

    if fav not in st.session_state.favorites:
        st.session_state.favorites.append(fav)
st.subheader("⭐ Favorites")

for item in st.session_state.favorites:
    st.write(
        f"{item['result']} "
        f"({item['color1']} + {item['color2']})"
    )        