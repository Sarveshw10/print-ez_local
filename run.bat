@echo off
cd /d "%~dp0"
echo Starting PrintShop demo...
python -m pip install -r requirements.txt --quiet --disable-pip-version-check
start "" http://localhost:5000/?shop=demo
set DEMO_SHOP_NAME=Jeetu xerox center
set DEMO_OWNER_NAME=Jeetu bhau
python run_encrypted.py demo_app.py.enc shop.key
pause
