@echo off
echo Running Tests...
call venv\Scripts\activate.bat
python -m pytest
pause
