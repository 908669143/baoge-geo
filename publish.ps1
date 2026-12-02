$ErrorActionPreference = "Stop"
gh auth status
if ($LASTEXITCODE -ne 0) { throw "请先运行 gh auth login，登录 GitHub 后再执行本脚本" }
$repo = Read-Host "输入仓库名，默认 tianshu-geo"
if ([string]::IsNullOrWhiteSpace($repo)) { $repo = "tianshu-geo" }
git init
git add .
git commit -m "docs: publish tianshu geo entity site"
gh repo create $repo --public --source . --remote origin --push
Write-Host "GitHub 仓库已创建。下一步到仓库 Settings -> Pages，选择 docs/ 目录。"
