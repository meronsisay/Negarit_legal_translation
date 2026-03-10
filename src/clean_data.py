import re

def clean_text(text, is_amharic=False):
    if not text:
        return ""

    # 1. Remove Structural OCR Noise (Bars, dashes, etc.)
    text = re.sub(r'[\|_\\/\-]{2,}', ' ', text) # Changed to 2+ to avoid breaking single hyphens
    
    # 2. Remove Dotted Leaders
    text = re.sub(r'\.{2,}', ' ', text)

    # 3. Targeted Gazeta Header/Footer Removal
    noise_patterns = [
        r'FEDERAL NEGARIT GAZETA',
        r'ፌዴራል ነጋሪት ጋዜጣ',
        r'Page \d+',
        r'ገጽ \d+',
        r'[<>=#@*&^%$]',
    ]
    for pattern in noise_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)

    if is_amharic:
        # 4. Strict Ethiopic Filter
        text = re.sub(r'[a-zA-Z]', '', text) 
        text = re.sub(r'[^\u1200-\u137F0-9።፣፤፥\s\(\)]', '', text)
    else:
        # 5. Strict English Filter
        # Remove Amharic characters
        text = re.sub(r'[\u1200-\u137F]', '', text)
        # Keep basic punctuation but remove symbols
        text = re.sub(r'[^A-Za-z0-9.,;:()\-\'\"\s]', '', text)

        # --- ADJUSTMENTS FOR LINE-BY-LINE AND NUMBERS ---
        # A. Handle "the." first
        text = re.sub(r'\bthe\s*\.', 'the', text, flags=re.IGNORECASE)

        # B. Change "1." to "1," explicitly (standalone word)
        text = re.sub(r'\b1\.\s+', '1, ', text)

        # C. Change leading numbers at start of lines (requires newlines to exist)
        text = re.sub(r'^\s*(\d+)\.\s+', r'\1, ', text, flags=re.MULTILINE)

    # 6. FINAL FORMATTING (CRITICAL CHANGE)
    # Instead of collapsing ALL whitespace, we collapse horizontal space 
    # but preserve the actual line structure (\n).
    
    # Replace multiple spaces/tabs with a single space, but keep newlines
    text = re.sub(r'[ \t]+', ' ', text)
    
    # Clean up each line individually
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    return "\n".join(lines)