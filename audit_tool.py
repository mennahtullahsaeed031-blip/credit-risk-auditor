import streamlit as st

# 
def predict_risk(income, loan, emp_length):
    if income == 0: return "Data Missing"
    ratio = loan / income
    if ratio > 0.45 or emp_length < 1:
        return "High Risk ⚠️"
    elif ratio > 0.25:
        return "Medium Risk 🟡"
    else:
        return "Low Risk ✅"

# تصميم الواجهة
st.title("🏦 AI Credit Auditor")
st.subheader("Credit Risk Assessment Tool")

col1, col2 = st.columns(2)
with col1:
    income = st.number_input("Annual Income ($)", min_value=0, value=50000)
    loan = st.number_input("Loan Amount ($)", min_value=0, value=10000)
with col2:
    emp_length = st.number_input("Employment Years", min_value=0, max_value=50, value=5)

if st.button("Analyze Application"):
    result = predict_risk(income, loan, emp_length)
    st.success(f"Assessment Result: {result}")
    ratio = loan / income
    if ratio > 0.45:
        st.warning("⚠️ Loan is too high compared to your income!")
    elif ratio > 0.25:
        st.info("🟡 Loan is moderate compared to your income.")
    else:
        st.success("✅ Loan is within safe range for your income.")