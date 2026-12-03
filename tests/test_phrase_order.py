import textrank


def test_phrases_follow_rank_instead_of_hash_or_source_order(monkeypatch):
    tokens = "beta and alpha and beta and gamma delta epsilon zeta".split()
    monkeypatch.setattr(textrank.nltk, "word_tokenize", lambda text: tokens)
    monkeypatch.setattr(textrank.nltk, "pos_tag", lambda words: [
        (word, "CC" if word == "and" else "NN") for word in words
    ])
    monkeypatch.setattr(textrank.nx, "pagerank", lambda graph, weight: {
        word: rank for rank, word in enumerate("zeta epsilon delta gamma beta alpha".split())
    })
    assert textrank.extract_key_phrases(" ".join(tokens)) == ["alpha", "beta", "gamma"]
