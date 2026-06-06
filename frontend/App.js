import React, { useState } from "react";

function App() {
  const [task, setTask] = useState("spam");
  const [input, setInput] = useState("");
  const [result, setResult] = useState("");

  const handlePredict = async () => {
    let payload;

    if (task === "fraud") {
      payload = {
        task,
        input: input.split(",").map(Number)
      };
    } else {
      payload = { task, input };
    }

    const res = await fetch("http://localhost:5000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(payload)
    });

    const data = await res.json();
    setResult(data.prediction);
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Multi-Domain Classification Dashboard</h2>

      <select onChange={(e) => setTask(e.target.value)}>
        <option value="spam">Spam Detection</option>
        <option value="sentiment">Sentiment Analysis</option>
        <option value="fraud">Fraud Detection</option>
      </select>

      <br /><br />

      {task !== "fraud" ? (
        <input
          type="text"
          placeholder="Enter text..."
          onChange={(e) => setInput(e.target.value)}
        />
      ) : (
        <input
          type="text"
          placeholder="Enter numbers separated by commas"
          onChange={(e) => setInput(e.target.value)}
        />
      )}

      <br /><br />

      <button onClick={handlePredict}>Predict</button>

      <h3>Result: {result}</h3>
    </div>
  );
}

export default App;