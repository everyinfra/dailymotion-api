"""Dailymotion API 示例（Dailymotion API in Python）。

  python main.py search football --out videos.csv                                                # 搜视频 / search videos
  python main.py video "<视频链接>" --out video.json                                             # 视频详情 / video detail
  python main.py channel https://www.dailymotion.com/euronews-en                                 # 频道资料 / channel
  python main.py channel-videos https://www.dailymotion.com/euronews-en --out channel_videos.csv # 频道视频 / channel videos
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜视频 / search videos")
    s.add_argument("keyword")
    v = sub.add_parser("video", help="视频详情 / one video")
    v.add_argument("url")
    c = sub.add_parser("channel", help="频道资料 / channel profile")
    c.add_argument("url")
    ch = sub.add_parser("channel-videos", help="频道视频 / a channel's videos")
    ch.add_argument("url")
    for x in (s, v, c, ch):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "video":
        rows, charged = fetch("video", {"url": a.url})
    elif a.cmd == "channel":
        rows, charged = fetch("channel", {"url": a.url})
    else:
        rows, charged = fetch("channel_videos", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
