
An automated intraday US equity quantitative trading system combining a traditional tree model with a locally fine-tuned LLM (paper trading)

---

**Project Description**：

**quant-toy** is an **end-to-end, Long-Only US equity 15-minute intraday quantitative research, LLM fine-tuning co-decision, and automated Alpaca Paper Trading system**. Rather than letting a small-parameter LLM independently determine position sizes or manage risk, it decomposes trading into a **four-layer collaborative architecture**—combining a **calibrated tabular tree model** for signal selection, a **locally fine-tuned `Qwen3-4B` LLM** for dynamic position sizing, an **asynchronous external event-intelligence guard** for breaking news vetoes, and a **deterministic Python execution engine** for hard risk guardrails—running unattended on a market-hours-scheduled cloud VM with a continuous data flywheel.

Github : https://github.com/finnianryan/quant-toy

---

### How It Works

The decision pipeline enforces **strict separation of concerns and anti-leakage financial time-series engineering**, running from raw Alpaca SIP market data ingestion through offline calibration, LoRA SFT, and live Alpaca Paper Trading execution.

#### 1. Leak-Free Multi-Timeframe Data & Feature Pipeline
The system tracks **15 liquid US large-cap leaders** (`AAPL, MSFT, NVDA, AMZN, META, GOOGL, AMD, AVGO, MU, TSLA, COST, JPM, WMT, LLY, XOM`) while keeping **`SPY` and `QQQ` strictly as non-traded dual benchmarks**:
- **Anti-Leakage Time-Series Rules**: Excludes exchange half-days from historical training; aligns daily (`1d`) features strictly to `T-1` and hourly (`1h`) bars backward to `h1_bar_close_time <= m15_bar_close_time`; forward-fills thin extended-hours slots strictly intraday (zero overnight carry); and splits 3 years of data (`344,022` entry-window rows) chronologically into `Train (67%) / Val (16%) / Test (17%)` separated by **3-trading-day Embargo gaps**.
- **42-Dimensional Feature Set & Friction-Adjusted Labeling**: Computes multi-timeframe trend, dual-benchmark CAPM alpha (`SPY`/`QQQ`), key price anchors (`VWAP`, `PMH/PML`, `PDH/PDL`), time-of-day relative volume (`ToD RVOL`), trailing 10-bar candle microstructure, and real historical event risk (`193` BMO/AMC earnings + `99` FOMC/CPI/NFP releases). Every entry bar is labeled via **Triple Barrier (`+2.0 ATR` TP / `-1.0 ATR` SL / `18-bar` 4.5h timeout)** net of **5 bps round-trip slippage**.

#### 2. Tabular Tree Calibrator (Primary Signal Backbone)
Offline evaluation demonstrated that standalone small LLMs struggle with continuous numerical boundaries (`Qwen3-4B` standalone `A-only` returned `-0.70%`, Sharpe `-1.982`), whereas tabular ensembles excel at structured probability estimation:
- **3-Class Probability Modeling**: Fits a **Train-only 5-fold Purged OOF (3-day Embargo)** ensemble blending **`70% LightGBM` + `30% LogisticRegression` + `IsotonicRegression`** directly on `SL / TO / TP` outcomes, decoupling directional edge from raw volatility.
- **Expected R-Multiple Grading**: Computes conditional directional win probability `p_hat = P(TP) / (P(TP) + P(SL))` and slippage-adjusted Expected R-Multiple `E[R]`. Hard pre-filters immediately assign `NONE` under `event_risk == "high"`, `ATR% < 0.12%`, or `bearish` regime; live execution trades **only top-expectancy Grade A** candidates (`0.6106` Test TP AUC).

