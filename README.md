# 英語論文 翻訳ツール

Claude AIを使って英語論文を正確な日本語に翻訳するツールです。

## セットアップ

```bash
# 1. 依存ライブラリをインストール
pip install -r requirements.txt

# 2. APIキーを設定（.envファイルに書くか、直接ターミナルで設定）
export ANTHROPIC_API_KEY="sk-ant-xxxxxxxx"
```

APIキーは [Anthropic Console](https://console.anthropic.com/) で取得できます。

## 使い方

**PDFファイルを翻訳する:**
```bash
python paper_translator.py paper.pdf
```

**テキストを直接翻訳する:**
```bash
python paper_translator.py --text "The proposed method significantly outperforms the baseline."
```

翻訳結果は自動的にテキストファイルに保存されます（例: `paper_ja.txt`）。

## 特徴

- 専門用語は英語のまま残し、括弧内に日本語訳を添える
- PDFを直接読み込んで翻訳可能
- 翻訳結果を自動でファイル保存
