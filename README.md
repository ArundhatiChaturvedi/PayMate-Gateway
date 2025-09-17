# PayMate – Mini Payment Gateway  

A mini fullstack project simulating a payment gateway.  

## Features  
- **FastAPI Backend** with REST endpoints for initiating payments and retrieving transaction history.  
- **SQLite Database** for persistent transaction logging using SQLAlchemy.  
- **React Frontend** with a simple checkout form and transaction viewer.  
- **Fraud detection rule**: block payments > ₹50,000.  
- **Wallet balance system**: users start with ₹50,000; successful transactions deduct from balance; insufficient funds are declined.  
- **End-to-End Integration**: Frontend ↔ Backend ↔ Database.  

## Run Locally  

### Backend  
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
Backend runs at `http://127.0.0.1:8000`  

### Frontend  
```bash
cd frontend
npm install
npm start
```
Frontend runs at `http://localhost:3000`  

---
