from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Predefined fake dataset
data_set = [
    {"latitude": 10.8505, "longitude": 76.2711, "human_status": "Human"},
    {"latitude": 10.8512, "longitude": 76.2723, "human_status": "Not Human"},
    {"latitude": 10.8520, "longitude": 76.2735, "human_status": "Human"},
    {"latitude": 10.8531, "longitude": 76.2742, "human_status": "Not Human"}
]

current_index = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/data")
def get_data():
    global current_index
    response = data_set[current_index]
    current_index = (current_index + 1) % len(data_set)
    return jsonify(response)

@app.route("/human-data")
def get_human_data():
    human_records = [item for item in data_set if item["human_status"] == "Human"]
    return jsonify(human_records)

if __name__ == "__main__":
    app.run(debug=True)