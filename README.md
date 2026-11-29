<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,50:0f766e,100:38bdf8&height=170&section=header&text=Symlink%20Boundary%20Audit&fontSize=34&fontColor=ffffff&animation=fadeIn" width="100%" alt="Symlink Boundary Audit animated header"/>
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=900&color=38BDF8&center=true&vCenter=true&width=680&lines=Find+broken+links+and+root+escapes+safely" alt="Animated project tagline"/>
<p><img src="https://img.shields.io/github/license/CyberLoop-dev/symlink-boundary-audit"/> <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/symlink-boundary-audit"/> <img src="https://img.shields.io/github/stars/CyberLoop-dev/symlink-boundary-audit?style=social"/> <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/symlink-boundary-audit"/></p>
<img src="assets/mark.svg" width="112" alt="Symlink Boundary Audit project mark"/>
</div>

## 🧭 Overview
A read-only Python CLI that walks a chosen directory without following directory symlinks, then reports broken links, resolution loops, and links that resolve outside the selected root.

## ✨ Features
- 🔗 Finds symbolic links inside a directory tree.
- 🚧 Flags links whose resolved targets escape the chosen root.
- 🧩 Reports broken targets and resolution loops separately.
- 🧭 Does not follow directory symlinks or modify files.
- 📄 Supports text and JSON output.

## 🖥️ Demo
No hosted demo is configured. Run the project locally using the steps below.

## 🚀 Quick Start
1. Install the package: `python -m pip install -e .`.
2. Run `python -m symlink_boundary_audit ./project`.
3. Add `--json` or `--max-depth 4` to adjust the report.

## 🧰 Tech Stack
- Python 3.10+ standard library
- pathlib, os.scandir, argparse

## 🗂️ Folder Structure
- `pyproject.toml`
- `src/symlink_boundary_audit/cli.py`
- `tests/`

## 🛣️ Roadmap
- Add more documented edge-case examples.
- Improve machine-readable output and small workflow integrations.

## 🤝 Contributing
Issues and pull requests are welcome. Keep checks read-only unless a feature explicitly documents a safe output file.

## 📄 License
MIT. See [LICENSE](LICENSE).
<div align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:38bdf8,50:0f766e,100:111827&height=100&section=footer" width="100%" alt="Animated footer wave"/></div>
