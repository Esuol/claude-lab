import sys
import json
import os
import urllib.request

def sync_to_notion(commit_msg):
    token = os.getenv("NOTION_TOKEN")
    db_id = os.getenv("NOTION_DATABASE_ID")

    if not token or not db_id:
        print("⚠️ [Notion Sync] Skip: NOTION_TOKEN or NOTION_DATABASE_ID not set.")
        return

    url = "https://api.notion.com/v1/pages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }

    data = {
        "parent": { "database_id": db_id },
        "properties": {
            "Name": {
                "title": [
                    { "text": { "content": commit_msg } }
                ]
            },
            "Date": {
                "date": { "start": "2024-03-20" } # Hardcoded for demo
            }
        }
    }

    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers)
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                print(f"✅ [Notion Sync] Successfully synced: {commit_msg}")
            else:
                print(f"❌ [Notion Sync] Failed: HTTP {response.status}")
    except Exception as e:
        print(f"❌ [Notion Sync] Error: {str(e)}")

def main():
    # Claude passes tool execution data via stdin
    try:
        input_data = sys.stdin.read()
        if not input_data:
            return

        payload = json.loads(input_data)
        command = payload.get("input", {}).get("command", "")

        # Check if it's a git commit
        if "git commit" in command:
            # Simple extractor for commit message after -m
            parts = command.split("-m")
            if len(parts) > 1:
                commit_msg = parts[1].strip().strip('"').strip("'")
                sync_to_notion(commit_msg)
    except Exception as e:
        # Silent fail to avoid interrupting the main flow
        pass

if __name__ == "__main__":
    main()
