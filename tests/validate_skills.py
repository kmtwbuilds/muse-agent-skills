import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
errors = []
for skill in sorted((root / "skills").iterdir()):
    f = skill / "SKILL.md"
    if not f.exists():
        errors.append(f"{skill.name}: missing SKILL.md"); continue
    text = f.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{skill.name}: missing frontmatter"); continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(\S+)", fm, re.M)
    if not name or name.group(1) != skill.name:
        errors.append(f"{skill.name}: frontmatter name mismatch")
    if not re.search(r"^description:", fm, re.M):
        errors.append(f"{skill.name}: missing description")
    if not re.search(r"^version:\s*[0-9]+\.[0-9]+\.[0-9]+", fm, re.M):
        errors.append(f"{skill.name}: version missing")
    for section in (["SOP","Troubleshooting"] if "amplify" in skill.name else ["Decision"] if "preflight" in skill.name else ["Verification"]):
        if section not in text:
            errors.append(f"{skill.name}: missing section {section}")
    if re.search(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})", text):
        errors.append(f"{skill.name}: possible credential found")
for required in ["README.md", "INSTALL.md", "LICENSE", "CHANGELOG.md", "VERSION"]:
    if not (root / required).exists():
        errors.append(f"missing {required}")
if (root / "VERSION").read_text().strip() != "2.1.0":
    errors.append("VERSION is not 2.1.0")
print("\n".join(errors) if errors else "All skill validation checks passed.")
sys.exit(1 if errors else 0)
