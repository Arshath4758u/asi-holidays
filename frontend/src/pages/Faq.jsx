import { useState } from "react";
import { getFaqAnswer } from "../api";
import { useDocumentTitle } from "../hooks";
import WhatsAppButton from "../components/WhatsAppButton";

export default function Faq() {
  useDocumentTitle("Questions", "Ask about trips, payments, cancellations and more.");
  const [question, setQuestion] = useState("");
  const [state, setState] = useState({ status: "idle", result: null, error: "" });

  const ask = async (e) => {
    e.preventDefault();
    setState({ status: "loading", result: null, error: "" });
    try {
      const result = await getFaqAnswer(question);
      setState({ status: "done", result, error: "" });
    } catch (ex) {
      setState({ status: "error", result: null, error: ex.data?.question?.[0] || "Something went wrong. Please try again." });
    }
  };

  return (
    <section className="section">
      <div className="wrap narrow">
        <h1 className="h2">Questions</h1>
        <p className="lead-dark">Ask about bookings, payments, cancellations or anything else. Answers come only from our approved policy text. If we do not have an answer, a consultant replies on WhatsApp.</p>
        <div className="side-card">
          <form className="form" onSubmit={ask}>
            <label>Your question
              <input value={question} onChange={(e) => setQuestion(e.target.value)} placeholder="e.g. Can I cancel my booking?" required />
            </label>
            <button className="btn btn-gold" type="submit" disabled={state.status === "loading"}>
              {state.status === "loading" ? "Checking..." : "Ask"}
            </button>
          </form>
          {state.error && <p className="err">{state.error}</p>}
          {state.result && state.result.matched && (
            <div className="answer-box">
              <h2 className="h3">{state.result.question}</h2>
              <p>{state.result.answer}</p>
            </div>
          )}
          {state.result && !state.result.matched && (
            <div className="answer-box">
              <p>{state.result.message}</p>
              <WhatsAppButton variant="gold" label="Chat on WhatsApp" message={`Hi ASI Global Travel, I have a question: ${question}`} />
            </div>
          )}
        </div>
      </div>
    </section>
  );
}
