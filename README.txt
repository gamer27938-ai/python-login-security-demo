# Python Login Security Demo Website

This is a small practice login website built with Flask. It is not connected to Facebook.
Never ask users to enter Facebook or other real account passwords.

## Run on your Windows computer

1. Install Python 3.13 or newer.
2. Open Command Prompt in this folder.
3. Run: `py -m pip install -r requirements.txt`
4. Run: `py -m flask --app app run`
5. Open `http://127.0.0.1:5000` in your browser.

Demo credentials:
- Username: `testuser`
- Password: `MyPassword123`

## Publish online using Render (free demo hosting)

1. Create a GitHub account at https://github.com if you do not have one.
2. Create a new **public** GitHub repository, for example `python-login-security-demo`.
3. Upload `app.py`, `requirements.txt`, and the `templates` folder to that repository.
4. Sign in at https://render.com and choose **New +** → **Web Service**.
5. Connect your GitHub repository.
6. Set:
   - Language: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Instance Type: Free
7. In Render's Environment settings, add:
   - `SECRET_KEY` = a long random secret value
   - `DEMO_USERNAME` = your chosen demo username
   - `DEMO_PASSWORD` = a strong demo-only password
8. Click **Deploy**. Render will provide a public `onrender.com` URL after deployment.

Free Render services may sleep after 15 minutes without traffic and can take about a minute to wake up.
This is for learning and demonstrations, not production authentication. Do not use it to store real user accounts.
