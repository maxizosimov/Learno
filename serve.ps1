# Serves the web folder at http://localhost:<port>/ using only what comes with Windows.
param([int]$Port = 8000, [switch]$NoBrowser)

$ErrorActionPreference = "Stop"
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot "web")) + [IO.Path]::DirectorySeparatorChar
$url = "http://localhost:$Port/"
$types = @{
    ".html" = "text/html; charset=utf-8"
    ".js"   = "text/javascript; charset=utf-8"
    ".css"  = "text/css; charset=utf-8"
    ".json" = "application/json; charset=utf-8"
    ".md"   = "text/plain; charset=utf-8"
    ".py"   = "text/plain; charset=utf-8"
}

# A "localhost" address doesn't need admin rights. Windows still listens on every network
# interface and only checks the Host header, so requests from other devices are refused below.
$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add($url)
try {
    $listener.Start()
} catch {
    Write-Host "Couldn't start on port $Port. Is Learno already running? ($($_.Exception.Message))"
    exit 1
}
Write-Host "Learno is running at $url (press Ctrl+C to stop)"

try {
    if (-not $NoBrowser) { Start-Process $url }
    while ($true) {
        # Wait in short steps so Ctrl+C works between requests.
        $pending = $listener.GetContextAsync()
        while (-not $pending.Wait(200)) { }
        $context = $pending.Result
        $response = $context.Response
        try {
            $path = [Uri]::UnescapeDataString($context.Request.Url.AbsolutePath).TrimStart("/")
            if ($path -eq "") { $path = "index.html" }
            $file = [IO.Path]::GetFullPath((Join-Path $root $path))
            $inside = $file.StartsWith($root, [StringComparison]::OrdinalIgnoreCase)
            if (-not $context.Request.IsLocal) {
                $response.StatusCode = 403
            } elseif ($inside -and [IO.File]::Exists($file)) {
                $type = $types[[IO.Path]::GetExtension($file).ToLowerInvariant()]
                if (-not $type) { $type = "application/octet-stream" }
                $bytes = [IO.File]::ReadAllBytes($file)
                $response.ContentType = $type
                $response.Headers.Add("Cache-Control", "no-cache")
                $response.ContentLength64 = $bytes.Length
                if ($context.Request.HttpMethod -ne "HEAD") {
                    $response.OutputStream.Write($bytes, 0, $bytes.Length)
                }
            } else {
                $response.StatusCode = 404
            }
        } catch {
            # A bad path or a closed browser tab shouldn't stop the server.
            Write-Host "Request failed: $($_.Exception.Message)"
            try { $response.StatusCode = 500 } catch { }
        } finally {
            try { $response.Close() } catch { }
        }
    }
} finally {
    $listener.Close()
}
