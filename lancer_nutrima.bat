@echo off
rem Lance Nutrima sur ce PC (http://127.0.0.1:8501).
rem Pour l'ouvrir au reseau local : remplacer 127.0.0.1 par 0.0.0.0 ci-dessous
rem et autoriser le port 8501 dans le pare-feu Windows (reseaux prives uniquement).
cd /d "%~dp0"
title Nutrima - serveur
echo.
echo  Nutrima demarre sur http://127.0.0.1:8501
echo  Laisse cette fenetre ouverte. Ferme-la pour arreter Nutrima.
echo.
start "" http://127.0.0.1:8501
py -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true
pause
