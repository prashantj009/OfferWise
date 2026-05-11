from flask import Flask, render_template, request,jsonify
import pandas as pd
from analyzer import offer_verdict

app = Flask(__name__)

# Load datasets
city_state = pd.read_csv("Data/city_state.csv")
salary_data = pd.read_csv("Data/clean_salary.csv")

cities = sorted(city_state["city"].unique())
roles = sorted(salary_data["role"].unique())
companies = sorted(salary_data["company"].unique())


@app.route("/")
def home():
    return render_template(
        "index.html",
        roles=roles 
    )


# @app.route("/get_companies", methods=["POST"])
# def get_companies():

#     role = request.json["role"]
#     companies = salary_data[
#         salary_data["role"]==role
#     ]["company"].unique().tolist()
#     companies.sort()
#     return jsonify({"companies":companies})
    
# @app.route("/get_cities",methods=["POST"])
# def get_cities():
    
#     role = request.json["role"]
#     company=request.json["company"]
#     cities=salary_data[
#         (salary_data["role"]==role)&
#         (salary_data["company"]==company)
#     ]["city"].unique().tolist()
#     cities.sort()
#     return jsonify({"cities": cities})

@app.route("/analyze", methods=["POST"])
def analyze():

    role = request.form["role"]
    company = request.form["company"]
    city = request.form["city"]
    salary = float(request.form["salary"])

    result = offer_verdict(role, company, city, salary)

    return render_template("result.html", data=result)

if __name__ == "__main__":
    app.run(debug=True)