
import streamlit as st
from datetime import datetime
import uuid

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Campus Cravings",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LIGHT THEME CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: #f8fafc;
    color: #172033;
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e9edf3;
}

.hero {
    background: linear-gradient(115deg, #ff7043, #ff9a62);
    padding: 38px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
}

.hero p {
    color: white;
    font-size: 16px;
}

.food-card {
    background: white;
    padding: 17px;
    border-radius: 18px;
    border: 1px solid #edf0f5;
    min-height: 145px;
    margin-bottom: 10px;
}

.food-emoji {
    font-size: 42px;
}

.food-name {
    font-size: 18px;
    font-weight: 700;
    color: #202b3c;
}

.food-desc {
    font-size: 12px;
    color: #778196;
}

.food-price {
    color: #f06435;
    font-weight: 800;
    font-size: 19px;
}

.section-title {
    font-size: 25px;
    font-weight: 800;
    color: #202b3c;
    margin-top: 20px;
}

.stat-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #edf0f5;
    text-align: center;
}

.stat-number {
    font-size: 25px;
    font-weight: 800;
    color: #f06435;
}

.stat-label {
    color: #778196;
    font-size: 13px;
}

div.stButton > button {
    background: #ff7043;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    min-height: 40px;
}

div.stButton > button:hover {
    background: #e85b30;
    color: white;
    border: none;
}

div[data-testid="stDownloadButton"] button {
    background: #25364d;
    color: white;
    border-radius: 10px;
}

