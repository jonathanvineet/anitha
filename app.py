import os
from flask import Flask, render_template_string, request, redirect, url_for, flash
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "supersecret")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

SIGNIN_FORM = """
<!doctype html>
<title>Sign In</title>
<h2>Sign in with your email</h2>
<form method="post">
  <input type="email" name="email" required placeholder="Enter your email">
  <button type="submit">Send Magic Link</button>
</form>
{% with messages = get_flashed_messages() %}
  {% if messages %}
    <ul>
    {% for message in messages %}
      <li>{{ message }}</li>
    {% endfor %}
    </ul>
  {% endif %}
{% endwith %}
"""

@app.route("/", methods=["GET", "POST"])
def signin():
    if request.method == "POST":
        email = request.form["email"]
        try:
            res = supabase.auth.sign_in_with_otp({"email": email})
            flash("Magic link sent! Check your email.")
        except Exception as e:
            flash(f"Error: {str(e)}")
        return redirect(url_for("signin"))
    return render_template_string(SIGNIN_FORM)

if __name__ == "__main__":
    app.run(debug=True)
