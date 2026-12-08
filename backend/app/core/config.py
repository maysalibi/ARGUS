"""
Central configuration for ARGUS.

MVP NOTE: reads from environment variables with safe local defaults so the
service boots without any external dependency. In production, DATABASE_URL
should point at PostgreSQL and ANTHROPIC_API_KEY must be set for the real
LLM path (see app/services/llm_service.py for the mock fallback behavior).
"""
import os

DATABASE_URL = os.getenv("ARGUS_DATABASE_URL", "sqlite:///./argus_dev.db")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = os.getenv("ARGUS_ANTHROPIC_MODEL", "claude-sonnet-4-6")
JWT_SECRET = os.getenv("ARGUS_JWT_SECRET", "dev-only-insecure-secret-change-me")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = int(os.getenv("ARGUS_JWT_EXPIRE_MINUTES", "60"))
