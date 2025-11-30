from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Home Route
@app.route('/')
def home():
    return render_template("index.html")

# Sample API Route
@app.route('/api/message', methods=['POST'])
def message():
    data = request.json
    user_msg = data.get("message", "")
    return jsonify({"reply": f"You said: {user_msg}"})


if __name__ == '__main__':
    app.run(debug=True)
