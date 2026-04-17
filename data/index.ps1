# Read input files
$filePathFile = "txt\file.txt"
$ipFile       = "txt\shared.txt"

# Validate input files exist
if (!(Test-Path $filePathFile)) {
    Write-Error "File path definition not found: $filePathFile"
    exit 1
}

if (!(Test-Path $ipFile)) {
    Write-Error "IP definition not found: $ipFile"
    exit 1
}

# Read contents
$sourceFile = Get-Content $filePathFile -ErrorAction Stop | Select-Object -First 1
$targetIP   = Get-Content $ipFile -ErrorAction Stop | Select-Object -First 1

# Resolve absolute source path
$sourceFile = Resolve-Path $sourceFile

# Build destination path (Downloads folder)
$destinationPath = "\\$targetIP\C$\Users\Public\Documents\nofile-client"

# Validate source file exists
if (!(Test-Path $sourceFile)) {
    Write-Error "Source file does not exist: $sourceFile"
    exit 1
}

# Validate destination is reachable
if (!(Test-Path "\\$targetIP\C$")) {
    Write-Error "Cannot reach target system: $targetIP"
    exit 1
}

# Copy file
Copy-Item -Path $sourceFile -Destination $destinationPath -Force

