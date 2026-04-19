from flask import Flask, render_template, jsonify
from model import ProbabilityModel
from simulator import GachaSimulator

app = Flask(__name__)

model = ProbabilityModel()
sim = GachaSimulator(model)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/pull")
def pull():
    result = sim.pull()
    
    prob_actual = model.probability_5(sim.pity_5)

    return jsonify({
        "resultado": result,
        "pity_5": sim.pity_5,
        "pity_4": sim.pity_4,
        "total_pulls": sim.total_pulls,
        "prob_5": round(prob_actual * 100, 2),
        "five_star": result == 5
    })
@app.route("/pull10")
def pull10():

    results = []
    tiros_reales = []  

    for _ in range(10):
        result = sim.pull(bonus=0.003)
        results.append(result)

        if result == 5:
            tiros_reales.append(sim.total_pulls) 

    prob_actual = model.probability_5(sim.pity_5)

    return jsonify({
        "results": results,
        "pity_5": sim.pity_5,
        "pity_4": sim.pity_4,
        "total_pulls": sim.total_pulls,
        "prob_5": round(prob_actual * 100, 2),
        "tiros_reales": tiros_reales  
    })
if __name__ == "__main__":
    app.run(debug=True)