#### 3. Locally Fine-Tuned `Qwen3-4B` for Dynamic Position Sizing
Instead of replacing the tree model, a locally fine-tuned **`Qwen/Qwen3-4B-Instruct-2507`** acts as a microstructure-aware position-sizing modulator:
- **Calibration-Guided SFT & Completion-Only Loss**: Curated `22,682` ChatML samples (`17,882` train / `2,400` val / `2,400` test; `~25% BUY / ~75%` stratified `SKIP` across bull traps, event windows, bearish/low-vol guards, and chop), explicitly discarding `27,839` low-prior lucky rebounds (`is_lucky_noise`). Trained with **LoRA (`r=16, alpha=32`, `0.8145%` trainable params)** and **Completion-Only Loss** (masking system/user prompts to `-100`), achieving **`100%` JSON validity and exact key-order compliance** (`analysis -> setup_grade -> action`) on the held-out test set.
- **CPU Quantized Serving & Drawdown Synergy**: Merged and quantized to **`Q4_K_M GGUF` (~2.4 GB)** served locally via `llama-server` at zero external API cost. For each `Tree(A)` candidate, `LLM = BUY` allocates **`5.0%`** base equity while `LLM = SKIP` (or inference fallback) scales down to **`3.0%`**. On the first `15,000` consecutive out-of-sample Test bars (5 bps slippage), this synergy traded a modest slice of absolute return (`+1.61% -> +1.40%`) to **reduce max drawdown by 35% (`-0.20% -> -0.13%`)** and raise annualized Sharpe from `+5.393` to **`+6.202`** *(short-horizon annualized figure for apples-to-apples comparison)*.

#### 4. External Event Intelligence Guard & Deterministic Risk Engine
Price bars cannot capture sudden tariffs, FDA rejections, or export controls, and capital management is never delegated to probabilistic LLM outputs:
- **External Event Intel Guard**: Runs 3 scheduled pre-market scans per trading day (72h lookback on Mondays) collecting only 4 categories of substantive hard events into a 6-hour TTL JSON manifest (`ELEVATED / HALVE_SIZE -> 0.5x`; `HIGH / BLOCK_BUY -> hard veto`).
- **Deterministic Python Guardrails**: Hard-locks `APCA_PAPER=true` and `--dry-run` by default; submits native **Alpaca Bracket Orders** (`+2.0 ATR` Limit TP / `-1.0 ATR` Stop SL); enforces live `15 bps` bid-ask spread cap, `25m` bar-freshness check, per-symbol mutex, `15%` single-symbol / `80%` total exposure caps, `-3.0%` daily loss circuit breaker, `4.5h` timeout exits, and **two-phase batch-cancel RTH EOD flattening (`15:45 ET`, half-day calendar-aware)** with aggressive after-hours limit fallback.

End-to-end live decision & sizing flow:
```text
[ Alpaca SIP 15m/1d + Live Quotes ] ──► 42-Dim Leak-Free Features + Event Calendars
                                                     │
        ┌────────────────────────────────────────────┼────────────────────────────────────┐
        ▼                                            ▼                                    ▼
[ 1. Tree Calibrator ]                   [ 2. Local Qwen3-4B ]                [ 3. External Intel ]
70% LGBM + 30% LR + Isotonic             Q4_K_M GGUF @ llama-server           Pre-market 6h TTL JSON
└─ Filter: Grade A only                  └─ BUY: 5.0% | SKIP/Err: 3.0%        └─ 1.0x | 0.5x | Veto
                                                     │
                                                     ▼
[ 4. Deterministic Python Risk & Execution Engine ]
target_pct = min(base_pct_LLM × intel_mult × bearish_mult, 15%)  ──► Native Bracket Order & EOD Flatten
```

#### 5. Unattended Cloud Operations, Data Flywheel & Paper Validation
- **Market-Hours Cloud Automation**: Runs on a scheduled Linux VM (`America/New_York`, Monday–Friday `03:50–20:20 ET`) managed by three `systemd` services (`llama-quant`, `quant-collector`, `quant-trader`), shutting down automatically off-hours and on weekends.
- **Continuous Data Flywheel & Auditability**: Every 15 minutes, `collect_live_data.py` logs live features, spreads, and raw LLM outputs, then backfills realized 18-bar Triple Barrier labels (`1,539` samples collected in the initial week with `100%` JSON validity) and incrementally syncs logs and Alpaca fills to Google Drive via SHA-256 webhooks. All live paper-trading results—including early engineering defects and their production patches—are openly tracked in the repository reports.