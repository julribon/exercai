import shutil
from pathlib import Path

YAML_HEADER = """---
title: "Exercice sur les fonctions"
format: html
---

"""

src = Path("responses")
dst = Path("responses_qmd")

shutil.copytree(src, dst)

for txt_file in dst.rglob("*.txt"):
    qmd_file = txt_file.with_suffix(".qmd")
    txt_file.rename(qmd_file)

    '''
    content = qmd_file.read_text()
    
    # Remove horizontal rules (lines that are just "---")

    for line in content.splitlines():
        if line.strip("-") == "":
            content = content.replace(line, "")

    qmd_file.write_text(YAML_HEADER + content)
    '''

print(f"Copied '{src}' to '{dst}', renamed .txt to .qmd, added YAML headers and removed horizontal rules")

