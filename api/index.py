"""Vercel serverless function entry point for ScamShield."""

import os
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

# Load environment variables
from dotenv import load_dotenv
load_dotenv(project_root / ".env")

from app.main import app

# Vercel expects the app to be available as `app` or `handler`
# For FastAPI, we can use the app directly with Mangum
try:
    from mangum import Mangum
    handler = Mangum(app, lifespan="off")
except ImportError:
    # Fallback if mangum is not installed
    handler = app