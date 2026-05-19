from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

import joblib
import re

from feature_extract import extract_features

app = Flask(__name__)

model = joblib.load(
    "phishing_model.pkl"
)


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    data = request.get_json()

    url = data["url"].strip()

    pattern = re.compile(

        r'^(https?:\/\/)'
        r'([a-zA-Z0-9-]+\.)+'
        r'[a-zA-Z]{2,}'
        r'(\/.*)?$'

    )

    if not pattern.match(url):

        return jsonify({

            "result":
            "INVALID URL",

            "probability":
            0

        })

    features = [

        extract_features(url)

    ]

    pred = model.predict(
        features
    )[0]

    prob = max(

        model.predict_proba(
            features
        )[0]

    )

    result = "LEGITIMATE"

    if pred == 1:

        result = (
            "PHISHING DETECTED"
        )

    return jsonify({

        "result":
        result,

        "probability":
        round(
            prob,
            2
        )

    })


@app.route(
    "/danger"
)
def danger():

    score = request.args.get(
        "score"
    )

    return render_template(

        "danger.html",

        score=score

    )


@app.route(
    "/safe"
)
def safe():

    score = request.args.get(
        "score"
    )

    return render_template(

        "safe.html",

        score=score

    )


if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )