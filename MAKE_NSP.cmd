@echo off
setlocal
cd /d "%~dp0"
if not exist "switch\KirbyAirRide\KirbyAirRide.nro" (echo Missing the locally built game NRO. & pause & exit /b 1)
if not exist "%USERPROFILE%\.switch\prod.keys" if not exist "prod.keys" (echo Use your own console keys: %USERPROFILE%\.switch\prod.keys & pause & exit /b 1)
python -m nton --version >nul 2>nul
if errorlevel 1 (echo Install the FOSS NTON utility from https://github.com/rlaphoenix/nton/releases or python -m pip install nton & pause & exit /b 1)
python -m nton build "switch\KirbyAirRide\KirbyAirRide.nro" --sdmc "/switch/KirbyAirRide/KirbyAirRide.nro" --name "Kirby Air Ride NX" --publisher "Dragoon contributors / NX port" --version "0.1.2"
if errorlevel 1 (echo NSP generation failed. & pause & exit /b 1)
echo Install the generated NSP only on your own modified console. Keep NRO and disc on SD.
pause
