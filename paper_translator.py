import anthropic
import base64
import sys
from pathlib import Path


def translate_text(text: str, client: anthropic.Anthropic) -> str:
    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": (
                    "以下の英語論文を正確な日本語に翻訳してください。"
                    "専門用語は英語のまま残し、括弧内に日本語訳を添えてください。\n\n"
                    f"{text}"
                ),
            }
        ],
    )
    return message.content[0].text


def translate_pdf(pdf_path: str, client: anthropic.Anthropic) -> str:
    with open(pdf_path, "rb") as f:
        pdf_data = base64.standard_b64encode(f.read()).decode("utf-8")

    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "document",
                        "source": {
                            "type": "base64",
                            "media_type": "application/pdf",
                            "data": pdf_data,
                        },
                    },
                    {
                        "type": "text",
                        "text": (
                            "このPDFの英語論文を正確な日本語に翻訳してください。"
                            "専門用語は英語のまま残し、括弧内に日本語訳を添えてください。"
                        ),
                    },
                ],
            }
        ],
    )
    return message.content[0].text


def main():
    if len(sys.argv) < 2:
        print("使い方:")
        print("  PDFファイル: python paper_translator.py paper.pdf")
        print("  テキスト:    python paper_translator.py --text 'English text here'")
        sys.exit(1)

    client = anthropic.Anthropic()  # ANTHROPIC_API_KEY 環境変数から自動で読み込む

    if sys.argv[1] == "--text":
        if len(sys.argv) < 3:
            print("エラー: テキストを指定してください")
            sys.exit(1)
        text = " ".join(sys.argv[2:])
        result = translate_text(text, client)
    else:
        pdf_path = sys.argv[1]
        if not Path(pdf_path).exists():
            print(f"エラー: ファイルが見つかりません: {pdf_path}")
            sys.exit(1)
        result = translate_pdf(pdf_path, client)

    print(result)

    # 結果をファイルに保存
    output_path = Path(sys.argv[1] if sys.argv[1] != "--text" else "output").stem + "_ja.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)
    print(f"\n✓ 保存しました: {output_path}")


if __name__ == "__main__":
    main()
