import { useState, type ChangeEvent, type FormEvent } from "react";
import { createJob } from "../services/api";

function UploadPage() {
  const [file, setFile] = useState<File | null>(null);
  const [jobId, setJobId] = useState("");
  const [uploadUrl, setUploadUrl] = useState("");
  const [message, setMessage] = useState("");
  const [isUploading, setIsUploading] = useState(false);

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    setFile(event.target.files?.[0] ?? null);
  };

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    if (!file) {
      setMessage("Please choose a CSV file to upload.");
      return;
    }

    setMessage("");

    try {
      const response = await createJob();
      const { upload_url, job_id } = response.data;
      setJobId(job_id);
      setUploadUrl(upload_url);
      setIsUploading(true);

      await fetch(upload_url, {
        method: "PUT",
        headers: { "Content-Type": "text/csv" },
        body: file,
      });

      setMessage(`Upload complete. Use Job ID ${job_id} to track status.`);
    } catch (error) {
      console.error(error);
      setMessage("There was an error creating the job or uploading the CSV.");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <section className="space-y-6 rounded-3xl border border-slate-200 bg-white p-8 shadow-sm">
      <div>
        <h2 className="text-2xl font-semibold">Create a File Processing Job</h2>
        <p className="mt-2 text-slate-500">Upload a CSV file and track processing in the dashboard.</p>
      </div>

      <form className="space-y-4" onSubmit={handleSubmit}>
        <label className="block">
          <span className="text-sm font-medium text-slate-700">CSV File</span>
          <input
            type="file"
            accept=".csv"
            onChange={handleFileChange}
            className="mt-2 w-full rounded-xl border border-slate-200 bg-slate-50 p-3"
          />
        </label>

        <button
          type="submit"
          disabled={isUploading}
          className="inline-flex items-center justify-center rounded-xl bg-slate-900 px-5 py-3 text-white transition hover:bg-slate-700 disabled:opacity-60"
        >
          {isUploading ? "Uploading…" : "Create Job & Upload"}
        </button>
      </form>

      {message ? (
        <div className="rounded-2xl border border-slate-200 bg-slate-50 p-4 text-sm text-slate-800">{message}</div>
      ) : null}

      {jobId ? (
        <div className="rounded-2xl border border-emerald-200 bg-emerald-50 p-4 text-sm text-emerald-900">
          <p>Job created: <strong>{jobId}</strong></p>
          <p>Open the Status page and query with the Job ID.</p>
        </div>
      ) : null}
    </section>
  );
}

export default UploadPage;
