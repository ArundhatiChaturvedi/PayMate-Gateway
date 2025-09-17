import React, { useState } from "react";

function App() {
  const [amount, setAmount] = useState("");
  const [method, setMethod] = useState("UPI");
  const [response, setResponse] = useState(null);
  const [transactions, setTransactions] = useState([]);

  const handlePayment = async () => {
    const res = await fetch("http://127.0.0.1:8000/initiate_payment", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        user_id: "user123",
        amount: parseFloat(amount),
        method,
      }),
    });
    const data = await res.json();
    setResponse(data);
  };

  const fetchTransactions = async () => {
    const res = await fetch("http://127.0.0.1:8000/transactions");
    const data = await res.json();
    setTransactions(data);
  };

  return (
    <div className="App" style={{ padding: 20 }}>
      <h1>PayMate – Mini Payment Gateway</h1>
      <input
        type="number"
        placeholder="Enter amount"
        value={amount}
        onChange={(e) => setAmount(e.target.value)}
      />
      <select value={method} onChange={(e) => setMethod(e.target.value)}>
        <option value="UPI">UPI</option>
        <option value="Card">Card</option>
        <option value="NetBanking">NetBanking</option>
      </select>
      <button onClick={handlePayment}>Pay Now</button>

      {response && (
        <div style={{ marginTop: 20 }}>
          <h3>Transaction Status</h3>
          <p><b>ID:</b> {response.transaction_id}</p>
          <p><b>Status:</b> {response.status}</p>
          <p><b>Amount:</b> ₹{response.amount}</p>
          {response.remaining_balance !== undefined && (
            <p><b>Remaining Balance:</b> ₹{response.remaining_balance}</p>
          )}
        </div>
      )}

      <button style={{ marginTop: 20 }} onClick={fetchTransactions}>
        View All Transactions
      </button>
      {transactions.length > 0 && (
        <ul>
          {transactions.map((txn) => (
            <li key={txn.transaction_id}>
              {txn.transaction_id} – {txn.status} – ₹{txn.amount}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default App;
