import { useState, type FormEvent } from "react";
import { getJobResults } from "../services/api";
import type { JobResult } from "../types";

function ResultsPage() {
  const [jobId, setJobId] = useState("");
  const [results, setResults] = useState<JobResult[]>([]);
  const [error, setError] = useState("");

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError("");
    setResults([]);

    try {
      const response = await getJobResults(jobId);
      setResults(response.data.rows);
    } catch {
      setError("Unable to load results for this Job ID.");
    }
  };

  return (
    <section className="space-y-6 rounded-3xl border border-slate-200 bg-white p-8 shadow-sm">
      <div>
        <h2 className="text-2xl font-semibold">Review Processed Results</h2>
        <p className="mt-2 text-slate-500">Inspect normalized rows and validation errors.</p>
      </div>

      <form className="flex flex-col gap-4 sm:flex-row" onSubmit={handleSubmit}>
        <input
          value={jobId}
          onChange={(event) => setJobId(event.target.value)}
          placeholder="Enter job ID"
          className="w-full rounded-xl border border-slate-200 bg-slate-50 p-3"
        />
        <button className="rounded-xl bg-slate-900 px-5 py-3 text-white hover:bg-slate-700">Load Results</button>
      </form>

      {error ? <div className="rounded-2xl border border-rose-200 bg-rose-50 p-4 text-sm text-rose-900">{error}</div> : null}

      {results.length > 0 ? (
        <div className="overflow-x-auto rounded-3xl border border-slate-200 bg-slate-50 shadow-sm">
          <table className="min-w-full divide-y divide-slate-200 text-left text-sm">
            <thead className="bg-slate-100 text-slate-600">
              <tr>
                <th className="px-4 py-3">Row ID</th>
                <th className="px-4 py-3">Name</th>
                <th className="px-4 py-3">Email</th>
                <th className="px-4 py-3">Amount</th>
                <th className="px-4 py-3">Tax</th>
                <th className="px-4 py-3">Status</th>
                <th className="px-4 py-3">Error</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200 bg-white">
              {results.map((row) => (
                <tr key={row.row_id} className="hover:bg-slate-50">
                  <td className="px-4 py-3 text-slate-700">{row.row_id}</td>
                  <td className="px-4 py-3">{row.name}</td>
                  <td className="px-4 py-3">{row.email}</td>
                  <td className="px-4 py-3">{row.amount.toFixed(2)}</td>
                  <td className="px-4 py-3">{row.tax.toFixed(2)}</td>
                  <td className="px-4 py-3">{row.status}</td>
                  <td className="px-4 py-3 text-rose-700">{row.error ?? "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : null}
    </section>
  );
}

export default ResultsPage;
