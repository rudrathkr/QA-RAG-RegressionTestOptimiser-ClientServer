import { useState } from "react";
import "./App.css";

function App() {
  const [story, setStory] = useState(
    "Password reset link expiry changed from 15 minutes to 10 minutes. User should not be able to use expired reset links."
  );

  const [topK, setTopK] = useState(5);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);

  const getRecommendations = async () => {
    setLoading(true);
    setResults([]);

    try {
      const response = await fetch("http://127.0.0.1:8000/recommend", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          story: story,
          top_k: Number(topK)
        })
      });

      const data = await response.json();
      setResults(data.recommended_test_cases);
    } catch (error) {
      alert("Error connecting to backend API");
      console.error(error);
    }

    setLoading(false);
  };

  return (
    <main className="app-shell">
      <header className="app-header">
        <div>
          <p className="eyebrow">Regression Intelligence</p>
          <h1>QA Regression Test Optimizer</h1>
        </div>
        <div className="status-pill">
          <span className="status-dot" />
          RAG Scoring
        </div>
      </header>

      <section className="workspace">
        <section className="query-panel" aria-label="Regression input">
          <div className="story-field">
            <label className="field-label" htmlFor="story">
              Build change or user story
            </label>
            <textarea
              id="story"
              value={story}
              onChange={(e) => setStory(e.target.value)}
              rows="6"
            />
          </div>

          <div className="action-row">
            <label className="number-field" htmlFor="topK">
              <span>Test cases</span>
              <input
                id="topK"
                type="number"
                value={topK}
                min="1"
                max="10"
                onChange={(e) => setTopK(e.target.value)}
              />
            </label>

            <button onClick={getRecommendations} disabled={loading}>
              {loading ? "Optimizing..." : "Recommend Tests"}
            </button>
          </div>
        </section>

        <section className="results-panel" aria-label="Recommended test cases">
          <div className="panel-heading">
            <div>
              <p className="eyebrow">Ranked Output</p>
              <h2>Recommended Regression Tests</h2>
            </div>
            <span className="result-count">{results.length} results</span>
          </div>

          {results.length > 0 ? (
            <div className="table-wrap">
              <table>
                <thead>
                  <tr>
                    <th>Rank</th>
                    <th>Test Case ID</th>
                    <th>Title</th>
                    <th>Component</th>
                    <th>Similarity</th>
                    <th>Past Failure</th>
                    <th>Defect Score</th>
                    <th>Criticality</th>
                    <th>Final Score</th>
                    <th>Reason</th>
                  </tr>
                </thead>

                <tbody>
                  {results.map((item, index) => (
                    <tr key={item.test_case_id}>
                      <td>
                        <span className="rank-badge">{index + 1}</span>
                      </td>
                      <td className="test-id">{item.test_case_id}</td>
                      <td className="title-cell">{item.title}</td>
                      <td>
                        <span className="component-badge">{item.component}</span>
                      </td>
                      <td>{item.similarity_score}</td>
                      <td>{item.failure_score}</td>
                      <td>{item.defect_score}</td>
                      <td>{item.criticality_score}</td>
                      <td className="score-cell">{item.final_score}</td>
                      <td className="reason-cell">{item.reason}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <div className="empty-state">
              <strong>No recommendations yet</strong>
              <span>Run the optimizer to populate the ranked test table.</span>
            </div>
          )}
        </section>
      </section>
    </main>
  );
}

export default App;
