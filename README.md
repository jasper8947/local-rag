# 本地 RAG 問答系統（Multi-Document / CPU-only）

## 專案概述

本專案為 **完全在本地執行的 Retrieval-Augmented Generation（RAG）問答系統**，不依賴任何外部 API，適用於資源受限（CPU-only）環境。

支援：

- 多文件資料匯入（Multi-document ingestion）
- 語意搜尋（Semantic search）
- 回答來源追蹤（Source-aware answer generation）
- 模組化設計，方便實驗與擴展

---

## 系統架構

> 使用者問題 → 向量化（sentence-transformers） → FAISS 向量檢索 → Context 選取 → Ollama（phi3）生成回答 → 最終答案

---

## 技術

- **Python**
- **FAISS**（向量資料庫）
- **sentence-transformers**（語意嵌入）
- **Ollama**（本地 LLM，使用 phi3）

---

## 系統特色

- 支援多文件資料（技術文件 + FAQ）
- 提供資料來源標記（如：sample / faq）
- 完全本地化（無需外部 API）
- 適合 CPU 環境運行
- 模組化設計（方便實驗 RAG 各階段）

---

## 執行方式

### 1. 安裝 Ollama
```bash
ollama run phi3
```

### 2. 安裝套件
```bash
pip install -r requirements.txt
```

### 3. 執行程式
```bash
python app/main.py
```

### Documentation
- [experiment](experiment.md)
