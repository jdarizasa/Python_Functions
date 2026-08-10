from wikibot import scrape

def test_scape():
    assert "Microsoft" in scrape("Microsoft")