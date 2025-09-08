import yaml
import requests

# 模擬不安全 YAML 載入（示範：請勿在實際專案使用）
def load_yaml_unsafe(path: str):
    with open(path, "r", encoding="utf-8") as f:
        # ❌ 高風險：未使用 safe_load
        return yaml.load(f, Loader=yaml.FullLoader)

def fetch_with_auth(url: str, token: str):
    # 用於說明 requests 在舊版的 302 https→http 風險（CVE-2018-18074）
    return requests.get(url, headers={"Authorization": f"Bearer {token}"}, allow_redirects=True)

if __name__ == "__main__":
    data = load_yaml_unsafe("sample.yml")
    print("YAML loaded (demo):", data)
