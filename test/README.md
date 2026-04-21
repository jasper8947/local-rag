# RAG 系統實驗總結

## 1. Baseline 基準設定

基準系統採用以下設定：

- Chunk size：300  
- Top-K：3  
- 基本 retrieval prompt（未加嚴格限制）

結果：

系統能產生準確且相關性高的回答，偶爾略顯冗長，但沒有明顯的幻覺（hallucination）問題。

---

## 2. Chunk Size 實驗

測試三種 chunk size：300、500、800。

結果：

- 300：在精準度與檢索相關性之間最平衡  
- 500：提供較多上下文，但專注度略為下降  
- 800：上下文稀釋，輸出較冗長且重複  

結論：

較小的 chunk size（300）能提供更好的檢索精準度與資訊聚焦效果。

---

## 3. Top-K 實驗

測試 Top-K：1、3、5。

結果：

- k = 1：上下文不足，容易遺漏關鍵資訊  
- k = 3：在相關性與完整性之間最平衡  
- k = 5：生成較多雜訊與不直接相關內容  

結論：

k = 3 在資訊提供上的相關性與完整性之間最平衡。

---

## 4. Prompt 設計實驗

測試兩種 prompt：

- 一般 prompt  
- 嚴格 prompt（僅允許依據 context 回答）

結果：

- 嚴格 prompt 可降低幻覺，提升對檢索內容的依賴  
- 一般 prompt 較具彈性，但回答有時不夠受控  

結論：

嚴格 prompt 能顯著提升 RAG 系統的事實正確性與可靠性。

---

## 5. 延遲（Latency）評估

測試環境：

- MacBook Air（CPU-only）  
- Ollama + Phi-3  

結果：

- 平均回應時間：約 7 秒  

影響因素：

- Chunk size  
- Top-K  
- 模型推論速度（CPU）

---

## 6. 核心洞察

- RAG 效能對檢索參數（chunk size、Top-K）高度敏感  
- Prompt 設計直接影響回答品質  
- CPU 部署雖有延遲，但仍適用於輕量應用  

---

## 7. 限制與未來方向

目前限制：

- 資料集規模較小  
- 僅使用 CPU 

未來優化：

- 擴大資料集規模  
- 引入 reranking 機制  
- 加入評估指標（如 retrieval accuracy）  