from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime
import uuid
from db import SessionLocal, Transaction

app = FastAPI()

# Enable CORS so React can call the backend
origins = ["http://localhost:3000", "http://127.0.0.1:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock user balances (every user starts with ₹50,000)
user_balances = {"user123": 50000.0}

class PaymentRequest(BaseModel):
    user_id: str
    amount: float
    method: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/initiate_payment")
def initiate_payment(payment: PaymentRequest, db: Session = Depends(get_db)):
    # Fraud check
    if payment.amount > 50000:
        status = "DECLINED - Suspected Fraud"
    else:
        # Init wallet if new user
        if payment.user_id not in user_balances:
            user_balances[payment.user_id] = 50000.0

        # Check balance
        if user_balances[payment.user_id] < payment.amount:
            status = "DECLINED - Insufficient Funds"
        else:
            # Deduct balance
            user_balances[payment.user_id] -= payment.amount
            status = "SUCCESS"

    txn = Transaction(
        transaction_id=str(uuid.uuid4()),
        user_id=payment.user_id,
        amount=payment.amount,
        method=payment.method,
        status=status,
        timestamp=datetime.now()
    )
    db.add(txn)
    db.commit()
    db.refresh(txn)

    # Include remaining balance in response
    response = txn.__dict__.copy()
    response["remaining_balance"] = user_balances[payment.user_id]
    return response

@app.get("/transactions")
def get_transactions(db: Session = Depends(get_db)):
    return db.query(Transaction).all()