hr {
    border-color: #edf0f5;
}
</style>
""", unsafe_allow_html=True)


# ---------------- FOOD MENU ----------------
FOODS = [
    {"id": 1, "name": "Idli Sambar", "category": "Breakfast", "price": 40, "emoji": "🥘", "desc": "Soft idli with tasty sambar"},
    {"id": 2, "name": "Masala Dosa", "category": "Breakfast", "price": 60, "emoji": "🥞", "desc": "Crispy dosa with potato masala"},
    {"id": 3, "name": "Puri", "category": "Breakfast", "price": 45, "emoji": "🫓", "desc": "Hot puri with curry"},
    {"id": 4, "name": "Veg Meals", "category": "Lunch", "price": 90, "emoji": "🍛", "desc": "Complete delicious veg meals"},
    {"id": 5, "name": "Chicken Biryani", "category": "Lunch", "price": 140, "emoji": "🍗", "desc": "Spicy and flavourful biryani"},
    {"id": 6, "name": "Fried Rice", "category": "Lunch", "price": 100, "emoji": "🍚", "desc": "Delicious vegetable fried rice"},
    {"id": 7, "name": "Veg Burger", "category": "Fast Food", "price": 70, "emoji": "🍔", "desc": "Fresh burger with crispy patty"},
    {"id": 8, "name": "Cheese Pizza", "category": "Fast Food", "price": 120, "emoji": "🍕", "desc": "Cheesy pizza with toppings"},
    {"id": 9, "name": "French Fries", "category": "Fast Food", "price": 60, "emoji": "🍟", "desc": "Golden crispy fries"},
    {"id": 10, "name": "Samosa", "category": "Snacks", "price": 20, "emoji": "🥟", "desc": "Crispy potato samosa"},
    {"id": 11, "name": "Sandwich", "category": "Snacks", "price": 50, "emoji": "🥪", "desc": "Fresh vegetable sandwich"},
    {"id": 12, "name": "Veg Puff", "category": "Snacks", "price": 25, "emoji": "🥐", "desc": "Flaky vegetable puff"},
    {"id": 13, "name": "Cold Coffee", "category": "Beverages", "price": 50, "emoji": "🥤", "desc": "Chilled creamy coffee"},
    {"id": 14, "name": "Fresh Juice", "category": "Beverages", "price": 40, "emoji": "🧃", "desc": "Fresh seasonal fruit juice"},
    {"id": 15, "name": "Milkshake", "category": "Beverages", "price": 60, "emoji": "🥛", "desc": "Delicious chilled milkshake"},
]


# ---------------- SESSION STATE ----------------
if "cart" not in st.session_state:
    st.session_state.cart = {}

if "orders" not in st.session_state:
    st.session_state.orders = []

if "last_order" not in st.session_state:
    st.session_state.last_order = None

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "student_room" not in st.session_state:
    st.session_state.student_room = ""


# ---------------- HELPER FUNCTIONS ----------------
def add_to_cart(food_id):
    st.session_state.cart[food_id] = (
        st.session_state.cart.get(food_id, 0) + 1
    )

def change_quantity(food_id, amount):
    new_quantity = st.session_state.cart.get(food_id, 0) + amount

    if new_quantity <= 0:
        st.session_state.cart.pop(food_id, None)
    else:
        st.session_state.cart[food_id] = new_quantity

def get_cart_total():
    total = 0
    for food_id, quantity in st.session_state.cart.items():
        food = next((f for f in FOODS if f["id"] == food_id), None)
        if food:
            total += food["price"] * quantity
    return total

def create_receipt(order):
    lines = [
        "CAMPUS CRAVINGS",
        "Campus Food Ordering Receipt",
        "=" * 35,
        f"Order ID: {order['id']}",
        f"Date: {order['date']}",
        f"Student: {order['student']}",
        f"Pickup Location: {order['room']}",
        "-" * 35,
    ]

    for item in order["items"]:
        lines.append(
            f"{item['name']} x {item['quantity']} = Rs. {item['amount']}"
        )

    lines.extend([
        "-" * 35,
        f"Subtotal: Rs. {order['subtotal']:.2f}",
        f"Tax (5%): Rs. {order['tax']:.2f}",
        f"TOTAL: Rs. {order['total']:.2f}",
        "=" * 35,
        "Thank you for ordering with us!"
    ])

    return "\n".join(lines)


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("# 🍔 Campus")
    st.markdown("## Cravings")
    st.caption("Your campus food destination")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["🏠 Home", "🍽️ Food Menu", "🛒 My Cart", "📦 My Orders"],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### 👤 Student Details")

    st.session_state.student_name = st.text_input(
        "Student Name",
        value=st.session_state.student_name,
        placeholder="Enter your name"
    )

    st.session_state.student_room = st.text_input(
        "Room / Pickup Location",
        value=st.session_state.student_room,
        placeholder="e.g. Hostel Block A"
    )

    st.divider()
    st.caption("Made with ❤️ for Campus Students")


# ---------------- HEADER ----------------
cart_count = sum(st.session_state.cart.values())

col1, col2 = st.columns([5, 1])
with col1:
    st.markdown("### 🍔 CAMPUS CRAVINGS")
    st.caption("Fresh Food • Quick Ordering • Happy Campus")
with col2:
    st.markdown(f"### 🛒 {cart_count} Items")

st.divider()


# ---------------- HOME PAGE ----------------
if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <h1>Good Food. Great Mood! 🍕</h1>
        <p>Your favourite campus food is just one click away.</p>
        <h3>Delicious meals at student-friendly prices!</h3>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">15+</div>
            <div class="stat-label">Food Items</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">5</div>
            <div class="stat-label">Food Categories</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{cart_count}</div>
            <div class="stat-label">Items in Your Cart</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">🔥 Popular Foods</div>',
                unsafe_allow_html=True)

    popular = [5, 7, 8, 2]
    cols = st.columns(4)

    for col, food_id in zip(cols, popular):
        food = next(f for f in FOODS if f["id"] == food_id)

        with col:
            st.markdown(
                f"""
                <div class="food-card">
                    <div class="food-emoji">{food['emoji']}</div>
                    <div class="food-name">{food['name']}</div>
                    <div class="food-desc">{food['desc']}</div>
                    <div class="food-price">₹{food['price']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button("Add to Cart", key=f"home_{food_id}",
                         use_container_width=True):
                add_to_cart(food_id)
                st.success(f"{food['name']} added!")
                st.rerun()

    st.info("👉 Open Food Menu to explore all available dishes.")


# ---------------- FOOD MENU PAGE ----------------
elif page == "🍽️ Food Menu":

    st.title("🍽️ Explore Our Menu")
    st.write("Choose your favourite food and add it to your cart.")

    search = st.text_input(
        "🔍 Search Food",
        placeholder="Search dosa, pizza, biryani..."
    )

    categories = [
        "All Categories",
        "Breakfast",
        "Lunch",
        "Snacks",
        "Fast Food",
        "Beverages"
    ]

    category = st.selectbox("Choose Food Category", categories)

    filtered_foods = []

    for food in FOODS:
        matches_category = (
            category == "All Categories"
            or food["category"] == category
        )
        matches_search = search.lower() in food["name"].lower()

        if matches_category and matches_search:
            filtered_foods.append(food)

    st.markdown(
        f"### {len(filtered_foods)} Food Items Available"
    )

    if not filtered_foods:
        st.warning("No food items found. Try another search.")
    else:
        cols = st.columns(3)

        for index, food in enumerate(filtered_foods):
            with cols[index % 3]:
                st.markdown(
                    f"""
                    <div class="food-card">
                        <div class="food-emoji">{food['emoji']}</div>
                        <div class="food-name">{food['name']}</div>
                        <div class="food-desc">{food['desc']}</div>
                        <p>📂 {food['category']}</p>
                        <div class="food-price">₹{food['price']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "➕ Add to Cart",
                    key=f"menu_{food['id']}",
                    use_container_width=True
                ):
                    add_to_cart(food["id"])
                    st.success(f"{food['name']} added to cart!")
                    st.rerun()


# ---------------- CART PAGE ----------------
elif page == "🛒 My Cart":

    st.title("🛒 Your Shopping Cart")

    if not st.session_state.cart:
        st.info("Your cart is empty. Explore the food menu to add items.")
    else:
        subtotal = get_cart_total()

        for food_id in list(st.session_state.cart.keys()):
            food = next(
                (f for f in FOODS if f["id"] == food_id),
                None
            )

            if food is None:
                continue

            quantity = st.session_state.cart[food_id]

            with st.container(border=True):
                c1, c2, c3, c4 = st.columns([3, 1, 1, 1])

                with c1:
                    st.markdown(f"### {food['emoji']} {food['name']}")
                    st.caption(f"₹{food['price']} per item")

                with c2:
                    st.write("Quantity")
                    st.write(f"**{quantity}**")

                with c3:
                    st.write("Amount")
                    st.write(f"**₹{food['price'] * quantity}**")

                with c4:
                    st.write("Manage")
                    if st.button("➖", key=f"minus_{food_id}"):
                        change_quantity(food_id, -1)
                        st.rerun()

                    if st.button("➕", key=f"plus_{food_id}"):
                        change_quantity(food_id, 1)
                        st.rerun()

                    if st.button("🗑️", key=f"remove_{food_id}"):
                        st.session_state.cart.pop(food_id, None)
                        st.rerun()

        st.divider()

        subtotal = get_cart_total()
        tax = round(subtotal * 0.05, 2)
        total = round(subtotal + tax, 2)

        st.markdown("### 🧾 Bill Summary")

        b1, b2 = st.columns(2)

        with b1:
            st.write("Subtotal")
            st.write("Tax (5%)")
            st.markdown("### Total Amount")

        with b2:
            st.write(f"₹{subtotal:.2f}")
            st.write(f"₹{tax:.2f}")
            st.markdown(f"### ₹{total:.2f}")

        st.caption("Tax is calculated as a demo estimate. Confirm actual tax rules before deployment.")

        st.divider()

        st.subheader("📍 Order Details")

        if st.button(
            "✅ PLACE ORDER",
            type="primary",
            use_container_width=True
        ):
            if not st.session_state.student_name.strip():
                st.error("Please enter your student name in the sidebar.")
            elif not st.session_state.student_room.strip():
                st.error("Please enter your pickup location in the sidebar.")
            else:
                items = []

                for food_id, quantity in st.session_state.cart.items():
                    food = next(
                        f for f in FOODS if f["id"] == food_id
                    )

                    items.append({
                        "name": food["name"],
                        "quantity": quantity,
                        "amount": food["price"] * quantity
                    })

                order = {
                    "id": "CC" + uuid.uuid4().hex[:8].upper(),
                    "date": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
                    "student": st.session_state.student_name.strip(),
                    "room": st.session_state.student_room.strip(),
                    "items": items,
                    "subtotal": subtotal,
                    "tax": tax,
                    "total": total,
                    "status": "Confirmed"
                }

                st.session_state.pending_order = order
                st.rerun()

        # Order confirmation
        if st.session_state.get("pending_order"):
            order = st.session_state.pending_order

            st.divider()
            st.success("Your order details are ready!")

            st.markdown(f"### Order ID: `{order['id']}`")
            st.write(f"Student: {order['student']}")
            st.write(f"Pickup Location: {order['room']}")
            st.write(f"Total: ₹{order['total']:.2f}")

            st.warning("Please confirm your order to complete the booking.")

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:
                if st.button(
                    "🎉 CONFIRM ORDER",
                    type="primary",
                    use_container_width=True
                ):
                    st.session_state.orders.append(order)
                    st.session_state.last_order = order
                    st.session_state.cart = {}
                    st.session_state.pending_order = None
                    st.session_state.order_success = True
                    st.rerun()

            with cancel_col:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.pending_order = None
                    st.rerun()

    if st.session_state.get("order_success", False):
        st.success("🎉 Your order has been confirmed successfully!")
        st.session_state.order_success = False


# ---------------- ORDERS PAGE ----------------
elif page == "📦 My Orders":

    st.title("📦 My Orders")
    st.write("Check your order history and download your bill.")

    if not st.session_state.orders:
        st.info("You haven't placed any orders yet.")
    else:
        for order in reversed(st.session_state.orders):
            with st.expander(
                f"🧾 {order['id']} | ₹{order['total']:.2f} | {order['status']}"
            ):
                st.write(f"Student: {order['student']}")
                st.write(f"Date: {order['date']}")
                st.write(f"Pickup: {order['room']}")

                for item in order["items"]:
                    st.write(
                        f"- {item['name']} x {item['quantity']} "
                        f"= ₹{item['amount']}"
                    )

                st.divider()
                st.write(f"Subtotal: ₹{order['subtotal']:.2f}")
                st.write(f"Tax: ₹{order['tax']:.2f}")
                st.markdown(f"### Total: ₹{order['total']:.2f}")

                receipt = create_receipt(order)

                st.download_button(
                    "📥 Download Bill",
                    data=receipt,
                    file_name=f"{order['id']}_receipt.txt",
                    mime="text/plain",
                    key=f"receipt_{order['id']}"
                )

    if st.session_state.last_order:
        st.divider()
        st.markdown("### 🧾 Latest Order Bill")

        last_receipt = create_receipt(st.session_state.last_order)

        st.download_button(
            "Download Latest Receipt",
            data=last_receipt,
            file_name="campus_cravings_bill.txt",
            mime="text/plain",
            key="latest_receipt"
        )


# ---------------- FOOTER ----------------
st.divider()

st.markdown(
    """
    <center>
        <p style="color:#8993a4;">
        🍔 Campus Cravings | Smart Campus Food Ordering System<br>
        Fresh Food • Easy Ordering • Happy Students ❤️
        </p>
    </center>
    """,
    unsafe_allow_html=True
)