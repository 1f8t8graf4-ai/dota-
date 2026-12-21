param([string]$OutDir='C:/render/Bureau')
$ErrorActionPreference='Stop'
New-Item -ItemType Directory -Force -Path $OutDir |Out-Null
foreach($asset in 'american_walnut_veneer','rosewood_veneer_02'){
    $data=Invoke-RestMethod "https://api.polyhaven.com/files/$asset"
    foreach($type in 'nor_gl','Rough','Diffuse'){
        $src=$data.$type.'2k'.jpg
        $to=Join-Path $OutDir "$asset-$type.jpg"
        if(!(Test-Path -LiteralPath $to)){Invoke-WebRequest -Uri $src.url -OutFile $to -TimeoutSec 45}
        if((Get-Item -LiteralPath $to).Length -ne $src.size){throw $to}
    }
}
