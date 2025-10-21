Replit-ready Telegram bot (simple)
=================================

Files included:
- main.py         -> bot code (paste your token here)
- requirements.txt -> dependencies (Replit will auto-install)

How to run on Replit:
1. Go to https://replit.com and create a new Repl (choose Python).
2. Use the left sidebar 'Import code or design' -> 'Upload ZIP' and upload this ZIP.
3. Open main.py and replace the line:
     BOT_TOKEN = "PASTE_YOUR_TOKEN_HERE"
   with your real bot token (keep the quotes).
4. Click the green 'Run' button at the top.
5. In Telegram, open your bot and send /start.
   The bot will reply with a keyboard button: "🎯 Open Mini App".
   Tapping that button opens your Netlify site inside Telegram as a Web App.

Security note:
- Keep your bot token private. Do NOT commit it to public repos.
- If you want the bot to run 24/7, enable Replit's Always On (paid) or deploy on another host.

Troubleshooting:
- If the keyboard opens the link in external browser on some devices, try a different phone/Telegram version.
- Make sure your Netlify domain is added in BotFather via /setdomain if needed.