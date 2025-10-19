import pandas as pd
import os

HISTORY_FILE = "history.xlsx"

def append_news_to_excel(news_list):
    rows = []

    for item in news_list:
        # 문자열 → datetime 객체 변환
        pub_raw = item.get("published", "")
        try:
            pub_dt = pd.to_datetime(pub_raw, utc=True)
            pub_str = pub_dt.strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            pub_dt = None
            pub_str = ""

        rows.append({
            "published": pub_raw,         # 원본 문자열
            "published_dt": pub_str,      # ISO 정렬 가능 문자열 ✅
            "category": item.get("category", ""),
            "ticker": item.get("ticker", ""),
            "source_name": item.get("source_name", ""),
            "title": item["title"],
            "link": item["link"]
        })

    df_new = pd.DataFrame(rows)

    if os.path.exists(HISTORY_FILE):
        try:
            df_old = pd.read_excel(HISTORY_FILE)
        except Exception:
            df_old = pd.DataFrame()

        df_combined = pd.concat([df_old, df_new], ignore_index=True)
        df_combined.drop_duplicates(subset=["title", "link"], inplace=True)
    else:
        df_combined = df_new

    df_combined.to_excel(HISTORY_FILE, index=False)
    print(f"✅ 기록 완료: {HISTORY_FILE}")
