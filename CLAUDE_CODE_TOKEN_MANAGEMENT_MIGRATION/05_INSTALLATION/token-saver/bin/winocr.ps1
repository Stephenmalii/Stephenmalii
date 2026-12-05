# winocr.ps1 - Windows built-in OCR (Windows.Media.Ocr) for token-saver 0.2.0.
# The Windows counterpart of the macOS helper `tsvision ocr` (Apple Vision).
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File winocr.ps1 <image>
#
# Prints a JSON array of text lines: [{"text","x","y","w","h","conf"}], coordinates
# as fractions of the image size, origin top-left (the same shape _imgkit.ocr returns).
# Needs Windows PowerShell 5.1 (powershell.exe; WinRT types are not loadable from
# PowerShell 7) and an OCR language, which Windows normally installs with its display
# language. Reads the image only; writes nothing; sends nothing anywhere.
param([Parameter(Mandatory = $true)][string]$Path)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Foundation.IAsyncOperation`1, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.SoftwareBitmap, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Storage.Streams.RandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime]

$awaiter = [WindowsRuntimeSystemExtensions].GetMember('GetAwaiter').Where({
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' }, 'First')[0]
function Await($op, [Type]$type) { $awaiter.MakeGenericMethod($type).Invoke($null, @($op)).GetResult() }

$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if ($null -eq $engine) { [Console]::Error.WriteLine('no OCR language installed'); exit 3 }

$full = (Resolve-Path -LiteralPath $Path).Path
$file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($full)) ([Windows.Storage.StorageFile])
$stream = Await ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
$decoder = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
$W = [double]$decoder.PixelWidth; $H = [double]$decoder.PixelHeight

# The engine refuses images larger than MaxImageDimension: scale those down (coordinates stay fractions).
$max = [double][Windows.Media.Ocr.OcrEngine]::MaxImageDimension
$scale = [Math]::Min(1.0, $max / [Math]::Max($W, $H))
if ($scale -lt 1.0) {
    $t = New-Object Windows.Graphics.Imaging.BitmapTransform
    $t.ScaledWidth = [uint32][Math]::Floor($W * $scale); $t.ScaledHeight = [uint32][Math]::Floor($H * $scale)
    $t.InterpolationMode = [Windows.Graphics.Imaging.BitmapInterpolationMode]::Fant
    $bmp = Await ($decoder.GetSoftwareBitmapAsync([Windows.Graphics.Imaging.BitmapPixelFormat]::Bgra8,
            [Windows.Graphics.Imaging.BitmapAlphaMode]::Premultiplied, $t,
            [Windows.Graphics.Imaging.ExifOrientationMode]::RespectExifOrientation,
            [Windows.Graphics.Imaging.ColorManagementMode]::DoNotColorManage)) ([Windows.Graphics.Imaging.SoftwareBitmap])
} else {
    $bmp = Await ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
}
$sw = [double]$bmp.PixelWidth; $sh = [double]$bmp.PixelHeight
$result = Await ($engine.RecognizeAsync($bmp)) ([Windows.Media.Ocr.OcrResult])

$lines = New-Object System.Collections.ArrayList
foreach ($line in $result.Lines) {
    $x0 = [double]::MaxValue; $y0 = [double]::MaxValue; $x1 = 0.0; $y1 = 0.0
    foreach ($w in $line.Words) {
        $r = $w.BoundingRect
        $x0 = [Math]::Min($x0, $r.X); $y0 = [Math]::Min($y0, $r.Y)
        $x1 = [Math]::Max($x1, $r.X + $r.Width); $y1 = [Math]::Max($y1, $r.Y + $r.Height)
    }
    if ($line.Words.Count -eq 0) { continue }
    [void]$lines.Add([ordered]@{
        text = $line.Text
        x = [Math]::Round($x0 / $sw, 5); y = [Math]::Round($y0 / $sh, 5)
        w = [Math]::Round(($x1 - $x0) / $sw, 5); h = [Math]::Round(($y1 - $y0) / $sh, 5)
        conf = 1
    })
}
$stream.Dispose()
if ($lines.Count -eq 0) { '[]' } else { ConvertTo-Json -InputObject @($lines) -Compress -Depth 3 }
