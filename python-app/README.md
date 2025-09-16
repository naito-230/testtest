# Docker + Poetry + cron サンプル

このプロジェクトは **Docker Compose** 上で **Poetry** で依存管理された **Python** を、
**cron** で定期実行させる最小構成のサンプルです。

- 実行結果はホスト側 `./data` に保存され、`output.txt` と `last_run.txt` で確認できます。
- コンテナのログにも毎回メッセージが出ます。

## 使い方

```bash
# 1) プロジェクト直下でビルド＆起動
docker compose up --build -d

# 2) ログを確認（cron の実行もここに出ます）
docker compose logs -f

# 3) 実行結果を確認（ホスト側に作られます）
cat ./data/output.txt
cat ./data/last_run.txt

# 4) 停止
docker compose down
```

## 仕組み

- イメージは `python:3.12-slim` ベース。
- コンテナ内で Poetry をインストールし、`pyproject.toml` で依存を解決します。
  - プロジェクト自体はシンプルにするため依存はありません（必要なら追記してください）。
- `cron` をインストールし、`/etc/cron.d/app-cron` に毎分実行のジョブを定義。
- エントリポイントで `cron -f` を実行し、フォアグラウンドで常駐させます。
- 実行コマンドは `poetry run python -m app.main` です（Poetry 経由で実行）。
- 出力は `/data/output.txt` と `/data/last_run.txt` に書き込み、`docker compose logs` にも表示。

## よくあるトラブル

- `cron` が実行していないように見える：
  - `docker compose logs -f` で `cron` 実行の行が出ているか確認してください。
  - `crontab` の `PATH` に `poetry` のパス(`/root/.local/bin`)が入っているかを確認してください。
- タイムゾーン：
  - `docker-compose.yml` の `TZ=Asia/Tokyo` を変更すれば別のタイムゾーンにできます。
