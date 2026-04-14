import { useEffect, useState } from "react";
import axios from "axios";
import AtomsBackground from "./AtomsBackground";

function App() {
  const [books, setBooks] = useState([]);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState("");

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/books/")
      .then(res => setBooks(res.data));
  }, []);

  const askQuestion = async () => {
    setLoading(true);
    const res = await axios.post("http://127.0.0.1:8000/ask/", {
      question: question
    });
    setAnswer(res.data.answer);
    setLoading(false);
  };

  return (
    <>
      {/* 🔥 Atoms Background */}
      <AtomsBackground />
      <header className="fixed top-0 left-0 w-full z-50 bg-white/20 backdrop-blur-md shadow-md">
  <div className="max-w-6xl mx-auto px-6 py-3 flex justify-between items-center">
    <h1 className="text-xl font-bold text-white">📚 Book AI</h1>
    <p className="text-white text-sm">AI Powered Insights</p>
  </div>
</header>
<div className="relative z-10 min-h-screen pt-20 bg-gradient-to-br from-teal-700 via-cyan-700 to-blue-900 p-6">
          <h1 className="text-4xl font-bold text-center mb-8 text-white drop-shadow-lg">
        </h1>

        {/* Books Grid */}
        <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {books.map((book) => (
            <div
              key={book.id}
              className="bg-white/70 backdrop-blur-lg p-5 rounded-2xl shadow-lg hover:shadow-2xl transition"
            >
              <h2 className="text-xl font-semibold">{book.title}</h2>

              <p className="text-gray-700 text-sm mt-2">
                {book.description}
              </p>

              <button
                className="mt-4 w-full bg-blue-500 text-white py-2 rounded-lg hover:bg-blue-600 transition"
                onClick={async () => {
                  const res = await axios.get(
                    `http://127.0.0.1:8000/books/${book.id}/summary/`
                  );
                  setSummary(res.data.summary);
                }}
              >
                Get Summary
              </button>
            </div>
          ))}
        </div>

        {/* Summary Modal */}
        {summary && (
          <div className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center">
            <div className="bg-white/90 backdrop-blur-lg p-6 rounded-xl max-w-md shadow-2xl">
              <h2 className="text-xl font-bold mb-3">Summary</h2>
              <p className="text-gray-700">{summary}</p>

              <button
                className="mt-4 bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600 transition"
                onClick={() => setSummary("")}
              >
                Close
              </button>
            </div>
          </div>
        )}

        {/* Q&A */}
        <div className="mt-12 max-w-xl mx-auto bg-white/70 backdrop-blur-lg p-6 rounded-2xl shadow-lg">
          <h2 className="text-2xl font-bold mb-4">Ask AI</h2>

          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask about books..."
            className="w-full border border-gray-300 p-2 rounded mb-3 focus:outline-none focus:ring-2 focus:ring-blue-400"
          />

          <button
            onClick={askQuestion}
            className="w-full bg-green-500 text-white py-2 rounded hover:bg-green-600 transition"
          >
            {loading ? "Thinking..." : "Ask Question"}
          </button>

          {answer && (
            <div className="mt-4 p-3 bg-white/60 rounded">
              <strong>Answer:</strong>
              <p className="mt-1">{answer}</p>
            </div>
          )}
        </div>
        <footer className="mt-16 text-center text-white/80 text-sm">
  <p>© 2026 Book AI Platform</p>
  <p className="mt-1">Created by <span className="font-semibold">Rahul Khanna</span> 🚀</p>
</footer>
      </div>
      
    </>
  );
}

export default App;