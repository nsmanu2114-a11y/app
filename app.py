import streamlit as st

st.set_page_config(page_title="MediVita Health App", page_icon="🩺")

st.title("🩺 MediVita BMI Health Calculator")
st.write("Check your Body Mass Index (BMI) instantly.")

# User Inputs
weight = st.number_input("Enter your weight (kg):", min_value=1.0)
height = st.number_input("Enter your height (meters):", min_value=0.5)

# Calculate BMI
if st.button("Calculate BMI"):
    bmi = weight / (height ** 2)
    st.subheader(f"Your BMI is: {bmi:.2f}")

    # BMI Categories
    if bmi < 18.5:
        st.warning("You are Underweight. Consider a balanced diet.")
    elif 18.5 <= bmi < 24.9:
        st.success("You have Normal weight. Keep it up!")
    elif 25 <= bmi < 29.9:
        st.info("You are Overweight. Consider regular exercise.")
    else:
        st.error("You are Obese. Consult a healthcare professional.")

st.markdown("---")
st.caption("© 2026 MediVita Hospital Health App")