import axios from "axios";
import type { CreateJobResponse, JobResult, JobSummary } from "../types";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

export function createJob() {
  return api.post<CreateJobResponse>("/jobs");
}

export function getJob(jobId: string) {
  return api.get<JobSummary>(`/jobs/${jobId}`);
}

export function getJobResults(jobId: string) {
  return api.get<{ job_id: string; rows: JobResult[] }>(`/jobs/${jobId}/results`);
}

export default api;
