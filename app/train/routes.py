# from flask import Blueprint, render_template, request
# import joblib
# import numpy as np
# from ..forms import AnemiaForm

# train_bp = Blueprint("train", __name__)

# # Load ML objects once
# model = joblib.load("anemia_model.pkl")
# scaler = joblib.load("anemia_scaler.pkl")
# features = joblib.load("anemia_features.pkl")

# @train_bp.route("/predict", methods=["GET", "POST"])
# def predict():
#     form = AnemiaForm()
#     prediction = None

#     if form.validate_on_submit():
#         # Collect input
#         input_data = [
#             float(form.Gender.data),
#             float(form.Hemoglobin.data),
#             float(form.MCH.data),
#             float(form.MCHC.data),
#             float(form.MCV.data),
#         ]

#         # Scale + predict
#         scaled = scaler.transform([input_data])
#         pred = model.predict(scaled)[0]

#         prediction = "Positive for Anemia" if pred == 1 else "Negative for Anemia"

#     return render_template("predict.html", form=form, prediction=prediction)
from flask import Blueprint, render_template, request, redirect, url_for
import joblib
import numpy as np
from ..forms import AnemiaForm

train_bp = Blueprint("train", __name__)

# Load ML objects once
model = joblib.load("anemia_model.pkl")
scaler = joblib.load("anemia_scaler.pkl")
features = joblib.load("anemia_features.pkl")

@train_bp.route("/predict", methods=["GET", "POST"])
def predict():
    form = AnemiaForm()

    if form.validate_on_submit():
        # Collect input
        input_data = [
            float(form.Gender.data),
            float(form.Hemoglobin.data),
            float(form.MCH.data),
            float(form.MCHC.data),
            float(form.MCV.data),
        ]

        # Scale + predict
        scaled = scaler.transform([input_data])
        pred = model.predict(scaled)[0]

        prediction = "Positive for Anemia" if pred == 1 else "Negative for Anemia"

        # Redirect to result page with prediction
        return redirect(url_for("train.result", prediction=prediction))

    return render_template("predict.html", form=form)

@train_bp.route("/result")
def result():
    prediction = request.args.get("prediction")
    return render_template("result.html", prediction=prediction)
