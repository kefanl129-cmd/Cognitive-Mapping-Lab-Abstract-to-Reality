$ErrorActionPreference = 'Stop'

$ollama = Get-Command ollama -ErrorAction SilentlyContinue
if (-not $ollama) {
    throw 'Ollama is not installed or is not on PATH. Install it from https://ollama.com/download/windows and reopen PowerShell.'
}

$model = 'qwen3:8b'
$endpoint = 'http://127.0.0.1:11434/v1/chat/completions'
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$packets = Join-Path $base 'blind-test'
$output = Join-Path $packets 'responses'
$python = 'C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'

if (-not (Test-Path -LiteralPath $python)) {
    $pythonCommand = Get-Command python -ErrorAction SilentlyContinue
    if (-not $pythonCommand) {
        throw 'Python runtime was not found.'
    }
    $python = $pythonCommand.Source
}

try {
    $tags = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/tags' -Method Get -TimeoutSec 5
} catch {
    throw 'Ollama is installed but its local service is not responding on 127.0.0.1:11434. Start Ollama and retry.'
}

$installed = @($tags.models | ForEach-Object { $_.name })
if (-not ($installed -contains $model -or $installed -contains "$model-latest")) {
    throw "Model $model is not installed. Run: ollama pull $model"
}

$env:BLIND_MODEL_ENDPOINT = $endpoint
$env:BLIND_MODEL_NAME = $model
Remove-Item Env:BLIND_MODEL_API_KEY -ErrorAction SilentlyContinue

& $python (Join-Path $base 'run_blind_generation.py') `
    --packets $packets `
    --out $output `
    --repeats 5 `
    --temperature 0.2 `
    --max-tokens 500 `
    --seed-base 73100

if ($LASTEXITCODE -ne 0) {
    throw "Blind generation runner exited with code $LASTEXITCODE"
}

Write-Output "Local blind generations completed: $(Join-Path $output 'generations.json')"
