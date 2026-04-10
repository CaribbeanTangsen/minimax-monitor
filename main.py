import requests
import time
import os
import sys
from datetime import datetime

API_URL = "https://www.minimaxi.com/v1/api/openplatform/coding_plan/remains"
API_KEY = 'sk-cp-D40gswpfhimYDm2kOgF8iHDTVjn9KFXzcr4B0cvOjeGWrAKU-6gFcyBgwtGjvkcxaXjnuHx7dfQONTMfS4wLDJYRwwF2A4yO6HfTZvkUIgkDNY3hS4BEzfw'

# ANSI 颜色码
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"


def clear_screen():
    os.system("cls" if sys.platform == "win32" else "clear")


def fetch_usage():
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    response = requests.get(API_URL, headers=headers)
    response.raise_for_status()
    return response.json()


def filter_minimax_m_star(data):
    return [
        item for item in data.get("model_remains", [])
        if item.get("model_name", "").startswith("MiniMax-M")
    ]


def format_timestamp(ms):
    return datetime.fromtimestamp(ms / 1000).strftime("%Y-%m-%d %H:%M:%S")


def make_bar(percent, width=20):
    filled = int(width * percent / 100)
    bar = "█" * filled + "░" * (width - filled)
    return bar


def get_color(percent):
    if percent > 50:
        return GREEN
    elif percent > 30:
        return YELLOW
    else:
        return RED


def display_usage(items):
    clear_screen()

    # Header
    print(f"\n  {BOLD}{BLUE}╭───────────────────────────────────────────╮{RESET}")
    print(f"  {BOLD}{BLUE}│{RESET}   MiniMax 用量监控  {BOLD}{BLUE}                    │{RESET}")
    print(f"  {BOLD}{BLUE}│{RESET}   更新于 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}      {BOLD}{BLUE}             │{RESET}")
    print(f"  {BOLD}{BLUE}╰───────────────────────────────────────────╯{RESET}\n")

    if not items:
        print(f"  {YELLOW}未找到 MiniMax-M* 相关用量数据{RESET}\n")
        return

    for item in items:
        model_name = item.get("model_name", "Unknown")

        weekly_total = item.get("current_weekly_total_count", 0)
        weekly_remain = item.get("current_weekly_usage_count", 0)  # API 返回的是剩余量
        weekly_used = weekly_total - weekly_remain

        interval_total = item.get("current_interval_total_count", 0)
        interval_remain = item.get("current_interval_usage_count", 0)  # API 返回的是剩余量
        interval_used = interval_total - interval_remain

        weekly_percent = (weekly_remain / weekly_total * 100) if weekly_total > 0 else 0
        interval_percent = (interval_remain / interval_total * 100) if interval_total > 0 else 0

        # Model card
        print(f"  {BOLD}┌── {model_name}{RESET}")
        print(f"  │")

        # Weekly usage
        weekly_bar = make_bar(weekly_percent)
        weekly_color = get_color(weekly_percent)
        print(f"  │  {BOLD}本周{RESET}")
        print(f"  │  {weekly_color}{weekly_bar}{RESET} {weekly_percent:5.1f}%")
        print(f"  │  剩余: {weekly_remain:,}  |  已用: {weekly_used:,}  |  总计: {weekly_total:,}")
        print(f"  │")

        # Interval usage
        interval_bar = make_bar(interval_percent)
        interval_color = get_color(interval_percent)
        print(f"  │  {BOLD}本周期{RESET}")
        print(f"  │  {interval_color}{interval_bar}{RESET} {interval_percent:5.1f}%")
        print(f"  │  剩余: {interval_remain:,}  |  已用: {interval_used:,}  |  总计: {interval_total:,}")
        print(f"  │")
        print(f"  └{'─' * 40}\n")

    print(f"  {BOLD}每 3 秒自动刷新 | 按 Ctrl+C 退出{RESET}\n")


def main():
    print("MiniMax 用量监控 (MiniMax-M*)")
    print("每3秒自动刷新，按 Ctrl+C 退出\n")

    while True:
        try:
            data = fetch_usage()
            items = filter_minimax_m_star(data)
            display_usage(items)
        except requests.exceptions.RequestException as e:
            print(f"\n请求失败: {e}")
        except Exception as e:
            print(f"\n错误: {e}")

        time.sleep(3)


if __name__ == "__main__":
    main()
