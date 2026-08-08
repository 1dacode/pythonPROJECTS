import streamlit as st

st.set_page_config(page_title="BMI Calculator", layout="wide")

toLbs = 703
KG_PER_LB = 0.45359237
M_PER_INCH = 0.0254

left, right = st.columns([2, 1])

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

# ---------------- RIGHT: UNIT CONVERTER ----------------
with right:
    st.header("Unit Converter")

    st.subheader("Weight")
    weight_direction = st.radio(
        "Convert:", ["lbs → kg", "kg → lbs"], key="weight_dir"
    )
    weight_value = st.number_input(
        "Weight value:", min_value=0.0, format="%.2f", key="weight_val"
    )
    if weight_direction == "lbs → kg":
        converted_weight = weight_value * KG_PER_LB
        st.write(f"**{weight_value:.2f} lbs = {converted_weight:.2f} kg**")
    else:
        converted_weight = weight_value / KG_PER_LB
        st.write(f"**{weight_value:.2f} kg = {converted_weight:.2f} lbs**")

    st.markdown("---")

    st.subheader("Height")
    height_direction = st.radio(
        "Convert:", ["inches → m", "m → inches"], key="height_dir"
    )
    height_value = st.number_input(
        "Height value:", min_value=0.0, format="%.2f", key="height_val"
    )
    if height_direction == "inches → m":
        converted_height = height_value * M_PER_INCH
        st.write(f"**{height_value:.2f} in = {converted_height:.4f} m**")
    else:
        converted_height = height_value / M_PER_INCH
        st.write(f"**{height_value:.2f} m = {converted_height:.2f} in**")