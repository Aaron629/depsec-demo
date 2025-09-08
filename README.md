# depsec-demo

## 本地掃描
```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip
pip install pip-audit
# 掃描已安裝環境
pip-audit

# 或直接掃描檔案（不需安裝到環境）
pip-audit -r requirements.txt

# 產出 JSON 報告與 CycloneDX SBOM
pip-audit -r requirements.txt -f json -o pip-audit.json
pip-audit -r requirements.txt -f cyclonedx-json -o sbom-cyclonedx.json
