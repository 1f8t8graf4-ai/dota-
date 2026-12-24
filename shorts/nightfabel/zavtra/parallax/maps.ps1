param([string]$OutDir='C:/render/Parallax')
$ErrorActionPreference='Stop'
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
foreach($asset in 'brown_leather','fabric_leather_02','denim_fabric'){
    $data=Invoke-RestMethod "https://api.polyhaven.com/files/$asset"
    foreach($type in 'nor_gl','Rough','Diffuse'){
        $src=$data.$type.'2k'.jpg
        $to=Join-Path $OutDir "$asset-$type.jpg"
        if(!(Test-Path -LiteralPath $to)){Invoke-WebRequest -Uri $src.url -OutFile $to -TimeoutSec 30}
        if((Get-Item -LiteralPath $to).Length -ne $src.size){throw $to}
        Write-Output $to
    }
}
$note=Join-Path $OutDir 'period.jpg'
if(!(Test-Path -LiteralPath $note)){
    Invoke-WebRequest -Uri 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Usdollar100front.jpg/960px-Usdollar100front.jpg' -OutFile $note -TimeoutSec 30
}
if((Get-FileHash -LiteralPath $note).Hash -ne '93F2510D19DF89409EFEA8C9097E41FAF3DEA1F148A24F953EA06C5AD6FBC5C7'){
    throw 'Thumbnail has changed. Check period.jpg before rendering.'
}
