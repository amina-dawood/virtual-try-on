"""
FastAPI REST Entry Point for PK-VTON (Group BSEF23-19).
Exposes health, 768x1024 mask/pose preprocessing, and asynchronous GPU worker job contract.
"""
from __future__ import annotations
import uuid
from backend.app.preprocessing import prepare_tryon_conditioning
from backend.app.schemas import TryOnJobRequest

try:
    from fastapi import FastAPI, File, Form, HTTPException, UploadFile
    from fastapi.middleware.cors import CORSMiddleware
except ImportError:
    FastAPI = None  # type: ignore


def build_health_payload() -> dict:
    return {
        "service": "pkvton-fastapi-backend",
        "group_id": "BSEF23-19",
        "milestone": "M1-Sem7",
        "active_checkpoint": "e7_best.pt (Asymmetric Dual-LoRA r=16/r=8)",
        "resolution": "768x1024",
        "status": "ok",
    }


if FastAPI is not None:
    app = FastAPI(
        title="PK-VTON Virtual Try-On API (BSEF23-19)",
        description="Preprocessing & Diffusion Try-On API for Pakistani Traditional Clothing",
        version="0.7.0",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health")
    async def health_check() -> dict:
        return build_health_payload()

    @app.post("/api/preprocess/mask-pose")
    async def preprocess_inputs(
        person_image: UploadFile = File(...),
        garment_image: UploadFile = File(...),
        garment_description: str = Form("Pakistani embroidered shalwar kameez"),
        expand_dupatta_mask: bool = Form(True),
        mask_image: UploadFile | None = File(None),
    ) -> dict:
        try:
            p_bytes = await person_image.read()
            c_bytes = await garment_image.read()
            m_bytes = await mask_image.read() if mask_image is not None else None
            _, _, _, summary = prepare_tryon_conditioning(
                p_bytes, c_bytes, m_bytes, garment_description, expand_dupatta_mask=expand_dupatta_mask
            )
            return summary.to_dict()
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/api/tryon")
    async def submit_tryon_job(
        person_image: UploadFile = File(...),
        garment_image: UploadFile = File(...),
        garment_description: str = Form("Pakistani embroidered shalwar kameez"),
        category: str = Form("full_outfit"),
        expand_dupatta_mask: bool = Form(True),
    ) -> dict:
        try:
            job_req = TryOnJobRequest(
                garment_description=garment_description,
                category=category,  # type: ignore[arg-type]
                expand_dupatta_mask=expand_dupatta_mask,
            )
            job_req.validate()
            p_bytes = await person_image.read()
            c_bytes = await garment_image.read()
            _, _, _, summary = prepare_tryon_conditioning(
                p_bytes, c_bytes, None, job_req.garment_description, expand_dupatta_mask=expand_dupatta_mask
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

        return {
            "job_id": f"pkvton-{uuid.uuid4().hex[:10]}",
            "queue_state": "queued_for_gpu_worker",
            "request": job_req.to_dict(),
            "preprocessing": summary.to_dict(),
        }
