export type CreateJobResponse = {
  job_id: string;
  upload_url: string;
  expires_in: number;
};

export type JobSummary = {
  job_id: string;
  status: string;
  created_at: string;
  completed_at: string | null;
  total_rows: number;
  processed_rows: number;
  failed_rows: number;
};

export type JobResult = {
  row_id: string;
  name: string;
  email: string;
  amount: number;
  tax: number;
  status: string;
  error?: string | null;
  processed_at: string;
};
