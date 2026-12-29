import streamlit as st
import pandas as pd
from datetime import date

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Student Expense Tracker",
    page_icon="🎓",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #f3f6fc;
}
h1 {
    color: #17365d;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #e0e6ef;
}
</style>
""", unsafe_allow_html=True)

# SESSION STATE
if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame(
        columns=["Date", "Category", "Description", "Amount"]
    )

if "pocket_money" not in st.session_state:
    st.session_state.pocket_money = 10000.0

if "student_name" not in st.session_state:
    st.session_state.student_name = "Student"

# SIDEBAR
st.sidebar.title("🎓 Student Finance")
st.sidebar.write("Smart Student Expense Management")

page = st.sidebar.radio(
    "MENU",
    [
        "Dashboard",
        "Student Profile",
        "Add Expense",
        "Expense History",
        "Budget Planner",
        "Savings Analysis"
    ]
)

df = st.session_state.expenses.copy()
today = date.today()

if not df.empty:
    df["Date"] = pd.to_datetime(df["Date"]).dt.date

# CURRENT MONTH DATA
if not df.empty:
    monthly_df = df[
        df["Date"].apply(
            lambda x: x.month == today.month
            and x.year == today.year
        )
    ]
else:
    monthly_df = df

total_expense = monthly_df["Amount"].sum()
pocket_money = st.session_state.pocket_money
balance = pocket_money - total_expense

# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("🎓 Student Expense Tracker")

    st.write(
        f"Welcome, {st.session_state.student_name}! "
        "Manage your money and save for your future."
    )

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Monthly Pocket Money",
        f"₹{pocket_money:,.0f}"
    )

    c2.metric(
        "Total Expenses",
        f"₹{total_expense:,.0f}"
    )

    c3.metric(
        "Remaining Balance",
        f"₹{balance:,.0f}"
    )

    c4.metric(
        "Transactions",
        len(monthly_df)
    )

    st.divider()

    st.subheader("📊 Monthly Budget Usage")

    if pocket_money > 0:
        percentage = total_expense / pocket_money

        st.progress(min(percentage, 1.0))

        st.write(
            f"You have used {percentage * 100:.1f}% "
            "of your pocket money."
        )

    if balance < 0:
        st.error("You have exceeded your pocket money!")
    elif pocket_money > 0 and percentage > 0.8:
        st.warning("Careful! Your expenses are getting high.")
    else:
        st.success("Good job! Your spending is under control.")

    st.divider()

    if not monthly_df.empty:

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Category-wise Expenses")

            category = monthly_df.groupby(
                "Category"
            )["Amount"].sum()

            st.bar_chart(category)

        with col2:
            st.subheader("Daily Expenses")

            daily = monthly_df.groupby(
                "Date"
            )["Amount"].sum()

            daily.index = daily.index.astype(str)

            st.line_chart(daily)

        st.subheader("Recent Expenses")

        st.dataframe(
            monthly_df.tail(5),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No expenses added yet. Start tracking your money!")

# ==========================================
# STUDENT PROFILE
# ==========================================

elif page == "Student Profile":

    st.title("👨‍🎓 Student Profile")

    with st.form("profile"):

        name = st.text_input(
            "Student Name",
            value=st.session_state.student_name
        )

        college = st.text_input("College Name")

        course = st.text_input("Course / Branch")

        year = st.selectbox(
            "Academic Year",
            ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        )

        roll = st.text_input("Roll Number")

        submitted = st.form_submit_button("Save Profile")

        if submitted:
            if name.strip():
                st.session_state.student_name = name
                st.session_state.college = college
                st.session_state.course = course
                st.session_state.year = year
                st.session_state.roll = roll

                st.success("Student profile saved successfully!")
            else:
                st.error("Please enter student name.")

    st.divider()

    st.subheader("Student Information")

    st.write("Name:", st.session_state.student_name)
    st.write("College:", st.session_state.get("college", "Not entered"))
    st.write("Course:", st.session_state.get("course", "Not entered"))
    st.write("Year:", st.session_state.get("year", "Not entered"))
    st.write("Roll Number:", st.session_state.get("roll", "Not entered"))

# ==========================================
# ADD EXPENSE
# ==========================================

elif page == "Add Expense":

    st.title("➕ Add Student Expense")

    with st.form("expense_form"):

        expense_date = st.date_input(
            "Expense Date",
            value=today
        )

        category = st.selectbox(
            "Expense Category",
            [
                "Food",
                "Travel",
                "Books",
                "College Fees",
                "Shopping",
                "Mobile Recharge",
                "Entertainment",
                "Hostel",
                "Other"
            ]
        )

        description = st.text_input(
            "Description",
            placeholder="Example: Lunch, Bus Ticket, Notebook"
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=10.0
        )

        submit = st.form_submit_button(
            "Add Expense",
            use_container_width=True
        )

        if submit:

            if not description.strip():
                st.error("Enter expense description.")

            elif amount <= 0:
                st.error("Enter a valid amount.")

            else:

                new_expense = pd.DataFrame([{
                    "Date": expense_date,
                    "Category": category,
                    "Description": description,
                    "Amount": amount
                }])

                st.session_state.expenses = pd.concat(
                    [
                        st.session_state.expenses,
                        new_expense
                    ],
                    ignore_index=True
                )

                st.success("Student expense added successfully!")

# ==========================================
# EXPENSE HISTORY
# ==========================================

elif page == "Expense History":

    st.title("📋 Student Expense History")

    df = st.session_state.expenses.copy()

    if not df.empty:

        search = st.text_input("Search Expense")

        if search:
            df = df[
                df["Description"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Download Expense Report")

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download CSV",
            csv,
            "student_expenses.csv",
            "text/csv"
        )

        st.divider()

        st.subheader("Delete Expense")

        original = st.session_state.expenses.copy()

        selected = st.selectbox(
            "Select expense",
            original.index,
            format_func=lambda i: (
                f"{original.loc[i, 'Description']} - "
                f"₹{original.loc[i, 'Amount']}"
            )
        )

        if st.button("Delete Selected Expense"):

            st.session_state.expenses = (
                original.drop(selected).reset_index(drop=True)
            )

            st.success("Expense deleted!")
            st.rerun()

    else:
        st.info("No expense records available.")

# ==========================================
# BUDGET PLANNER
# ==========================================

elif page == "Budget Planner":

    st.title("🎯 Student Budget Planner")

    new_budget = st.number_input(
        "Enter Monthly Pocket Money (₹)",
        min_value=0.0,
        value=float(st.session_state.pocket_money),
        step=500.0
    )

    if st.button("Update Pocket Money"):

        st.session_state.pocket_money = new_budget

        st.success("Pocket money updated successfully!")

    st.divider()

    st.metric("Monthly Pocket Money", f"₹{pocket_money:,.2f}")
    st.metric("Monthly Spending", f"₹{total_expense:,.2f}")
    st.metric("Available Balance", f"₹{balance:,.2f}")

    if pocket_money > 0:
        st.subheader("Budget Progress")
        st.progress(min(total_expense / pocket_money, 1.0))

# ==========================================
# SAVINGS ANALYSIS
# ==========================================

elif page == "Savings Analysis":

    st.title("💰 Student Savings Analysis")

    st.write("Understand how much money you can save.")

    c1, c2 = st.columns(2)

    c1.metric("Pocket Money", f"₹{pocket_money:,.2f}")
    c2.metric("Total Expenses", f"₹{total_expense:,.2f}")

    st.divider()

    st.subheader("Your Savings")

    savings = max(balance, 0)

    st.metric("Available Savings", f"₹{savings:,.2f}")

    if pocket_money > 0:
        savings_percentage = savings / pocket_money * 100

        st.write(
            f"Savings Percentage: {savings_percentage:.1f}%"
        )

        st.progress(savings_percentage / 100)

    if savings > 0:
        st.success("Great! You have money available to save.")
    else:
        st.warning("Try reducing your expenses to save money.")

    st.subheader("Savings Goal")

    goal = st.number_input(
        "Enter Your Savings Goal (₹)",
        min_value=0.0,
        value=5000.0,
        step=500.0
    )

    if goal > 0:
        st.write(
            f"Goal Progress: {min(savings / goal * 100, 100):.1f}%"
        )

        st.progress(min(savings / goal, 1.0))

        if savings >= goal:
            st.success("Congratulations! Your savings goal is reached.")
        else:
            st.info(
                f"You need ₹{goal - savings:,.2f} more "
                "to reach your goal."
            )

# FOOTER

st.sidebar.divider()
st.sidebar.caption("🎓 Student Expense Tracker")
st.sidebar.caption("Built with Python & Streamlit")