import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "አዋጅ ቁጥር 25-1988(Meron).pdf")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
CORPUS_DIR = os.path.join(BASE_DIR, "data", "corpus")

# OCR Settings
DPI = 500
TESS_CONFIG = "--psm 6"