# スマホだけで開発を進める運用（海外・外出時）

Claude Code on the web（クラウド実行）を前提に、PCなしで進めるための手順。

## 出発前チェックリスト
- [ ] 未pushの変更をなくし、`main` を最新化
- [ ] `python -m pytest` が通る（外部通信なしで通る設計）
- [ ] CI（`ios.yml` / `site.yml`）が `main` で緑
- [ ] スマホのClaudeアプリで Code タブを開き、小さな修正→PRを1回試す
- [ ] GitHubモバイルアプリにログイン済み
- [ ] `ANTHROPIC_API_KEY` / Supabase キーは**クラウド側の環境変数**に置く（リポジトリに書かない）

## 旅行中の進め方
1. 1回の指示は小さく（1PR = 1テーマ）
2. 音声解析・採点まわりは `config/` の数値と `docs/SCORE.md` を根拠に変更し、変更理由をPRに書く
3. iOS 実機が必要な変更は PR に `needs-device-check` を付け、帰国後に確認

## スマホだけではやらないこと
- 音声の実ダウンロードを伴う大規模バッチ（`run` の大量実行）
- Supabase スキーマ変更・本番データの書き換え
- TestFlight / App Store 提出
- 総合評点の手動上書き（README の規約どおり禁止）

## 検証コマンド（cloud側で実行）
```bash
pip install -e '.[dev]'
python -m pytest
```
