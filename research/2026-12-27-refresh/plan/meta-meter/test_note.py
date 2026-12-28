import hashlib, pathlib, re
BASE = pathlib.Path(__file__).parent
def test_note_hashes_and_verdicts():
    note = (BASE/"NOTE.md").read_text()
    assert "changed" in note.lower() or "unchanged" in note.lower()
    for h in re.findall(r"\b[0-9a-f]{64}\b", note):
        assert any(hashlib.sha256(p.read_bytes()).hexdigest()==h for p in BASE.iterdir() if p.is_file() and p.name!="NOTE.md"), h
    for f in BASE.glob("*.html"):
        assert (BASE/(f.stem+".headers.txt")).exists()

class TestPerPageVerdicts:
    def test_both_pages_have_unchanged_verdict(self):
        note = (BASE / "NOTE.md").read_text()
        # Each saved page stem must appear with an "unchanged" verdict on
        # the same bullet/line.
        for label in ("Subscriptions page", "Products page"):
            pattern = rf"{re.escape(label)}[^\n]*\*\*unchanged\*\*"
            assert re.search(pattern, note, flags=re.IGNORECASE), label

class TestReverseHashCheck:
    def test_every_saved_file_sha256_appears_in_note(self):
        note = (BASE / "NOTE.md").read_text()
        for path in sorted(BASE.iterdir()):
            if path.is_file() and path.name not in ("NOTE.md", "test_note.py"):
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                assert digest in note, path.name
