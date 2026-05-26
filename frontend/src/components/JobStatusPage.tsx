import { useState, type FormEvent } from "react";
import { getJob } from "../services/api";
import type { JobSummary } from "../types";

function JobStatusPage() {
  const [jobId, setJobId] = useState("");
  const [job, setJob] = useState<JobSummary | null>(null);
  const [error, setError] = useState("");

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError("");
    setJob(null);

    try {
      const response = await getJob(jobId);
      setJob(response.data);
    } catch (err) {
      setError("Unable to load job. Please verify the Job ID.");
    }
  };

  return (
    <section className="space-y-6 rounded-3xl border border-slate-200 bg-white p-8 shadow-sm">
      <div>
        <h2 className="text-2xl font-semibold">Track Job Status</h2>
        <p className="mt-2 text-slate-500">Poll status and row counts for your processing job.</p>
      </div>

      <form className="flex flex-col gap-4 sm:flex-row" onSubmit={handleSubmit}>
        <input
          value={jobId}
          onChange={(event) => setJobId(event.target.value)}
          placeholder="Enter job ID"
          className="w-full rounded-xl border border-slate-200 bg-slate-50 p-3"
        />
        <button className="rounded-xl bg-slate-900 px-5 py-3 text-white hover:bg-slate-700">Fetch Status</button>
      </form>

      {error ? <div className="rounded-2xl border border-rose-200 bg-rose-50 p-4 text-sm text-rose-900">{error}</div> : null}

      {job ? (
        <div className="grid gap-4 md:grid-cols-2">
          <div className="rounded-3xl border border-slate-200 bg-slate-50 p-5">
            <p className="text-sm text-slate-500">Status</p>
            <p className="mt-2 text-2xl font-semibold">{job.status}</p>
          </div>
          <div className="rounded-3xl border border-slate-200 bg-slate-50 p-5">
            <p className="text-sm text-slate-500">Totals</p>
            <div className="mt-4 grid gap-3 sm:grid-cols-3">
              <div className="rounded-2xl bg-white p-4 shadow-sm">
                <p className="text-xs uppercase text-slate-400">Processed</p>
                <p className="mt-1 text-xl font-semibold">{job.processed_rows}</p>
              </div>
              <div className="rounded-2xl bg-white p-4 shadow-sm">
                <p className="text-xs uppercase text-slate-400">Failed</p>
                <p className="mt-1 text-xl font-semibold">{job.failed_rows}</p>
              </div>
              <div className="rounded-2xl bg-white p-4 shadow-sm">
                <p className="text-xs uppercase text-slate-400">Total</p>
                <p className="mt-1 text-xl font-semibold">{job.total_rows}</p>
              </div>
            </div>
          </div>
          <div className="rounded-3xl border border-slate-200 bg-slate-50 p-5">
            <p className="text-sm text-slate-500">Created</p>
            <p className="mt-2 text-base">{new Date(job.created_at).toLocaleString()}</p>
          </div>
          <div className="rounded-3xl border border-slate-200 bg-slate-50 p-5">
            <p className="text-sm text-slate-500">Completed</p>
            <p className="mt-2 text-base">{job.completed_at ? new Date(job.completed_at).toLocaleString() : "Pending"}</p>
          </div>
        </div>
      ) : null}
    </section>
  );
}

export default JobStatusPage;
