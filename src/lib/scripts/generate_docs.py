"""
Generate documentation for AtlasTrace modules.
Exports Markdown summaries of scanners, topology, classifier, scoring, and dashboard.
"""

import os

# Paths relative to this script
SRC_DIR = "../atlastrace"
DOCS_DIR = "../../docs"

MODULES = [
    "scanner",
    "topology",
    "classifier",
    "scoring",
    "dashboard"
]

def generate_module_doc(module_name):
    """
    Generate Markdown documentation for a single module.
    """
    doc_path = os.path.join(DOCS_DIR, f"{module_name}.md")
    os.makedirs(DOCS_DIR, exist_ok=True)

    with open(doc_path, "w") as f:
        f.write(f"# {module_name.capitalize()} Module\n\n")
        f.write("## Files and Code\n\n")

        module_path = os.path.join(SRC_DIR, module_name)
        if not os.path.exists(module_path):
            f.write("_Module not found_\n")
            return

        for file in sorted(os.listdir(module_path)):
            if file.endswith(".py") and file != "__init__.py":
                f.write(f"### {file}\n")
                f.write("```python\n")
                file_path = os.path.join(module_path, file)
                with open(file_path, "r") as src_file:
                    f.write(src_file.read())
                f.write("\n```\n\n")

if __name__ == "__main__":
    for module in MODULES:
        generate_module_doc(module)
    print(f"Documentation generated in {os.path.abspath(DOCS_DIR)}")
