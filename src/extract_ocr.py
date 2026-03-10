import os
import pytesseract
import cv2
import numpy as np
from PIL import Image
from pdf2image import convert_from_path
from config import DPI, TESS_CONFIG

def preprocess_image(pil_page):
    """
    Enhances image for better OCR: Grayscale, Denoise, and Contrast.
    """
    img = np.array(pil_page)
    # 1. Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    
    # 2. Denoising
    denoised = cv2.fastNlMeansDenoising(gray, h=10)
    
    # 3. Contrast Stretching (CLAHE)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(denoised)
    
    return Image.fromarray(enhanced)

def run_ocr(pdf_path):
    # 1. Setup Debug Folders
    debug_dir = "data/debug_crops"
    os.makedirs(debug_dir, exist_ok=True)

    print(f"Converting PDF at {DPI} DPI...")
    pages = convert_from_path(pdf_path, dpi=DPI)

    amh_page_list = []
    eng_page_list = []

    for i, page in enumerate(pages):
        # 2. Preprocess (We use the same enhancement as before)
        # Note: I'm assuming preprocess_image is still in your script
        processed_page = preprocess_image(page)
        w, h = processed_page.size

        # 3. Calculate Regions
        header_margin = int(h * 0.39) if i == 0 else int(h * 0.07)
        footer_margin = int(h * 0.06)
        mid_point = w // 2
        # gutter = int(w * 0.01) 

        # 4. Perform the Physical Crops
        left_img = processed_page.crop((0, header_margin, mid_point, h - footer_margin))
        right_img = processed_page.crop((mid_point, header_margin, w, h - footer_margin))

        # 5. Save the Halves as PNGs
        amh_path = os.path.join(debug_dir, f"page_{i+1}_amh.png")
        eng_path = os.path.join(debug_dir, f"page_{i+1}_eng.png")
        
        left_img.save(amh_path)
        right_img.save(eng_path)

        # 6. Run OCR on the Saved Files
        # Using the file path directly is often more stable than passing PIL objects
        amh_text = pytesseract.image_to_string(Image.open(amh_path), lang="amh", config=TESS_CONFIG)
        eng_text = pytesseract.image_to_string(Image.open(eng_path), lang="eng", config=TESS_CONFIG)

        amh_page_list.append(amh_text)
        eng_page_list.append(eng_text)
        
        print(f"Page {i+1}: processed")

    return amh_page_list, eng_page_list