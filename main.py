from fastapi import FastAPI
from schemas import Transaction
from model import predict_fraud
from rules import check_rules

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Fraud Detection API Running"}

@app.post("/transaction")
def process_transaction(txn: Transaction):

    rule_flag = check_rules(txn.amount, txn.location)
    ml_result = predict_fraud(txn.amount)

    if rule_flag or ml_result == "Fraud":
        status = "Suspicious Transaction"
    else:
        status = "Approved"

    return {
        "user_id": txn.user_id,
        "amount": txn.amount,
        "status": status
    }
