import streamlit as st
from src.utils.utils import load_env
from src.utils.utils import Cusine
from src.menu_generator import MenuGenerator


def main():
    load_env()
    st.title("Restaurant Menu Generator")
    cusine = st.sidebar.selectbox("Select Cusine", [cusine.value for cusine in Cusine])

    if cusine:
        menu_generator = MenuGenerator(cusine=cusine)
        response = menu_generator.generate_menu()
        print(response)
        st.header(response["restaurant_name"])
        st.subheader("Menu Items")
        for item in response["menu"]:
            st.write("- ", item.strip())
    else:
        st.write("Please select a cusine")


if __name__ == "__main__":
    main()
