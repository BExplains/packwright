"""Install a local Packwright connector and select this agent folder."""
import argparse
from pathlib import Path
import shutil
import tempfile

AGENT = Path(__file__).resolve().parent


def install(custom_nodes, source):
    if not custom_nodes.is_dir():
        raise ValueError("Choose the existing custom_nodes directory.")
    target = custom_nodes.resolve() / "ComfyUI-Packwright"
    if not target.exists():
        with tempfile.TemporaryDirectory(dir=custom_nodes) as scratch:
            staged = Path(scratch) / target.name
            if not source or not (source / "__init__.py").is_file():
                raise ValueError("Supply --connector-source with the extracted ComfyUI-Packwright connector folder.")
            shutil.copytree(source, staged, ignore=shutil.ignore_patterns(".git", "__pycache__", "agent-folder.txt"))
            check_connector(staged)
            staged.rename(target)
    check_connector(target)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf8", dir=target, delete=False) as output:
        output.write(str(AGENT))
    Path(output.name).replace(target / "agent-folder.txt")
    print(f"Connector: {target}\nAgent: {AGENT}")


def check_connector(folder):
    backend = folder / "__init__.py"
    if not backend.is_file() or '"/packwright/agent"' not in backend.read_text(encoding="utf8"):
        raise ValueError("Install the connector version that supports agent folder selection.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("custom_nodes", type=Path)
    parser.add_argument("--connector-source", type=Path, default=AGENT / "connector" / "ComfyUI-Packwright")
    args = parser.parse_args()
    try:
        install(args.custom_nodes, args.connector_source)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
