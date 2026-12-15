import { submitTryOnJob } from "./api";
import { GarmentCategory } from "./types";

function bindImagePreview(input: HTMLInputElement, container: HTMLElement): void {
  input.addEventListener("change", () => {
    const file = input.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      container.innerHTML = "";
      const img = document.createElement("img");
      img.src = String(reader.result);
      img.alt = file.name;
      container.appendChild(img);
    };
    reader.readAsDataURL(file);
  });
}

export function initTryOnStudio(): void {
  const personInput = document.getElementById("personInput") as HTMLInputElement | null;
  const garmentInput = document.getElementById("garmentInput") as HTMLInputElement | null;
  const personBox = document.getElementById("personPreviewBox");
  const garmentBox = document.getElementById("garmentPreviewBox");
  const promptInput = document.getElementById("promptInput") as HTMLInputElement | null;
  const categorySelect = document.getElementById("categorySelect") as HTMLSelectElement | null;
  const dupattaToggle = document.getElementById("dupattaToggle") as HTMLInputElement | null;
  const runBtn = document.getElementById("runTryOnBtn") as HTMLButtonElement | null;
  const statusBanner = document.getElementById("statusBanner");

  if (!personInput || !garmentInput || !personBox || !garmentBox || !runBtn || !statusBanner) {
    return;
  }

  bindImagePreview(personInput, personBox);
  bindImagePreview(garmentInput, garmentBox);

  runBtn.addEventListener("click", async () => {
    const pFile = personInput.files?.[0];
    const gFile = garmentInput.files?.[0];
    if (!pFile || !gFile) {
      statusBanner.textContent = "Status: Please select both a wearer portrait and a Pakistani garment image.";
      return;
    }
    const prompt = promptInput?.value.trim() || "Pakistani embroidered shalwar kameez";
    const category = (categorySelect?.value as GarmentCategory) || "full_outfit";
    const expandDupatta = dupattaToggle?.checked ?? true;

    statusBanner.textContent = "Status: Normalizing to 768x1024 and preparing dupatta-aware conditioning...";
    try {
      const job = await submitTryOnJob(pFile, gFile, prompt, category, expandDupatta);
      statusBanner.textContent =
        `Status: Queued (${job.job_id}) | Prompt: "${job.preprocessing.sanitized_prompt}" | ` +
        `Mask coverage: ${(job.preprocessing.mask_coverage_ratio * 100).toFixed(1)}%`;
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err);
      statusBanner.textContent = `Status: Error — ${msg}`;
    }
  });
}

if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", initTryOnStudio);
}
