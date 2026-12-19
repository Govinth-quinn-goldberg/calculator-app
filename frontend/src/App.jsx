import { useState } from "react";
import "./App.css";

function App() {
  const [num1, setNum1] = useState("");
  const [num2, setNum2] = useState("");
  const [operation, setOperation] = useState("add");
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);

  const handleCalculate = async () => {
  try {
    const response = await fetch("http://127.0.0.1:5000/calculate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        num1: Number(num1),
        num2: Number(num2),
        operation: operation,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      alert(data.error);
      return;
    }

    setResult(data.result);

  } catch (error) {
    console.log(error);
    alert("Could not connect to backend");
  }
};
  return (
    <div className="container">
      <h1>CalcVault</h1>
      <p>Your calculation history, saved.</p>

      <div className="calculator">
        <input
          type="number"
          placeholder="First number"
          value={num1}
          onChange={(e) => setNum1(e.target.value)}
        />

        <select
          value={operation}
          onChange={(e) => setOperation(e.target.value)}
        >
          <option value="add">Addition (+)</option>
          <option value="sub">Subtraction (-)</option>
          <option value="multi">Multiplication (×)</option>
          <option value="div">Division (÷)</option>
        </select>

        <input
          type="number"
          placeholder="Second number"
          value={num2}
          onChange={(e) => setNum2(e.target.value)}
        />

        {/* <button>Calculate</button> */}
        <button onClick={handleCalculate}>Calculate</button>
        
        <h2>Result: {result ?? "--"}</h2>
      </div>

      <div className="history">
        <h2>Calculation History</h2>
      </div>
    </div>
  );
}

export default App;