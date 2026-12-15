export type GarmentCategory = "full_outfit" | "upper_kameez" | "lower_shalwar";

export interface PreprocessResponse {
  target_width: number;
  target_height: number;
  mask_coverage_ratio: number;
  dupatta_expanded: boolean;
  sanitized_prompt: string;
  status: string;
}

export interface TryOnJobResponse {
  job_id: string;
  queue_state: "queued_for_gpu_worker" | "running" | "completed";
  preprocessing: PreprocessResponse;
  result_url?: string;
}
