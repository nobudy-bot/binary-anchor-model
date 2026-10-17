# バイナリー・アンカー・モデル (BAM) V2.0

[ [English](README.md) | **日本語** ]

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23074837.svg)](https://doi.org/10.5281/zenodo.23074837)
[![Jxiv DOI](https://img.shields.io/badge/Jxiv_DOI-10.51094%2Fjxiv.5746-007EC6.svg)](https://doi.org/10.51094/jxiv.5746)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

本リポジトリは、澤田法光による論文  
**『The Binary Anchor: Cognition, Symbolic Loops, and Systems Failure（バイナリー・アンカー：認知、記号ループ、およびシステム不全）』**  
の公式 Python シミュレーションおよび探索的解析スイートを収録しています。

- **Zenodo プレプリント (V2.0.1 英語版):** [DOI: 10.5281/zenodo.23074837](https://doi.org/10.5281/zenodo.23074837)
- **JST Jxiv プレプリント (日本語版):** [DOI: 10.51094/jxiv.5746](https://doi.org/10.51094/jxiv.5746)
- **ソフトウェア・アーカイブ (コード DOI):** [DOI: 10.5281/zenodo.22120816](https://doi.org/10.5281/zenodo.22120816)
- **コンセプト DOI (全バージョン共通):** [DOI: 10.5281/zenodo.21566423](https://doi.org/10.5281/zenodo.21566423)
- **ライセンス:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

> **方法論的注記とスコープ（免責事項）：** 本論文の理論的位置づけに従い、本リポジトリ内の数理定式化およびスクリプトは**形式的ヒューリスティック装置（概念的トイ・モデル）**および**探索的プロキシ（代理変数）の視覚化**として機能します。これらは還元主義的な臨床予測を主張するものではなく、バイナリー・アンカー・モデルにおける幾何学的な相転移、境界条件、および多層スケールにわたる構造力学を可視化するために設計されています。

---

## 🚀 実行方法

リポジトリをクローンし、最小限の依存パッケージをインストールします：

```bash
# 1. リポジトリのクローン
git clone [https://github.com/nobudy-bot/binary-anchor-model.git](https://github.com/nobudy-bot/binary-anchor-model.git)
cd binary-anchor-model

# 2. 依存パッケージのインストール
pip install -r requirements.txt
```

### 1. コア・シミュレーション実行オプション（論文 V1.0 & V2.0 ベースライン）:

- **オプション A: 微視的認知エンジン（V2.0 Core / 推奨）**  
  マスター方程式 $A_t = \mathrm{WTA}(V_t)$ の高解像度シミュレーションを実行します。**個人の脳内力学（扁桃体 vs 前頭前野）** に焦点を当てています（ゼロ依存・完全ヘッドレス対応）：
  ```bash
  python bam_engine.py
  ```

- **オプション B: 論文原本ベースラインスクリプト（V2.0）**  
  V2.0 プレプリント論文内の図表（Figure 4, 5）を生成したベースラインスクリプトです：
  ```bash
  python bam_simulator.py
  ```

- **オプション C: 巨視的社会動態シミュレーション（V1.0 Legacy）**  
  観測者間の相互作用・対話ループをシミュレートします。個人の微視的意思決定が、いかにして制度の化石化やシステム全体の臨界バーストを引き起こすかを可視化します（V1 論文 Figure 2 の再現）：
  ```bash
  python legacy_simulations/bam_v1_macro_dynamics.py
  ```

- **オプション D: インシリコ概念シミュレーション（身体的崩壊ダイナミクス）**  
  疑似データ分布を用いて、BAMのコア方程式（躊躇エネルギーと未処理備蓄負荷）の数学的挙動を評価し、身体的崩壊（Type 1 Burst）や相転移を概念化します。システムへの従属がいかにして構造的なストレス負債を駆動するかを示す、理論的なROC-AUC予測指標を生成します：
  ```bash
  python bam_Conceptual_Simulation.py
  ```

### 2. マルチスケール拡張・探索的解析スイート:

- **オプション E: 離散時間・力学系シミュレータ（硬化度 $\phi_t$ ＆ 代謝リーク項 $\gamma$）**  
  信念の硬化（$\phi_t$）、急性脱硬化（$\Delta_{\mathrm{break}}$）、自然代謝リーク（$\gamma$）、および制度への過剰適応を視覚化する外生的固定の境界条件デモ（$r_{\mathrm{force}} = 0.05$）を統合した動態シミュレーションです：
  ```bash
  python bam_dynamical_system_simulator.py
  ```

- **オプション F: 微視的生体反応トイ・モデル（皮膚電気活動 EDA プロキシ）**  
  BAMの躊躇エネルギー（$H_t$）が、指数移動平均（EMA）の生体遅延フィルタを介して交感神経反応（発汗・皮膚コンダクタンス）へ変換される過程を描くシナリオベースの概念モデルです：
  ```bash
  python bam_micro_biometrics.py
  ```

- **オプション G: ライフサイクル・加齢軌跡モデル（個体発達トイ・モデル）**  
  論文第9.4節（世代間構造非対称性）の数理イラストレーションです。0〜80歳までの硬化度（$\phi_t$）の推移と、若年期のType 2（突発的爆発）から高齢期のType 1/3（凍結・硬直的実行）への脆弱性シフトを可視化します：
  ```bash
  python bam_lifecycle_simulation.py
  ```

- **オプション H: 巨視的統計・探索的プロキシ解析（EVS/WVS データセット）**  
  公式Joint EVS/WVSデータセット（ルートディレクトリに `EVS_WVS_Joint_Csv_v5_0.csv` の配置が必要）を用い、未処理備蓄負荷プロキシ $I_t = (1-r_t)\vert{}\Delta_t\vert{}$ がもたらす主観的健康悪化（内向きの崩壊）とデモ参加率（外向きの行動）の「二重解離」を可視化する再現用スクリプトです：
  ```bash
  python bam_macro_wvs_analysis.py
  ```

### 生成される出力図表:
- **V2.0 コア出力:** `bam_simulation_vulnerable.png`, `bam_comparison_eta.png`（個人の認知崩壊および回復プロセスの動態 / 第8章に対応）
- **概念シミュレーション出力:** `bam_conceptual_insilico_results.png`（躊躇エネルギーの曲面図、身体的崩壊への相転移、ROC-AUC曲線、および主権的決断度によるリスク層別化を示す4分割診断プロット）
- **マルチスケール拡張出力:** `bam_dynamical_system_simulator.png`, `bam_micro_biometrics.png`, `bam_lifecycle_dynamics.png`, `bam_wvs_double_dissociation.png`
- **V1.0 出力:** `bam_v1_simulation.png`（V1論文 Figure 2 の再現：適応的収束、再帰的振動、臨界バーストの3分岐シナリオ）

---

## 🧠 多層アーキテクチャ（Multiscale Architecture）

**バイナリー・アンカー・モデル（BAM）** は、異なるスケール（個人の脳からマクロ社会まで）に現れる同一の構造的トラップを記述するフラクタルな理論フレームワークです：

| スケール | スクリプト / モジュール | 焦点 | 中核メカニズム |
| :--- | :--- | :--- | :--- |
| **微視的・生理学 (Physiology)** | `bam_micro_biometrics.py` | 自律神経覚醒（秒単位） | $H_t$ 葛藤スパイク ＆ EMA生体遅延フィルタ |
| **微視的・脳 (Brain)** | `bam_engine.py` / `bam_simulator.py` | 個人の意思決定・認知崩壊 | WTAマスター方程式 / 扁桃体-前頭前野の拮抗 |
| **個体・生涯発達 (Lifespan)** | `bam_dynamical_system_simulator.py` / `bam_lifecycle_simulation.py` | ライフスパンと状態遷移 | 硬化度（$\phi_t$）、代謝リーク（$\gamma$）、Burst Type 1–3 |
| **巨視的・社会 (Society)** | `bam_v1_macro_dynamics.py` / `bam_macro_wvs_analysis.py` | 制度の飽和・硬直化・社会統計 | 相互更新ループ、化石化した知識、二重解離（$I_t$） |

- **システムA（生物学的アンカー / Biological Anchor）:** 身体的生存、クオリア、ホメオスタシス維持（扁桃体・内受容感覚系）。
- **システムB（社会的アンカー / Social Anchor）:** 記号体系、言語、制度規範、AIによる効率化（前頭前野・大脳皮質系）。

---

## 🛠 マスター方程式 (V2.0)

バージョン2.0では、意思決定と行動生成の頂点原理としてマスター方程式を定式化しています：

$$A_t = \mathrm{WTA}(V_t) \in \{0, 1\}$$
$$V_t = r_t \cdot m_t + (1 - r_t) \cdot m_{\mathrm{sys}, t}$$
$$\mathrm{WTA}(V_t) = \theta(V_t - T_{\mathrm{E}})$$

### 主要な数理定式化:
- **確率論的拡張 (Soft-WTA):** $A_t \sim \mathrm{Bernoulli}(\sigma(V_t - T_{\mathrm{E}}))$
- **躊躇エネルギー ($H_t$) ＆ 蓄積負荷 ($I_t$):** 計算破綻（Burst）を引き起こす二重トリガー機構。
- **扁桃体感受性・可塑性 ($\eta_{A0}$) の神経生物学的同定:** $\eta_{\mathrm{A}}(t) = \eta_{A0} \cdot (1 - \phi_t)$
- **回復時間 ($T_{\mathrm{recovery}}$) ＆ 暴力履歴 ($h_t$) による閾値修正:** Type 1 Burst からの回復経路と過去の強化履歴による発火閾値の変動。

---

## 📖 引用（Citation）

本モデル、概念、またはシミュレーションコードを研究で利用される場合は、以下のように引用してください：

```bibtex
@article{sawada2026binary,
  author      = {Sawada, Norimitsu},
  title       = {The Binary Anchor: Cognition, Symbolic Loops, and Systems Failure},
  journal     = {Zenodo Preprint},
  year        = {2026},
  month       = {aug},
  version     = {2.0.1},
  doi         = {10.5281/zenodo.23074837},
  url         = {[https://doi.org/10.5281/zenodo.23074837](https://doi.org/10.5281/zenodo.23074837)}
}
```

```bibtex
@article{sawada2026binary_ja,
  author      = {澤田, 法光},
  title       = {バイナリー・アンカー・モデル（BAM）：認知・記号ループ・システム不全に関する統合的概念フレームワーク},
  journal     = {Jxiv プレプリント},
  year        = {2026},
  month       = {sep},
  doi         = {10.51094/jxiv.5746},
  url         = {[https://doi.org/10.51094/jxiv.5746](https://doi.org/10.51094/jxiv.5746)}
}
```

---

## ライセンス

本プロジェクトは [クリエイティブ・コモンズ 表示 4.0 国際 ライセンス (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.ja) の下で公開されています。
