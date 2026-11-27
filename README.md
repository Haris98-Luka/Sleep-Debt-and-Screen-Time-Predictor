# Sleep Debt & Screen Time Predictor

## About the project

This is a Streamlit project I made for my university course. It looks at how much time people spend on their phones and how that relates to their sleep. Sleep debt here means the recommended 8 hours of sleep minus the hours a person actually sleeps.

Users must sign up and log in before they can open the dashboard. Account details are saved in a SQLite database and passwords are hashed with bcrypt, so they are never stored as plain text.

The dashboard has three pages:
- Overview: average screen time, average sleep hours and average sleep debt, with a preview of the data.
- Charts: screen time against sleep hours, and the spread of sleep debt, with a filter for stress level.
- Predict: enter screen time and stress level and get a low, medium or high sleep debt result.

The prediction is only a simple formula for now. A trained machine learning model will replace it later.

## Dataset

The project is based on the Smartphone Usage and Addiction Analysis dataset from Kaggle. It has about 7,500 rows, and each row is one person. The columns include:
- age and gender
- daily screen time, social media hours, gaming hours and work or study hours
- sleep hours
- notifications per day and app opens per day
- weekend screen time
- stress level and academic or work impact
- addiction level and an addicted label (0 or 1)

The dataset file is not included in this repository. The dashboard currently runs on sample data generated inside dashboard.py, so the app works without downloading anything. Sleep debt is calculated from the sleep hours column.

## Installation

You need Python 3.9 or newer.

1. Clone the repository:
   git clone https://github.com/Haris98-Luka/Sleep-Debt-and-Screen-Time-Predictor.git

2. Go into the project folder:
   cd Sleep-Debt-and-Screen-Time-Predictor

3. (Optional) Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate

4. Install the required packages:
   pip install -r requirements.txt

## Running the app

1. Make sure you are inside the project folder.
2. Start the app:
   streamlit run app.py
3. Your browser will open the app, usually at http://localhost:8501. If it does not open, copy that address into your browser.
4. On the first run, go to Sign Up and create an account. Use a username of 3 to 20 characters (letters, numbers or underscore), a valid email, and a password of at least 8 characters with a letter and a number.
5. Log in with your username and password to open the dashboard. Use the menu in the sidebar to move between pages, and the Log out button to leave.

The users.db database file is created automatically the first time you run the app.

## Project files

- app.py: starts the app and shows either the login page or the dashboard
- auth.py: login and signup pages
- database.py: user database and password hashing
- dashboard.py: the dashboard pages and charts
- requirements.txt: list of packages needed
