import streamlit as st

st.set_page_config(page_title="BMI Calculator", layout="wide")

toLbs = 703
KG_PER_LB = 0.45359237
M_PER_INCH = 0.0254

right, left = st.columns([1, 2])

# ---------------- RIGHT: UNIT CONVERTER ----------------
with right:
    st.header("Unit Converter")

    def clear_weight_result():
        st.session_state.pop("weight_result", None)

    st.subheader("Weight")
    weight_direction = st.radio(
        "Convert:", ["lbs → kg", "kg → lbs"], key="weight_dir",
        on_change=clear_weight_result
    )
    weight_value = st.number_input(
        "Weight value:", min_value=0.0, format="%.2f", key="weight_val",
        on_change=clear_weight_result
    )
    if st.button("Convert Weight"):
        if weight_value <= 0:
            st.error("Please enter a valid positive number.")
        else:
            if weight_direction == "lbs → kg":
                converted_weight = weight_value * KG_PER_LB
                st.session_state["weight_result"] = f"**{weight_value:.2f} lbs = {converted_weight:.2f} kg**"
            else:
                converted_weight = weight_value / KG_PER_LB
                st.session_state["weight_result"] = f"**{weight_value:.2f} kg = {converted_weight:.2f} lbs**"

    if "weight_result" in st.session_state:
        st.write(st.session_state["weight_result"])

    st.markdown("---")

    def clear_height_result():
        st.session_state.pop("height_result", None)

    st.subheader("Height")
    height_direction = st.radio(
        "Convert:", ["inches → m", "m → inches"], key="height_dir",
        on_change=clear_height_result
    )
    height_value = st.number_input(
        "Height value:", min_value=0.0, format="%.2f", key="height_val",
        on_change=clear_height_result
    )
    if st.button("Convert Height"):
        if height_value <= 0:
            st.error("Please enter a valid positive number.")
        else:
            if height_direction == "inches → m":
                converted_height = height_value * M_PER_INCH
                st.session_state["height_result"] = f"**{height_value:.2f} in = {converted_height:.4f} m**"
            else:
                converted_height = height_value / M_PER_INCH
                st.session_state["height_result"] = f"**{height_value:.2f} m = {converted_height:.2f} in**"

    if "height_result" in st.session_state:
        st.write(st.session_state["height_result"])

# ---------------- LEFT: BMI CALCULATOR ----------------
with left:
    st.title("BMI Calculator")

    weightUnit = st.radio("Select weight unit:", ["kg", "lbs"])

    if weightUnit == "kg":
        weight = st.number_input("Enter weight (kg):", min_value=0.0, format="%.2f")
        height = st.number_input("Enter height (m):", min_value=0.0, format="%.2f")
    else:
        weight = st.number_input("Enter weight (lbs):", min_value=0.0, format="%.2f")
        height = st.number_input("Enter height (inches):", min_value=0.0, format="%.2f")

    if st.button("Calculate BMI"):
        if height <= 0 or weight <= 0:
            st.error("Please enter valid positive numbers.")
        else:
            if weightUnit == "kg":
                BMI = weight / (height ** 2)
            else:
                BMI = (weight * toLbs) / (height ** 2)

            st.success(f"Your BMI is {BMI:.2f}")

            if BMI < 18.5:
                st.info("BMI category: UNDER-WEIGHT")
            elif BMI <= 24.9:
                st.info("BMI category: NORMAL")
            elif BMI <= 29.9:
                st.warning("BMI category: OVER-WEIGHT")
            else:
                st.error("BMI category: OBESE")