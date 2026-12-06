param([string]$ChannelName = 'Mildly Ominous')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$ink, $cream, $orange = @('#192238','#FFE4BB','#F27B63') | ForEach-Object {
    [Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($_))
}
foreach ($kind in 'logo','avatar','banner','watermark') {
    $width, $height, $x, $y, $scale = switch ($kind) {
        logo      { 600,600,300,280,1.12 }
        avatar    { 800,800,400,365,1.0 }
        banner    { 2560,1440,814,706,0.39 }
        watermark { 180,180,90,80,0.33 }
    }
    $bitmap = [Drawing.Bitmap]::new([int]$width,[int]$height)
    $g = [Drawing.Graphics]::FromImage($bitmap)
    $g.SmoothingMode = 'AntiAlias'
    $g.TextRenderingHint = 'AntiAliasGridFit'
    if ($kind -in 'banner','avatar') { $g.Clear($ink.Color) }
    $g.TranslateTransform($x,$y)
    $g.ScaleTransform($scale,$scale)
    $outline = [Drawing.PointF[]]@(
        [Drawing.PointF]::new(-228,-132), [Drawing.PointF]::new(220,-132),
        [Drawing.PointF]::new(220,108), [Drawing.PointF]::new(-86,108),
        [Drawing.PointF]::new(-168,195), [Drawing.PointF]::new(-168,108),
        [Drawing.PointF]::new(-228,108))
    $g.FillPolygon($cream,$outline)
    $g.FillEllipse($ink,-160,-48,74,74)
    $g.FillEllipse($ink,-50,-48,74,74)
    $g.FillEllipse($orange,72,7,74,74)
    $g.ResetTransform()
    if ($kind -eq 'banner') {
        $font = [Drawing.Font]::new('Segoe UI',104,[Drawing.FontStyle]::Bold,[Drawing.GraphicsUnit]::Pixel)
        $g.DrawString($ChannelName,$font,$cream,948,646)
        $font.Dispose()
    }
    $bitmap.Save((Join-Path $PSScriptRoot "$kind.png"),[Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose()
    $bitmap.Dispose()
}
$ink.Dispose()
$cream.Dispose()
$orange.Dispose()
