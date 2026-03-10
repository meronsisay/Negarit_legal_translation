import re

def get_sentences(text, lang="amh"):
    # normalize whitespace
    text = re.sub(r'\s+', ' ', text)

    # protect "No." or "NO."
    text = re.sub(r'\b[Nn][Oo]\.', 'NoDOT', text)

    if lang == "amh":
        raw_sentences = re.split(r'[።፤፣]\s+', text)
    else:
        raw_sentences = re.split(r'(?<!\s)[.;:!?]\s+', text)
    sentences = []

    for s in raw_sentences:
        s = s.strip()

        # restore No.
        s = s.replace("NoDOT", "No.")

        # remove numbering like "1.", "(1)", "1)"
        #s = re.sub(r'^\(?\d+\)?[\.\)]?\s*', '', s)

        if len(s) < 10:
            continue

        sentences.append(s)

    return sentences