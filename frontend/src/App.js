import React, { useState } from "react";
import "./App.css";

function App() {
  const [task, setTask] = useState("spam");
  const [input, setInput] = useState("");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handlePredict = async () => {
    // ✅ Input validation
    if (!input) {
      setResult("Please enter input");
      return;
    }

    let payload;

    if (task === "fraud") {
      payload = {
        task,
        input: input.split(",").map(Number)
      };
    } else {
      payload = { task, input };
    }

    setLoading(true);

    try {
      const res = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
      });

      const data = await res.json();

      if (data.error) {
        setResult("Error: " + data.error);
      } else {
        setResult(data.prediction);
      }

    } catch (error) {
      console.error(error);
      setResult("Error connecting to backend");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <div className="card">

        {/* HEADER */}
        <div className="header">
          <h1>Multi-Domain AI System</h1>
          <p className="subtitle">
            Perform Spam Detection, Sentiment Analysis and Fraud Detection using ML models
          </p>
        </div>

        {/* TASK SELECT */}
        <div className="section">
          <label>Select Task</label>
          <select
            className="select"
            onChange={(e) => setTask(e.target.value)}
          >
            <option value="spam">Spam Detection</option>
            <option value="sentiment">Sentiment Analysis</option>
            <option value="fraud">Fraud Detection</option>
          </select>
        </div>

        {/* INPUT */}
        <div className="section">
          <label>Input</label>

          {task !== "fraud" ? (
            <input
              className="input"
              type="text"
              placeholder="Enter text..."
              onChange={(e) => setInput(e.target.value)}
            />
          ) : (
            <input
              className="input"
              type="text"
              placeholder="Enter 30 numerical values separated by commas"
              onChange={(e) => setInput(e.target.value)}
            />
          )}
        </div>

        {/* BUTTON */}
        <button
          className="button"
          onClick={handlePredict}
          disabled={loading}
        >
          {loading ? "Processing..." : "Run Prediction"}
        </button>

        {/* RESULT */}
        {result && (
          <div className="resultBox">
            <h3>
              {result.includes("Error") ? "Error" : "Prediction Result"}
            </h3>
            <p
              className="result"
              style={{
                color:
                  result.includes("Spam") || result.includes("Fraud")
                    ? "#d93025"
                    : "#188038"
              }}
            >
              {result}
            </p>
          </div>
        )}

        {/* FOOTER */}
        <div className="footer">
          <p>AI Dashboard • Flask + React • Machine Learning Models</p>
        </div>

      </div>
    </div>
  );
}

export default App;