from flask import Flask, render_template, request

app = Flask(__name__)

# Load model (optional if you plan to integrate ML)
# model = joblib.load('spam_model.pkl')
# vectorizer = joblib.load('vectorizer.pkl')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/form', methods=['GET', 'POST'])
def form():
    prediction = None
    if request.method == 'POST':
        message = request.form['message']
        # Example prediction (replace with real model)
        prediction = "Spam" if "win" in message.lower() else "Not Spam"
    return render_template('form.html', prediction=prediction)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
