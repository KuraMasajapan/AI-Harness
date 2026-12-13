import os
import sys

# Vercel serverless entrypoint: re-export the FastAPI app from the project root.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: F401
