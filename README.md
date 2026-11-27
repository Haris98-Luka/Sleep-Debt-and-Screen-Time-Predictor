Sleep Debt and Screen Time Predictor

This is a Streamlit project I made for my university course. It looks at how much time people spend on their phones and how that relates to their sleep, and it gives an estimate of sleep debt (8 hours minus the hours slept).

Users have to sign up and log in before they can open the dashboard. Account details are stored in a SQLite database and passwords are hashed with bcrypt.

The dashboard has three pages. The overview page shows average screen time, sleep hours and sleep debt. The charts page shows screen time against sleep and the spread of sleep debt, with a filter for stress level. The predict page takes screen time and stress level and shows a low, medium or high sleep debt result. The prediction is only a simple formula for now, and I plan to replace it with a trained model.

Files:
app.py - starts the app and shows login or the dashboard
auth.py - login and signup pages
database.py - user database and password hashing
dashboard.py - the dashboard pages

To run it:
pip install -r requirements.txt
streamlit run app.py
