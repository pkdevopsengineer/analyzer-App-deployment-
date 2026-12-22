import React, { useState } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";

const skills = [
  ["linux", "Linux & Networking"],
  ["cloud", "Azure / Cloud Computing"],
  ["terraform", "Terraform & Infrastructure as Code"],
  ["cicd", "Git & CI/CD Pipelines"],
  ["containers", "Docker & Kubernetes"],
  ["scripting", "Python & Scripting"],
  ["security", "DevSecOps & Security"],
  ["monitoring", "Monitoring & Troubleshooting"],
  ["ai", "AI Tools & Automation"],
  ["mlops", "MLOps & AIOps"],
  ["communication", "Communication & Interview Skills"]
];

function App() {
  const [experience, setExperience] = useState(0);
  const [ratings, setRatings] = useState(
    Object.fromEntries(skills.map(([key]) => [key, 0]))
  );
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function analyze(event) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch("/api/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          experience: Number(experience),
          skills: ratings
        })
      });

      if (!response.ok) {
        throw new Error("Analysis failed.");
      }

      setResult(await response.json());
    } catch {
      setError("Unable to connect to the backend API.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="container">
      <header>
        <div className="brand">DEVOPS INSIDER</div>
        <h1>Career Readiness Analyzer</h1>
        <p>Assess your DevOps skills and prepare for the AI-driven future.</p>
      </header>

      <form onSubmit={analyze} className="panel">
        <h2>Assess Your Skills</h2>

        <label htmlFor="experience">
          Total IT Experience (Years)
        </label>

        <input
          id="experience"
          type="number"
          min="0"
          max="50"
          value={experience}
          onChange={(e) => setExperience(e.target.value)}
          required
        />

        <div className="skills-grid">
          {skills.map(([key, label]) => (
            <div className="skill" key={key}>
              <label htmlFor={key}>{label}</label>
              <select
                id={key}
                value={ratings[key]}
                onChange={(e) =>
                  setRatings({
                    ...ratings,
                    [key]: Number(e.target.value)
                  })
                }
              >
                <option value="0">No Knowledge</option>
                <option value="1">Beginner</option>
                <option value="2">Basic Knowledge</option>
                <option value="3">Intermediate</option>
                <option value="4">Hands-on Experience</option>
                <option value="5">Advanced</option>
              </select>
            </div>
          ))}
        </div>

        <button type="submit" disabled={loading}>
          {loading ? "Analyzing..." : "Analyze My Readiness"}
        </button>

        {error && <p role="alert" className="error">{error}</p>}
      </form>

      {result && (
        <section className="panel" aria-live="polite">
          <h2>Your Career Assessment</h2>

          <div className="score-grid">
            <div className="score">
              <h3>Job Readiness</h3>
              <strong>{result.readiness}%</strong>
              <progress max="100" value={result.readiness} />
            </div>

            <div className="score">
              <h3>AI Era Readiness</h3>
              <strong>{result.ai_readiness}%</strong>
              <progress max="100" value={result.ai_readiness} />
            </div>
          </div>

          <h3>Skills to Improve</h3>
          <ul>
            {result.gaps.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>

          <h3>Your Learning Roadmap</h3>
          <ol>
            {result.roadmap.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ol>
        </section>
      )}

      <footer>
        DevOps Insider Community - Learn, Build, Evolve
        <p>
          Scores are skill-based assessments, not guarantees
          of employment or job security.
        </p>
      </footer>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);