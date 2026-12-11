# Quick push for in-class progress: .\push.ps1 "what I did"
param([string]$Message = "Class progress")
$stamp = Get-Date -Format "yyyy-MM-dd HH:mm"
git add -A
git commit -m "$Message ($stamp)"
git push
