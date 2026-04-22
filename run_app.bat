@echo off
echo Setting up environment...

python -m pip install --upgrade pip
pip install -r requirements.txt

echo Launching app...
python -m streamlit run app.py

pause