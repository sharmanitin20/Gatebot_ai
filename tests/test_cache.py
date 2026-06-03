from app.services.cache import SemanticCache


def test_exact_match_hits_without_embedding() -> None:
    cache = SemanticCache()
    cache.store("Hello world", "Hi there")

    hit = cache.lookup(" hello   world ")

    assert hit is not None
    assert hit.response == "Hi there"


def test_semantic_match_hits_with_embedding() -> None:
    cache = SemanticCache(similarity_threshold=0.8)
    cache.store("pricing details", "Our plans start at 19 EUR", embedding=[1.0, 0.0])

    hit = cache.lookup("cost info", embedding=[0.9, 0.1])

    assert hit is not None
    assert hit.response == "Our plans start at 19 EUR"
