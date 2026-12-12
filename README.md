# CompBio study folder

| Course | Folder | Where | Cost |
|---|---|---|---|
| Rosalind (algorithms on DNA/RNA/proteins) | `rosalind/` | https://rosalind.info | free |
| HarvardX Data Analysis for Life Sciences (stats + R for genomics) | `harvardx/` | edX / Harvard Online — choose **Audit** | free to audit |
| DeepChem (deep learning on molecules) | `deepchem/` | Google Colab | free |
| MIT 6.874 Deep Learning in the Life Sciences | `mit6874/` | YouTube + https://mit6874.github.io | free |

## Setup (already done)
- Python: `.venv` (Python 3.14, numpy, pandas, matplotlib, biopython, jupyter)
  - activate in PowerShell: `.\.venv\Scripts\Activate.ps1`
  - notebooks: `.\.venv\Scripts\jupyter.exe notebook`
- R 4.6.2 at `C:\Program Files\R\R-4.6.2` (not on PATH). Packages dplyr, rafalib, downloader in `harvardx/Rlib`,
  picked up automatically when R starts in `harvardx/` (via `.Rprofile`).
  - test: `cd harvardx; & "C:\Program Files\R\R-4.6.2\bin\Rscript.exe" check_setup.R`
  - nicer editor: install RStudio (optional) or the R extension for VS Code.

## Plan
- Rosalind + HarvardX side by side (code + statistics).
- DeepChem on Colab now, locally once the GPU machine is up → TasteBench.
- One MIT lecture a week, logged in `mit6874/lecture_log.md`.
- Rosalind: solve before looking at anyone's solution.
