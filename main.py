"""
منصة الحبي - FastAPI Backend v1.0
Phase 0 - التأسيس
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(
    title="منصة الحبي API",
    version="1.0.0",
    description="محرك التداول الذكي"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok", "version": "1.0.0", "phase": "0"}

@app.get("/api/v1/markets/status")
def market_status():
    # سيتم ربطه بـ core/market.py لاحقاً
    return {"US": {"open": False}, "SA": {"open": True}}
