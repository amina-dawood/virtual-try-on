import { GarmentCategory, PreprocessResponse, TryOnJobResponse } from "./types";

const DEFAULT_API_BASE = "http://localhost:8000";

export async function runMaskPosePreprocess(
  personFile: File,
  garmentFile: File,
  description: string,
  expandDupattaMask: boolean,
  apiBase: string = DEFAULT_API_BASE
): Promise<PreprocessResponse> {
  const form = new FormData();
  form.append("person_image", personFile);
  form.append("garment_image", garmentFile);
  form.append("garment_description", description);
  form.append("expand_dupatta_mask", String(expandDupattaMask));

  const res = await fetch(`${apiBase}/api/preprocess/mask-pose`, {
    method: "POST",
    body: form,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || "Preprocessing request failed");
  }
  return (await res.json()) as PreprocessResponse;
}

export async function submitTryOnJob(
  personFile: File,
  garmentFile: File,
  description: string,
  category: GarmentCategory,
  expandDupattaMask: boolean,
  apiBase: string = DEFAULT_API_BASE
): Promise<TryOnJobResponse> {
  const form = new FormData();
  form.append("person_image", personFile);
  form.append("garment_image", garmentFile);
  form.append("garment_description", description);
  form.append("category", category);
  form.append("expand_dupatta_mask", String(expandDupattaMask));

  const res = await fetch(`${apiBase}/api/tryon`, {
    method: "POST",
    body: form,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || "Try-on submission failed");
  }
  return (await res.json()) as TryOnJobResponse;
}
