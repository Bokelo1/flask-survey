from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
import os

app = Flask(__name__)

# MongoDB connection
# Use an environment variable for security (Render → Environment → Add MONGO_URI)
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client['surveyDB']
collection = db['users']

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        data = {
            "age": int(request.form['age']),
            "gender": request.form['gender'],
            "income": float(request.form['income']),
            "expenses": {}
        }
        # Expense categories
        categories = ["utilities", "entertainment", "school_fees", "shopping", "healthcare"]
        for category in categories:
            if category in request.form:
                data["expenses"][category] = float(request.form.get(f"{category}_amount", 0) or 0)

        collection.insert_one(data)
        return redirect('/')
    return render_template('form.html')

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))  # Render sets PORT
    app.run(host="0.0.0.0", port=port)
