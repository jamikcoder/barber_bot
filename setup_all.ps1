# -------------------------------
# BARBER BOT FULL SETUP SCRIPT
# -------------------------------

# 1️⃣ Git tekshirish
Write-Host "🔍 Git tekshirilmoqda..."
try {
    git --version | Out-Null
    Write-Host "✅ Git o‘rnatilgan"
} catch {
    Write-Host "❌ Git topilmadi! Iltimos, https://git-scm.com/download/win dan Git o‘rnating va skriptni qayta ishga tushiring."
    exit
}

# 2️⃣ Virtual muhit yaratish
Write-Host "🟢 Virtual muhit yaratilmoqda..."
python -m venv venv

# 3️⃣ Execution policy ruxsat
Write-Host "🟢 ExecutionPolicy tekshirilmoqda..."
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force

# 4️⃣ Virtual muhitni yoqish
Write-Host "🟢 Virtual muhit yoqilmoqda..."
& .\venv\Scripts\Activate.ps1

# 5️⃣ pip yangilash
Write-Host "🟢 pip yangilanmoqda..."
python -m ensurepip --upgrade
python -m pip install --upgrade pip

# 6️⃣ Aiogram o‘rnatish
Write-Host "🟢 Aiogram o‘rnatilmoqda..."
pip install -U aiogram

# 7️⃣ Git repozitoriya tayyorlash
Write-Host "🟢 Git repozitoriya tayyorlanmoqda..."
if (!(Test-Path ".git")) {
    git init
    git add .
    git commit -m "Initial commit"
    Write-Host "✅ Git init va commit bajarildi"
} else {
    Write-Host "✅ Git allaqachon mavjud"
}

# 8️⃣ GitHub remote qo‘shish bo‘yicha ko‘rsatma
Write-Host "📌 GitHub remote qo‘shish uchun quyidagilarni bajarishingiz kerak:"
Write-Host "git remote add origin https://github.com/YOURUSERNAME/barber_bot.git"
Write-Host "git push -u origin main"

Write-Host "🎉 Tayyor! Endi 'python bot.py' buyrug‘i bilan botni ishga tushiring."
