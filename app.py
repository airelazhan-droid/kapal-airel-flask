import json
from flask import Flask, render_template, jsonify

app = Flask(__name__)

def baca_data():
   with open("kapal.airel","r") as fail:
      return json.load(fail)

def simpan_data(data):
   with open("kapal.airel","w") as fail:
      json.dump(data, fail, indent=2)

@app.route('/reset', methods=['POST'])
def reset_nyawa():
    data = baca_data()
    data["hull_musuh"]=100
    simpan_data(data)
    return jsonify(data)

@app.route("/")
def halaman_utama():
    data = baca_data()
    return render_template("index.html", data=data)


@app.route("/tembak", methods=["POST"])
def tembak_senjata():
    data = baca_data()
    if data["hull_musuh"] > 0:
        data["hull_musuh"] = max(0, data["hull_musuh"] - 25)
        simpan_data(data)
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
