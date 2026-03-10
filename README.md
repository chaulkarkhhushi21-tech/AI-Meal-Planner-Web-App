🍽️ AI Meal Planning Web Application

📌 Project Overview
This project is a Meal Planning Web Application developed using Python, Flask, HTML, CSS, and SQLite.
The main goal of this project is to help people decide what meals they should prepare every day without confusion or stress.
Many people — especially working women, housewives, students, and individuals living alone — often face the daily question:
“What should I cook today?”

This application provides a monthly meal plan with breakfast, lunch, and dinner suggestions based on the user’s food preferences.
The system generates a 31-day structured meal plan using a dataset of recipes and ingredients, helping users plan meals easily and save time.


💡 Problem Statement

Planning meals every day can be time-consuming and stressful. People often struggle to decide meals due to:
1. Busy work schedules
2. Lack of meal ideas
3. Decision fatigue
4. Difficulty organizing recipes
5. Repeating the same meals

Meal planning tools help reduce stress and save time by organizing recipes and automatically generating meal schedules.

This project attempts to solve that problem by providing a simple and automated meal planning solution.


🎯 Objective
The main objectives of this project are:
1. To create a web-based meal planning system
2. To generate a 31-day meal plan automatically
3. To allow users to select food preferences (Veg / Non-Veg / Both)
4. To provide recipe names and ingredients for meals
5. To simplify the daily decision-making process for cooking


👩‍🍳 Target Users
1. This system is designed to help:
2. Working professionals
3. Housewives
4. Students living alone
5. People with busy schedules
6. Anyone who struggles to decide daily meals

Meal planning applications are widely used because they save time, reduce decision fatigue, and simplify grocery planning.


⚙️ Technologies Used
Backend:
a. Python
b. Flask

Frontend:
a. HTML
b. CSS

Database:
SQLite

Data Processing:
Pandas

Dataset:
The application uses datasets containing recipes for:
a. Breakfast
b. Lunch
c. Dinner


✨ Features
✔ User Signup & Login
✔ Food Preference Selection
✔ Automatic 31-Day Meal Plan Generation
✔ Breakfast, Lunch, and Dinner Suggestions
✔ Recipe Names with Ingredients
✔ Simple and User-Friendly Interface


🧠 How It Works
1. User signs up or logs into the system.
2. The user selects their food preference:
Veg
Non-Veg
Both
3. The system reads recipe datasets.
4. Using Python and Pandas, it generates a 31-day meal plan.
5. The website displays meals for:
a. Breakfast
b. Lunch
c. Dinner


📂 Project Structure
Meal_Planner_Project
│
│ app.py
│ users.db
│ BREAKFAST DATA.xlsx
│ LUNCH DATA.xlsx
│ DINNER DATA.xlsx
│
├── templates
│   ├── login.html
│   ├── signup.html
│   ├── preference.html
│   └── meals.html
│
└── static
    └── style.css


🚀 How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/yourusername/meal-planner-project.git
2️⃣ Install Dependencies
pip install flask pandas openpyxl
3️⃣ Run the Application
python app.py
4️⃣ Open in Browser
http://127.0.0.1:5000


🔮 Future Improvements
✔ AI-based personalized meal recommendations
✔ Calorie and nutrition tracking
✔ Grocery list generation
✔ Mobile responsive UI
✔ Chatbot-based meal suggestions


📚 Conclusion
The Meal Planning Web Application simplifies the daily task of deciding what to cook by geerating structured meal plans based on user preferences.
It helps users save time, reduce stress, and organize their meals efficiently, making it especially helpful for people with busy lifestyles.