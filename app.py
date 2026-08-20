from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    data = request.get_json()

    print("\n========== REPORT DATA ==========")

    for key, value in data.items():
        print(f"{key}: {value}")

    print("=================================\n")

    return jsonify({
        "success": True,
        "message": "Data received successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5001)