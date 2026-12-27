#!/usr/bin/env python3
"""One-time helper to generate a Google OAuth2 token JSON for Kaggle Secrets.

Zero secrets are stored in this repository. Run this locally once on your
machine, copy the printed JSON string, and paste it into Kaggle Notebook:
    Add-ons -> Secrets -> Name: GDRIVE_OAUTH_TOKEN (toggle ON)

Prerequisites (one-time in Google Cloud Console):
1. Create or select a project and enable the "Google Drive API".
2. Configure OAuth consent screen (add your own Google account as a test user,
   or publish the app so the refresh token does not expire after 7 days).
3. Create Credentials -> OAuth client ID -> Application type: "Desktop app",
   then download the client_secret_*.json file.

Usage:
    pip install google-auth-oauthlib
    python3 scripts/kaggle_gdrive_oauth.py /path/to/client_secret.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

SCOPES = ["https://www.googleapis.com/auth/drive"]


def main() -> int:
    if len(sys.argv) != 2:
        print("用法: python3 scripts/kaggle_gdrive_oauth.py /path/to/client_secret.json", file=sys.stderr)
        return 1

    secret_path = Path(sys.argv[1]).expanduser().resolve()
    if not secret_path.is_file():
        print(f"找不到凭证文件: {secret_path}", file=sys.stderr)
        return 1

    try:
        from google_auth_oauthlib.flow import InstalledAppFlow
    except ImportError:
        print("请先安装依赖: pip install google-auth-oauthlib", file=sys.stderr)
        return 1

    flow = InstalledAppFlow.from_client_secrets_file(str(secret_path), SCOPES)
    try:
        creds = flow.run_local_server(port=0, prompt="consent", access_type="offline")
    except Exception:
        # Headless fallback (e.g. SSH without local browser)
        creds = flow.run_local_server(port=0, open_browser=False, prompt="consent", access_type="offline")

    if not creds.refresh_token:
        print(
            "未获取到 refresh_token！请先到 Google 账号权限页面撤销该应用授权后重试，"
            "确保看到同意弹窗。",
            file=sys.stderr,
        )
        return 1

    payload = {
        "client_id": creds.client_id,
        "client_secret": creds.client_secret,
        "refresh_token": creds.refresh_token,
        "token_uri": creds.token_uri or "https://oauth2.googleapis.com/token",
        "scopes": list(creds.scopes or SCOPES),
    }

    print("\n=== 复制下面这一整行 JSON 到 Kaggle Secrets（名称: GDRIVE_OAUTH_TOKEN）===\n")
    print(json.dumps(payload, separators=(",", ":")))
    print("\n⚠️ 切勿将此输出提交到 Git 或分享给他人！", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
