import streamlit as st
import asyncio
import httpx

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Supermarket Admin Panel", layout="wide")
st.title("Supermarket Admin Panel 🚀")

menu = ["Products", "Users"]
choice = st.sidebar.selectbox("Menu", menu)

async def fetch_products():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{API_URL}/products/")
        return r.json()

async def add_product(name, price, quantity):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{API_URL}/products/", json={"name": name, "price": price, "quantity": quantity})
        return r.json()

async def add_user(username, password):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{API_URL}/users/", json={"username": username, "password": password})
        return r.json()

if choice == "Products":
    st.subheader("Products Management")
    with st.form("Add Product"):
        name = st.text_input("Name")
        price = st.number_input("Price", min_value=0.0)
        quantity = st.number_input("Quantity", min_value=0)
        submitted = st.form_submit_button("Add Product")
        if submitted:
            asyncio.run(add_product(name, price, quantity))
            st.success("Product added!")

    st.markdown("### Product List")
    products = asyncio.run(fetch_products())
    st.table(products)

elif choice == "Users":
    st.subheader("Users Management")
    with st.form("Add User"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Add User")
        if submitted:
            asyncio.run(add_user(username, password))
            st.success("User added!")