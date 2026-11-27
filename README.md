# Sleep Debt & Screen Time Predictor

An interactive Streamlit dashboard that shows how daily smartphone use relates to sleep and estimates a user's sleep debt (recommended 8 hours minus actual sleep).

## Features
- **Secure authentication:** separate login and signup with input validation. Passwords are hashed with bcrypt and stored in a SQLite database.
- **Overview page:** key metrics such as average screen time, sleep hours and sleep debt.
- **Visualizations:** interactive Plotly charts showing screen time against sleep and the distribution of sleep debt.
- **Sleep debt prediction:** enter screen time and stress level to get an estimated sleep debt level (Low, Medium or High). The current prediction is simulated; a trained machine learning model will replace it.

## Tech Stack
Python, Streamlit, Pandas, NumPy, Plotly, SQLite, bcrypt

## Project Structure
- `app.py` - entry point, shows the login page or the dashboard
- `auth.py` - login and signup pages
- `database.py` - SQLite user database and password hashing
- `dashboard.py` - dashboard pages and charts
- `requirements.txt` - project dependencies

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
