'''
from src.extract_ocr import run_ocr
from src.clean_data import clean_text
from src.get_sentences import get_sentences
from src.align_sentences import align_sentences
from config import RAW_DATA_PATH
import json
import os

def main():
    print("Running OCR...")
    amh_pages, eng_pages = run_ocr(RAW_DATA_PATH)
    
    all_aligned = []
    global_id = 1

    # Process page by page to prevent "Error Snowballing"
    for i in range(len(amh_pages)):
        # 1. Clean current page
        amh_clean = clean_text(amh_pages[i], is_amharic=True)
        eng_clean = clean_text(eng_pages[i], is_amharic=False)

        # 2. Split current page into sentences
        amh_sents = get_sentences(amh_clean, lang="amh")
        eng_sents = get_sentences(eng_clean, lang="eng")

        # 3. Align sentences for THIS PAGE ONLY
        # This uses your quality-check align_sentences function
        page_aligned = align_sentences(amh_sents, eng_sents)
        
        # 4. Add to global list and fix the IDs
        for entry in page_aligned:
            entry["id"] = global_id
            all_aligned.append(entry)
            global_id += 1
        
        print(f"Page {i+1}: Aligned {len(page_aligned)} pairs.")

    # -------------------------------------------------
    # 5. SAVE PARALLEL CORPUS (Using all_aligned)
    # -------------------------------------------------
    os.makedirs("data/corpus", exist_ok=True)

    # Save JSON
    with open("data/corpus/parallel_sentences.json", "w", encoding="utf-8") as f:
        json.dump(all_aligned, f, ensure_ascii=False, indent=4)

    # Save Plain Text for Training
    with open("data/corpus/amharic.txt", "w", encoding="utf-8") as f:
        for pair in all_aligned:
            f.write(pair["amharic"] + "\n")

    with open("data/corpus/english.txt", "w", encoding="utf-8") as f:
        for pair in all_aligned:
            f.write(pair["english"] + "\n")

    print(f"Success! Total corpus: {len(all_aligned)} sentence pairs.")
if __name__ == "__main__":
    main()
'''



from src.extract_ocr import run_ocr
from src.clean_data import clean_text
from config import RAW_DATA_PATH
import json
import os
# def main():
#     # 1. OCR returns lists of raw pages
#     amh_raw_pages, eng_raw_pages = run_ocr("data/raw/አዋጅ ቁጥር 25-1988(Meron).pdf")
    
#     print("Cleaning and structuring into paragraph format...")
#     page_corpus = []

#     for i in range(len(amh_raw_pages)):
#         # clean_text now returns a single string with spaces instead of \n
#         clean_amh = clean_text(amh_raw_pages[i], is_amharic=True)
#         clean_eng = clean_text(eng_raw_pages[i], is_amharic=False)

#         # Build the page object
#         page_entry = {
#             "page_id": i + 1,
#             "amharic": clean_amh,
#             "english": clean_eng
#         }
        
#         # Only add if the page actually contains text
#         if len(clean_amh) > 10:
#             page_corpus.append(page_entry)

#     # 2. Save results
#     os.makedirs("data/corpus", exist_ok=True)
#     output_file = "data/corpus/parallel_pages.json"
    
#     with open(output_file, "w", encoding="utf-8") as f:
#         # indent=4 still helps make the JSON structure itself readable
#         json.dump(page_corpus, f, ensure_ascii=False, indent=4)

#     print(f"Done! Created paragraph-level corpus with {len(page_corpus)} pages.")

def main():
  

    amh_raw_pages, eng_raw_pages = run_ocr(RAW_DATA_PATH)
    
    print(f"Processing {len(amh_raw_pages)} pages...")
    page_corpus = []

    for i in range(len(amh_raw_pages)):
        clean_amh_str = clean_text(amh_raw_pages[i], is_amharic=True)
        clean_eng_str = clean_text(eng_raw_pages[i], is_amharic=False)

        # Filter out "Ghost Lines" (lines with fewer than 3 characters)
        # This prevents random dots/noise from being counted as lines.
        amh_lines = [l for l in clean_amh_str.split('\n') if len(l.strip()) > 2]
        eng_lines = [l for l in clean_eng_str.split('\n') if len(l.strip()) > 3]


        page_entry = {
            "page_id": i + 1,
            "amharic_lines": amh_lines,
            "english_lines": eng_lines,
            "line_count_amh": len(amh_lines),
            "line_count_eng": len(eng_lines),
        }
        
        if len(amh_lines) > 0 or len(eng_lines) > 0:
            page_corpus.append(page_entry)

    # Save results
    os.makedirs("data/corpus", exist_ok=True)
    output_file = "data/corpus/parallel_lines.json"
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(page_corpus, f, ensure_ascii=False, indent=4)

    print(f"Done! Created corpus with {len(page_corpus)} pages.")

if __name__ == "__main__":
    main()