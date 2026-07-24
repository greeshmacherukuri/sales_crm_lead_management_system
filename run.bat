@echo off
cd /d "%~dp0"

echo =====================================
echo        SALES CRM STARTING...
echo =====================================

call venv\Scripts\activate.bat

streamlit run app.py

pause