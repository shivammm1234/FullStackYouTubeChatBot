// import { useState } from "react";
// import API from "./api";

// function App() {
//   const [videoUrl, setVideoUrl] = useState("");
//   const [question, setQuestion] = useState("");
//   const [history, setHistory] = useState([]);
//   const [loading, setLoading] = useState(false);

//   const loadVideo = async () => {
//     setLoading(true);
//     await API.post("/load_video", { url: videoUrl });  // no api_key
//     setLoading(false);
//   };

//   const askQuestion = async () => {
//     setLoading(true);
//     const res = await API.post("/ask", {
//       url: videoUrl,
//       question,
//       history,
//     });

//     const answer = res.data.answer;
//     setHistory(prev => [...prev, `You: ${question}`, `Bot: ${answer}`]);
//     setQuestion("");
//     setLoading(false);
//   };

//   return (
//     <div style={{ padding: 20, maxWidth: 600, margin: "auto", color: "#000" }}>

//       <h1>YouTube RAG Chatbot 🎥🤖</h1>

//       <input
//         placeholder="Enter YouTube Video Link"
//         value={videoUrl}
//         onChange={e => setVideoUrl(e.target.value)}
//         style={{ width: "100%", padding: 10, marginBottom: 10 }}
//       />

//       <button onClick={loadVideo} disabled={!videoUrl}>
//         Load Video
//       </button>

//       <textarea
//         placeholder="Ask a question..."
//         value={question}
//         onChange={e => setQuestion(e.target.value)}
//         style={{ width: "100%", padding: 10, margin: "10px 0", height: 70 }}
//       />

//       <button onClick={askQuestion} disabled={!question || loading}>
//         {loading ? "Thinking..." : "Ask"}
//       </button>

//       <h2>Chat History</h2>
//       <div
//   style={{
//     border: "1px solid #ccc",
//     padding: 10,
//     height: 200,
//     overflowY: "scroll",
//     background: "#fafafa",
//     color: "#000"   // <-- add this
//   }}
// >




//         {history.map((msg, i) => (
//           <p key={i}>{msg}</p>
//         ))}
//       </div>
//     </div>
//   );
// }

// export default App;

import { useState } from "react";
import API from "./api";
import "./app.css";   // ensure this is included

function App() {
  const [videoUrl, setVideoUrl] = useState("");
  const [question, setQuestion] = useState("");
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const loadVideo = async () => {
    setLoading(true);
    await API.post("/load_video", { url: videoUrl });
    setLoading(false);
  };

  const askQuestion = async () => {
    setLoading(true);
    const res = await API.post("/ask", {
      url: videoUrl,
      question,
      history,
    });

    const answer = res.data.answer;
    setHistory(prev => [...prev, `You: ${question}`, `Bot: ${answer}`]);
    setQuestion("");
    setLoading(false);
  };

  return (
    <div className="container">
      <h1>YouTube RAG Chatbot 🎥🤖</h1>

      <input
        placeholder="Enter YouTube Video Link"
        value={videoUrl}
        onChange={e => setVideoUrl(e.target.value)}
      />

      <button onClick={loadVideo} disabled={!videoUrl}>
        Load Video
      </button>

      <textarea
        placeholder="Ask a question..."
        value={question}
        onChange={e => setQuestion(e.target.value)}
      />

      <button onClick={askQuestion} disabled={!question || loading}>
        {loading ? "Thinking..." : "Ask"}
      </button>

      <h2>Chat History</h2>

      <div className="chat-box">
        {history.map((msg, i) => (
          <p key={i}>{msg}</p>
        ))}
      </div>
    </div>
  );
}

export default App;
