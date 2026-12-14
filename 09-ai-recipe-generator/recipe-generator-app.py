import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI Chef - Recipe Generator", layout = "centered")
st.title("AI Chef - Recipe Generator")
st.write("Enter the indgredients you have on hand and generate a custom recipe.")
st.divider()

with st.sidebar:
    st.subheader("Recipe Preferences")
    cuisine = st.selectbox(
        "Cuisine",
        ["Any", "India", "Italian", "Mexican", "Asian", "Mediterranean"],
    )
    diet = st.selectbox(
        "Dietary Preference",
        ["None", "Vegetarian", "Vegan", "High-Protein", "Gluten-Free"],
    )
    max_time = st.slider("Max Cooking Time (minutes)", 10, 120, 30, step=5)
    
ingredients = st.text_area(
    "Ingredients",
    placeholder= "e.g., chicken, garlic, olive oil, lemon, salt, pepper",
)

prompt = ChatPromptTemplate.from_template(
    "You are an expert chat who creates pratical, delicious recipes from available ingredients.\n"
    "Ingredients available: {ingredients}\n"
    "Cuisine preference: {cuisine}\n"
    "Dietary preference: {diet}\n"
    "Maximum preference: {max_time} minutes\n\n"
    "Suggest one complete recipe with:\n"
    "1. Recipe Title\n"
    "2. Prep & Cook Time + Servings\n"
    "3. Ingredients list (with measurements)\n"
    "4. Step-by-Step Instructions\n"
    "5. One quick chef's tip"
)    

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", max_retries=1)
recipe_chain = prompt | llm | StrOutputParser()

if st.button("Generate Recipe"):
    if not ingredients.strip():
        st.error("Please enter some ingredients first.")
    else:
        with st.spinner("Cooking up a recipe..."):
            try:
                recipe = recipe_chain.invoke(
                    {
                        "ingredients": ingredients,
                        "cuisine": cuisine,
                        "diet": diet,
                        "max_time": max_time,
                    }
                )
                st.snow()
                st.markdown(recipe)
            except Exception as e:
                st.error(f"An error occurred: {e}")           
                
                 