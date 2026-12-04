"""
Kiosk Server Launcher
Smart Body Posture Recognition & Guidance System
GLA University - B.Tech CSE Mini-Project (Team OG-Coders T-89)
"""

import sys
import webbrowser
import threading
import time
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from src.api.app import create_app
from src.database.db import DatabaseManager
from src.database.seed import seed_baseline_analytics
from config.settings import HOST, PORT, DEBUG


def open_browser_delayed(url: str, delay: float = 1.2) -> None:
    """Opens the kiosk UI in default browser once the server has booted."""
    time.sleep(delay)
    print(f"\n[Kiosk] Launching kiosk interface in browser: {url}")
    webbrowser.open(url)


def main():
    print("=" * 65)
    print(" Smart Body Posture Recognition & Guidance System v1.0.0")
    print(" GLA University - B.Tech CSE Mini-Project")
    print(" Team: OG-Coders (T-89) | UR: 2415500155 (Dhananjay Chaudhary)")
    print(" Mentor: Rohit Kumar Gupta Sir")
    print("=" * 65)

    db = DatabaseManager()
    seed_baseline_analytics(db)

    app = create_app()
    kiosk_url = f"http://{HOST}:{PORT}"

    # Open browser automatically in a background thread
    threading.Thread(target=open_browser_delayed, args=(kiosk_url,), daemon=True).start()

    print(f"\n[Kiosk] Server listening on {kiosk_url}")
    print("[Kiosk] Press Ctrl+C in terminal to stop server.\n")

    app.run(host=HOST, port=PORT, debug=DEBUG, use_reloader=False)


if __name__ == "__main__":
    main()
