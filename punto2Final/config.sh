#!/bin/bash
# ================================================
# Script de configuración EC2 - Proyecto Final SO
# ================================================

echo "🔧 Actualizando sistema..."
sudo apt update -y
sudo apt upgrade -y

echo "🐍 Instalando Python y pip..."
sudo apt install -y python3 python3-pip

echo "📦 Instalando dependencias del proyecto..."
cd /home/ubuntu/punto2Final
pip install -r requirements.txt

echo "🌐 Habilitando puerto 8000..."
sudo ufw allow 8000

echo "✅ Configuración completada. Puedes probar tu app con:"
echo "uvicorn main:app --host 0.0.0.0 --port 8000"
