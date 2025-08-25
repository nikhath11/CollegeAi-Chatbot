import sqlite3
from tabulate import tabulate  # optional, for pretty tables

def view_analytics():
    conn = sqlite3.connect('analytics.db')
    cursor = conn.cursor()

    print("\n=== User Activity ===")
    cursor.execute("SELECT id, session_id, user_message, bot_reply, timestamp FROM user_activity ORDER BY timestamp DESC")
    rows = cursor.fetchall()
    if rows:
        print(tabulate(rows, headers=["ID", "Session ID", "User Message", "Bot Reply", "Timestamp"], tablefmt="grid"))
    else:
        print("No user activity recorded yet.")

    print("\n=== FAQ Usage ===")
    cursor.execute("SELECT id, faq_topic, clicked_count, last_clicked FROM faq_usage ORDER BY clicked_count DESC")
    rows = cursor.fetchall()
    if rows:
        print(tabulate(rows, headers=["ID", "FAQ Topic", "Clicked Count", "Last Clicked"], tablefmt="grid"))
    else:
        print("No FAQ usage recorded yet.")

    print("\n=== Query Stats ===")
    cursor.execute("SELECT id, query_text, count, last_asked FROM query_stats ORDER BY count DESC")
    rows = cursor.fetchall()
    if rows:
        print(tabulate(rows, headers=["ID", "Query Text", "Count", "Last Asked"], tablefmt="grid"))
    else:
        print("No queries recorded yet.")

    conn.close()

if __name__ == "__main__":
    try:
        from tabulate import tabulate
    except ImportError:
        print("Installing 'tabulate' module for better table display...")
        import subprocess, sys
        subprocess.check_call([sys.executable, "-m", "pip", "install", "tabulate"])
        from tabulate import tabulate

    view_analytics()
