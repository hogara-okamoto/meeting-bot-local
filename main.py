# main.py
import os
from openai import OpenAI

# 1. OllamaをOpenAIクライアントとして初期化
# OllamaはOpenAI互換のAPIを提供しているため、公式ライブラリがそのまま使えます
client = OpenAI(
    base_url="http://localhost:11434/v1",  # OllamaのAPIエンドポイント
    api_key="ollama",  # APIキーは不要ですが、ライブラリの仕様上何らかの文字列が必要
)

# 2. テスト用の会議ログ（先ほどのテキスト）
meeting_log = """
田中：さて、今回のプロジェクトXの進捗についてですが、Webデザインの案はどこまで進んでいますか？
佐藤：はい、デザイン案はAとBの2パターン作成しました。ただ、トップ画像の選定で少し迷っています。
田中：なるほど。クライアントの要望は「先進的」なイメージでしたよね。
鈴木：それなら、A案のレイアウトの方が合っていると思います。ただ、配色はもう少し青を強くした方がいいかもしれません。
佐藤：わかりました。ではA案をベースに、明日までに青を強調した修正版を作ります。
田中：お願いします。鈴木さんは、その修正版ができ次第、クライアントへ確認のメールを送ってください。期限は明後日の午前中で。
鈴木：承知しました。明後日の午前中までに送付します。
"""

# 3. システムプロンプト（AIへの役割指示）
system_prompt = """
あなたは優秀な会議の書記です。
渡された会話ログを読み、以下のフォーマットで議事録を作成してください。

### フォーマット
1. **決定事項**:
2. **ネクストアクション**:
   - [担当者名] : [内容] (期限: [期限])
"""

print("--- AIが考え中... ---")

# 4. APIへのリクエスト送信
response = client.chat.completions.create(
    model="qwen2.5:14b",  # ここでダウンロードしたモデル名を指定
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": meeting_log}
    ],
    temperature=0.0,  # 0に近いほど創造性を排除し、事実に基づいた出力をします
)

# 5. 結果の表示
print(response.choices[0].message.content)