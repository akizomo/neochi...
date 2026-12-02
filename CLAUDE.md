# NeochiPickzz — Claude Code Context

ポッドキャストの寝落ち評点（🎯🌊🎧）を測る解析パイプライン＋紹介サイト＋iOSアプリ。概要とコマンドは [README.md](./README.md)。

## 必読
- 評点ルール: `config/`（`scoring.yaml` / `z_rank.yaml` / `rubric.md`）、`docs/SCORE.md`
- 表示文字列は `neochi/strings.py` だけに書く。`tests/test_strings.py` が禁止語・🥄 を検査する
- 総合評点は `scoring.final_star` の機械的な算出のみ。手で上書きしない
- 文字起こしはコミットしない。音声は保存・配信しない

## Safety Rules
- Supabase のスキーマ変更・本番データ書き換えは、影響範囲を説明して承認を得てから実行する
- APIキー類は環境変数のみ。リポジトリにも出力にも書かない

## クラウド／スマホ作業ルール（外出・海外時）
詳細は [docs/TRAVEL_MOBILE.md](./docs/TRAVEL_MOBILE.md)。
- 1PR = 1テーマ。`main` へ直接pushせず、ブランチ＋PRにする
- PR前に `python -m pytest` を通す。通らなければPR本文に理由を書く
- 大規模バッチ実行・Supabase変更・ストア提出はスマホ作業では行わない
- iOS実機が必要な変更は PR に `needs-device-check` と明記する
- 最後に、変更内容・検証結果・未確認事項を3行以内でPR本文に残す
