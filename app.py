from flask import Flask, render_template, request, jsonify
from algo.verification import verify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/run_algorithm", methods=["POST"])
def run_algorithm():
    data = request.get_json()

    result = verify(
        data["name1"], data["age1"], data["gender1"], data["hobbies1"],
        data["name2"], data["age2"], data["gender2"], data["hobbies2"]
    )

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)