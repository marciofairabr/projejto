param(
    [string]$CommitMessage = "Atualização automática"
)

git add .
git commit -m $CommitMessage
git push origin main