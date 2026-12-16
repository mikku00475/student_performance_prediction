import streamlit as st
st.title("student performance prediction")
st.write("welcome to our project!")
x = [2,3,4,5,6,7,1,8]
y = [45,55,65,75,50,60,70,80]
st.subheader("study hours vs marks")
st.scatter_chart({"study hours": x, "marks": y }, x="study hours", y="marks")
n = len(x)
mean_x = sum(x) / n
mean_y = sum(y) / n
slope = sum((x[i]-mean_x)*(y[i]-mean_y) for i in range(n)) / sum((x[i]-mean_x)**2 for i in range(n))
intercept = mean_y - slope * mean_x
hours = st.number_input("Enter study hours",min_value=0.0)
if st.button("predict marks"):
    prediction = slope * hours + intercept 
    st.write("your study hours:",hours)
    st.success(f"predicted marks:{prediction:.2f}")