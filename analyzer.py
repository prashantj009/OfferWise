import pandas as pd
state_cost = pd.read_csv("Data/state_cost.csv")
city_state = pd.read_csv("Data/city_state.csv")
salary_data = pd.read_csv("Data/clean_salary.csv")
usd_to_inr=92
state_cost["monthly_cost_inr"]=((state_cost["monthly_cost_usd"]*usd_to_inr)/1000).round() * 1000


def get_city_cost(city):
    city = city.strip().lower()
    if city not in city_state["city"].str.lower().values:
        return None
    state=city_state[city_state["city"].str.lower()==city]["state"].values[0]
    cost=state_cost[state_cost["state"]==state]["monthly_cost_inr"].values[0]
    return cost


def monthly_salary_lpa(lpa):
    package=lpa*100000
    monthly_salary=package/12
    return monthly_salary

def calculate_savings(city, lpa):
    cost=get_city_cost(city)
    if cost is None:
        return None
    monthly_salary=monthly_salary_lpa(lpa)
    savings=monthly_salary - cost
    return savings

def get_market_salary(role,company,city):
    role=role.strip().lower()
    company=company.strip().lower()
    city=city.strip().lower()

    result=salary_data[
        (salary_data["role"].str.lower()==role)&
        (salary_data["company"].str.lower()==company)&
        (salary_data["city"].str.lower()==city)
    ]
    if result.empty:
        return None
    
    return result["salary_lpa"].values[0]

def salary_comparison(offered_lpa, market_lpa):
    if offered_lpa>=market_lpa * 1.2:
        return "You are being paid significantly ABOVE market salary"
    elif offered_lpa>= market_lpa:
        return "you are being paid slightly above the market salary"
    elif offered_lpa>= market_lpa *0.8:
        return "You are being paid slightly less than the market salary"
    else:
        return "You are being UNDERPAID"
    

def offer_score(offered_lpa, market_lpa, savings):

    salary_score = 0
    savings_score = 0

    if market_lpa:
        salary_ratio = offered_lpa / market_lpa
        salary_score = min(salary_ratio * 50, 50)

    savings_score = min((savings / 50000) * 50, 50)

    total_score = int(salary_score + savings_score)

    return total_score


def offer_verdict(role, company,city, lpa):

    market_salary=get_market_salary(role,company,city)

    if market_salary is None:
        return "Market salary data Not available"
    
    comparison= salary_comparison(lpa, market_salary)

    savings = calculate_savings(city, lpa)
    if savings is None:
        return "City Not found in Dataset"

    score= offer_score(lpa, market_salary, savings)
    
    if savings > 50000:
        verdict= "Excellent Offer"
    elif savings > 30000:
        verdict= "Good Offer"
    elif savings > 10000:
        verdict= "Manageable Offer"
    else:
        verdict= "Risky Offer"
    
    return f"""
    Salary Comparison: {comparison}
    Monthly Savings: {int(savings)}
    Offer Score:{score}/100
    Final Verdict: {verdict}
    """




# city=input("Enter city: ")
# salary =float(input("Enter your Pacakage in LPA: "))
# role= input("Enter Role: ")
# company=input("Enter Company: ")
# print(offer_verdict(role, company, city, salary))