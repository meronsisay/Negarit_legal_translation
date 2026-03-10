def align_sentences(am_sentences, en_sentences):

    aligned = []

    min_len = min(len(am_sentences), len(en_sentences))

    for i in range(min_len):

        aligned.append({
            "id": i + 1,
            "amharic": am_sentences[i],
            "english": en_sentences[i]
        })

    print(f"Aligned {len(aligned)} sentence pairs")

    return aligned