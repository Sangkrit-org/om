# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
#
# पाँच मिनट में ॐ : Windows 10/11 पर एक कमाण्ड से स्थापना।
# PowerShell खोल कर (Start में "PowerShell" खोजें) यह लिखें :
#
#   irm https://raw.githubusercontent.com/Sangkrit-org/om/main/sthapana/install.ps1 | iex
#
# विकल्प (पहले से सेट करें) :
#   $env:OM_DIR   = "$HOME\om"   ॐ कहाँ रहे
#   $env:OM_MODEL = "qwen3:4b-instruct-2507-q4_K_M"   मॉडल स्वयं चुनें (डिफ़ॉल्ट : स्मृति के अनुसार)
#   $env:OM_JAANCH = "1"         केवल जाँच, कुछ इंस्टॉल नहीं
#   $env:OM_HAAN  = "1"          हर प्रश्न का उत्तर "हाँ" मान कर चलें
#
# यह स्क्रिप्ट हर बड़े कदम से पहले पूछती है। Python, Git और Ollama न हों, तो उन्हें
# Windows के अपने winget से इंस्टॉल करती है। आपका कोई डेटा कहीं नहीं भेजा जाता।

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$Bhandar = "https://github.com/Sangkrit-org/om.git"
$OmDir   = if ($env:OM_DIR) { $env:OM_DIR } else { Join-Path $HOME "om" }
$Jaanch  = $env:OM_JAANCH -eq "1"
$Haan    = $env:OM_HAAN -eq "1"
$Embed   = "bge-m3"

function Kaho($t)  { Write-Host ""; Write-Host "ॐ $t" -ForegroundColor Yellow }
function Theek($t) { Write-Host "  ✓ $t" -ForegroundColor Green }
function Kami($t)  { Write-Host "  ✗ $t" -ForegroundColor Red }
function Ruko($t)  { Write-Host ""; Write-Host "रुकना पड़ा : $t" -ForegroundColor Red; throw "ॐ की स्थापना रुकी" }
function Poochho($prashn) {
    if ($Haan) { return $true }
    $u = Read-Host "  $prashn [हाँ/नहीं] (h/n)"
    return @("h", "H", "y", "Y", "हाँ", "हां", "ha", "haan") -contains $u.Trim()
}
function PathTaza {
    # winget से इंस्टॉल के बाद इसी खिड़की में नये कार्यक्रम दिखें
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
}
function Hai($naam) { return [bool](Get-Command $naam -ErrorAction SilentlyContinue) }
function PythonDhoondho {
    foreach ($c in @("py", "python")) {
        if (Hai $c) {
            $args1 = if ($c -eq "py") { @("-3") } else { @() }
            & $c @args1 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 2>$null
            if ($LASTEXITCODE -eq 0) { return , [string[]](@($c) + $args1) }
        }
    }
    return $null
}
function WingetSe($id, $naam) {
    if (-not (Hai "winget")) { Ruko "$naam चाहिए, और winget नहीं मिला। $naam स्वयं इंस्टॉल करके यही आदेश दोबारा चलायें।" }
    if (-not (Poochho "$naam इंस्टॉल करें (winget से)?")) { Ruko "$naam के बिना ॐ नहीं चल सकता।" }
    winget install -e --id $id --accept-source-agreements --accept-package-agreements --silent
    PathTaza
}

Kaho "पाँच मिनट में ॐ : स्थापना आरम्भ"
Write-Host "  स्थान : $OmDir"

