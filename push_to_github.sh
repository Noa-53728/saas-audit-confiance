#!/bin/bash
set -e

# === CONFIGURATION ===
GITHUB_URL="https://github.com/Noa-53728/saas-audit-confiance"

# === SCRIPT ===
echo "🚀 Initialisation du dépôt Git..."
git init
git branch -M main

echo "🧩 Ajout des fichiers..."
git add .
git commit -m 'Initial commit - SaaS Audit Confiance Numérique'

echo "🔗 Connexion au dépôt distant..."
git remote add origin "$GITHUB_URL"

echo "📤 Envoi sur GitHub..."
git push -u origin main

echo "✅ Dépôt poussé avec succès !"
