import pathlib
text = pathlib.Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(text, encoding="utf-8")
print(text)
