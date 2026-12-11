"""Download the authors' public figure data, pinning the repository commit.

Source: Ghimenti et al., PNAS 123 (2026), e2520818123.
Only numerical figure data are downloaded; original manuscripts are not bundled.
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parent
REPO = "FedericoGhimenti/CleverAlgorithmsTimeReparametrization"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Physics-Commons-landmark-research"})
    with urllib.request.urlopen(req, timeout=40) as response:
        return response.read()


def main() -> None:
    commit = json.loads(get(f"https://api.github.com/repos/{REPO}/commits/main"))["sha"]
    tree = json.loads(get(f"https://api.github.com/repos/{REPO}/git/trees/{commit}?recursive=1"))
    paths = [entry["path"] for entry in tree["tree"]
             if entry["type"] == "blob" and entry["path"].startswith("fig3/")]

    def download(path: str) -> dict:
        url = f"https://raw.githubusercontent.com/{REPO}/{commit}/{path}"
        raw = get(url)
        output = ROOT / "published_data" / path
        output.parent.mkdir(exist_ok=True, parents=True)
        output.write_bytes(raw)
        return {"path": path, "url": url, "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest()}

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        files = list(pool.map(download, paths))
    manifest = {"repository": f"https://github.com/{REPO}", "commit": commit,
                "paper": "https://doi.org/10.1073/pnas.2520818123", "files": files,
                "interpretation": "Published mean overlap curves, not independent trajectories or uncertainty estimates."}
    (ROOT / "data_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"commit": commit, "files": len(files),
                      "bytes": sum(item["bytes"] for item in files)}, indent=2))


if __name__ == "__main__":
    main()
