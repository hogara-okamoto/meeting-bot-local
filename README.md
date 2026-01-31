# Meeting Bot Local (Prototype)

ローカルLLMを活用した、社内会議記録・議事録作成チャットボットのプロトタイプ。
セキュリティとコストを考慮し、外部クラウド（OpenAI API等）に依存せず、ローカル環境（On-Premise）での動作を目指す。

## 開発の背景・目的
* **目的:** 社内会議の音声をテキスト化し、議事録を自動生成する。
* **制約:** 機密情報を扱うため、ローカル環境で完結させたい。
* **現状:** まずはテキストベースでの要約機能を実装し、将来的に音声認識（STT）を統合する。

## 実行環境 (Hardware)
* **Machine:** Dell Precision Workstation
* **GPU:** NVIDIA RTX 4000 Ada Generation (VRAM 20GB)
    * *選定理由:* DGX Spark (VRAM 128GB) と比較検討したが、コストパフォーマンスと現状の要件（7B〜14Bモデルで十分）を考慮し、既存のRTX 4000を活用する方針とした。

## 技術スタック (Tech Stack)
### Backend / Inference Engine
* **Ollama:** ローカルLLMランタイム。OpenAI互換APIを提供。
* **Model:** `qwen2.5:14b`
    * *選定理由:* VRAM 20GBに収まるサイズでありながら、日本語性能とInstruction Following（指示従順性）が非常に高いため。Llama 3 よりも日本語の議事録作成に適している。

### Application Logic
* **Language:** Python 3.x
* **Library:** `openai` (Official Python SDK)
    * OllamaのAPIエンドポイント (`http://localhost:11434/v1`) に接続して利用。

## セットアップ手順 (Setup)

### 1. 前提条件
* WSL2 (Ubuntu) がインストール済みであること。
* NVIDIA Driver がインストールされ、WSL2からGPUが見えていること。

### 2. Ollamaのセットアップ
```bash
# インストール
curl -fsSL [https://ollama.com/install.sh](https://ollama.com/install.sh) | sh

# サーバー起動 (開発用)
ollama serve

# モデルのダウンロード
ollama pull qwen2.5:14b
```

### 3. プロジェクトのセットアップ

### 仮想環境の作成と有効化
```bash
python3 -m venv .venv
source .venv/bin/activate

# 依存ライブラリのインストール（インストールしていない場合）
pip install openai

# 起動方法
python3 main.py
```

### 開発ログ (History)

    2026-02-01: プロジェクト開始。
        Text-Generation-WebUI は構成が重いため不採用とし、軽量な Ollama を採用。
        RTX 4000 (20GB) で動作する最適なモデルとして Qwen 2.5 14B を選定。
        PythonスクリプトからOllama経由で議事録生成に成功。

### 今後の展望 (Roadmap)

    Frontend実装: Next.js (App Router) + Vercel AI SDK を用いてチャットUIを作成する。
    音声認識 (STT): Faster-Whisper を導入し、音声ファイルからの議事録作成を実装する。
    RAG (検索拡張生成): 過去の議事録を検索できる機能の検討。