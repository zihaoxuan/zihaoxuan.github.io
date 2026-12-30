from datetime import datetime, timezone
import json
import os
import re
import urllib.request


def fetch_scholar_html(scholar_id: str) -> dict:
    url = f"https://scholar.google.com/citations?user={scholar_id}&hl=en"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
            ),
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        html = resp.read().decode("utf-8", errors="ignore")

    nums = re.findall(r'<td class="gsc_rsb_std">(\d+)</td>', html)
    if len(nums) < 6:
        raise RuntimeError(f"Failed to parse citation stats from Google Scholar (found {len(nums)} values)")

    name_match = re.search(r'<div id="gsc_prf_in">([^<]+)</div>', html)
    name = name_match.group(1).strip() if name_match else "Zihao Xuan"

    return {
        "scholar_id": scholar_id,
        "name": name,
        "citedby": int(nums[0]),
        "citedby5y": int(nums[1]),
        "hindex": int(nums[2]),
        "hindex5y": int(nums[3]),
        "i10index": int(nums[4]),
        "i10index5y": int(nums[5]),
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "publications": {},
    }


def main():
    scholar_id = (os.environ.get("GOOGLE_SCHOLAR_ID") or "v9wNPcgAAAAJ").strip()
    author = fetch_scholar_html(scholar_id)

    os.makedirs("results", exist_ok=True)
    with open("results/gs_data.json", "w", encoding="utf-8") as outfile:
        json.dump(author, outfile, ensure_ascii=False, indent=2)

    shieldio_data = {
        "schemaVersion": 1,
        "label": "Citations",
        "message": str(author["citedby"]),
        "color": "73207c",
    }
    with open("results/gs_data_shieldsio.json", "w", encoding="utf-8") as outfile:
        json.dump(shieldio_data, outfile, ensure_ascii=False, indent=2)

    print(f"Updated Google Scholar stats: citedby={author['citedby']}, hindex={author['hindex']}, i10index={author['i10index']}")


if __name__ == "__main__":
    main()
