from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")
seznam = {
    "stevilo_ur": [],
    "placa_na_uro": [],
    "izracun_ur": []
}

@app.route("/delo", methods = ["POST"])
def student_delo():
    if request.method == "POST":
        st_ur = float(request.form["stevilo"])
        denar_ur = float(request.form["placa"])
        iz = st_ur * denar_ur
        seznam["stevilo_ur"].append(st_ur)
        seznam["placa_na_uro"].append(denar_ur)
        seznam["izracun_ur"].append(iz)

    return render_template("index.html", izracun=iz, ure=seznam["stevilo_ur"], placa=seznam["placa_na_uro"], izracuni=seznam["izracun_ur"])

app.run(debug = True)