# ---------- 1. जाँच ----------
Kaho "1. आवश्यक चीज़ों की जाँच"
$ram = [math]::Floor((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB)
$drive = (Split-Path -Qualifier $OmDir).TrimEnd(":")
$jagah = [math]::Floor((Get-PSDrive $drive).Free / 1GB)
$model = if ($env:OM_MODEL) { $env:OM_MODEL } elseif ($ram -ge 12) { "qwen3:8b" } else { "qwen3:4b-instruct-2507-q4_K_M" }
Write-Host "  स्मृति (RAM) : $ram GB  →  शिक्षक-मॉडल : $model"
Write-Host "  खाली जगह : $jagah GB (लगभग 8 GB चाहिए)"
if ($ram -lt 6) { Kami "6 GB से कम स्मृति पर ॐ बहुत धीमा चलेगा।" }
if ($jagah -lt 8) { Kami "खाली जगह कम है; मॉडल डाउनलोड में अड़चन आ सकती है।" }

$py = PythonDhoondho
if ($py) { Theek "Python : $(& $py[0] @($py[1..9]) --version 2>&1)" } else { Kami "Python 3.10 या नया नहीं मिला" }
if (Hai "git") { Theek "git : $(git --version)" } else { Kami "git नहीं मिला" }
if (Hai "ollama") { Theek "Ollama मिला" } else { Kami "Ollama नहीं मिला" }

if ($Jaanch) { Kaho "केवल जाँच (OM_JAANCH=1) : कुछ इंस्टॉल नहीं किया गया।"; return }

if (-not $py) { WingetSe "Python.Python.3.12" "Python"; $py = PythonDhoondho; if (-not $py) { Ruko "Python की स्थापना के बाद भी वह नहीं मिला। नयी PowerShell खिड़की में यही आदेश दोबारा चलायें।" } }
if (-not (Hai "git")) { WingetSe "Git.Git" "Git"; if (-not (Hai "git")) { Ruko "Git की स्थापना के बाद भी वह नहीं मिला। नयी PowerShell खिड़की में यही आदेश दोबारा चलायें।" } }
if (-not (Hai "ollama")) {
    Write-Host "  Ollama, मॉडल चलाने वाला मुक्त स्रोत कार्यक्रम है।"
    WingetSe "Ollama.Ollama" "Ollama"
    if (-not (Hai "ollama")) {
        $o = Join-Path $env:LOCALAPPDATA "Programs\Ollama"
        if (Test-Path (Join-Path $o "ollama.exe")) { $env:Path += ";$o" } else { Ruko "Ollama की स्थापना के बाद भी वह नहीं मिला। नयी PowerShell खिड़की में यही आदेश दोबारा चलायें।" }
    }
}

# Ollama चल रहा है? न हो तो आरम्भ करें।
ollama list *> $null
if ($LASTEXITCODE -ne 0) {
    Start-Process -WindowStyle Hidden ollama -ArgumentList "serve"
    foreach ($i in 1..10) { Start-Sleep -Seconds 1; ollama list *> $null; if ($LASTEXITCODE -eq 0) { break } }
    if ($LASTEXITCODE -ne 0) { Ruko "Ollama आरम्भ नहीं हो सका। Start में Ollama खोल कर यही आदेश दोबारा चलायें।" }
}
Theek "Ollama चल रहा है"

# ---------- 2. भण्डार ----------
Kaho "2. ॐ का भण्डार"
if (Test-Path (Join-Path $OmDir ".git")) {
    git -C $OmDir pull --ff-only --quiet; Theek "अद्यतन : $OmDir"
} elseif (Test-Path $OmDir) {
    Ruko "$OmDir पहले से है, पर वह ॐ का भण्डार नहीं। `$env:OM_DIR में दूसरा स्थान दे कर चलायें।"
} else {
    git clone --quiet --depth 1 $Bhandar $OmDir; Theek "लाया गया : $OmDir"
}

# ---------- 3. Python वातावरण ----------
Kaho "3. Python वातावरण और पैकेज"
$venv = Join-Path $OmDir ".venv"
if (-not (Test-Path $venv)) { & $py[0] @($py[1..9]) -m venv $venv }
$vpy = Join-Path $venv "Scripts\python.exe"
& $vpy -m pip install --quiet --upgrade pip
& $vpy -m pip install --quiet -r (Join-Path $OmDir "requirements.txt")
if ($LASTEXITCODE -ne 0) { Ruko "पैकेज इंस्टॉल नहीं हो सके।" }
Theek "पैकेज तैयार"

# ---------- 4. मॉडल ----------
Kaho "4. मॉडल डाउनलोड ($model और $Embed) : इंटरनेट की गति के अनुसार कुछ मिनट"
ollama pull $model; if ($LASTEXITCODE -ne 0) { Ruko "$model डाउनलोड नहीं हुआ।" }
ollama pull $Embed; if ($LASTEXITCODE -ne 0) { Ruko "$Embed डाउनलोड नहीं हुआ।" }
Theek "मॉडल तैयार"

# ---------- 5. आरम्भ करने का ढंग ----------
Kaho "5. ॐ खोलने का शॉर्टकट"
$cmd = Join-Path $OmDir "om.cmd"
# .cmd फ़ाइल केवल ASCII में, ताकि हर Windows पर ठीक चले (अद्यतन : om.cmd update)
$paath = @"
@echo off
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "$OmDir"
if /i "%~1"=="update" goto adyatan
ollama list >nul 2>&1 || start "" /min ollama serve
if not defined OM_MODEL set OM_MODEL=$model
".venv\Scripts\python.exe" shikshak.py "gyan/**/*.jsonl"
goto :eof
:adyatan
git pull --ff-only && ".venv\Scripts\python.exe" -m pip install --quiet -r requirements.txt && echo OM updated.
"@
[IO.File]::WriteAllText($cmd, ($paath -replace "`r?`n", "`r`n"), (New-Object System.Text.UTF8Encoding $false))
Theek "बना : $cmd"

$desk = [Environment]::GetFolderPath("Desktop")
if ($desk -and (Poochho "डेस्कटॉप पर 'ॐ शिक्षक' शॉर्टकट बनायें?")) {
    $sh = (New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $desk "ॐ शिक्षक.lnk"))
    $sh.TargetPath = "$env:ComSpec"
    $sh.Arguments = "/k `"$cmd`""
    $sh.WorkingDirectory = $OmDir
    $sh.Save()
    Theek "डेस्कटॉप पर 'ॐ शिक्षक' बना"
}

Kaho "स्थापना पूरी! डेस्कटॉप पर 'ॐ शिक्षक' खोलें, या लिखें :  $cmd"
Write-Host "  प्रश्न पूछें; बात समाप्त करने के लिए लिखें : बस"
Write-Host "  हिन्दी ठीक न दिखे, तो 'Windows Terminal' (Microsoft Store से) में खोलें।"
Write-Host "  ॐ आपके कम्प्यूटर पर ही चलता है; पूरी श्रृंखला के उत्तर आगे Sangkrit.net पर ॐ से मिलेंगे।"
