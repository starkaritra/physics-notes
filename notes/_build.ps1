param([Parameter(Mandatory=$true)][string]$Id, [Parameter(Mandatory=$true)][string]$Title)
$dir = $PSScriptRoot
$head = Get-Content "$dir\_head.htmlpart" -Raw
$head = $head.Replace('{{TITLE_SHORT}}', $Title)
$body = Get-Content "$dir\_body_$Id.htmlpart" -Raw
$foot = Get-Content "$dir\_foot.htmlpart" -Raw
Set-Content -Path "$dir\$Id.html" -Value ($head + $body + $foot) -NoNewline -Encoding UTF8
Remove-Item "$dir\_body_$Id.htmlpart"
"[built] $Id.html ($([math]::Round((Get-Item "$dir\$Id.html").Length/1KB,1)) KB)"
