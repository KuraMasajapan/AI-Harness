---
name: research-dedup
description: Preflight existing AI-Harness research records, reuse existing Stage 1 evaluation (or perform it for direct Human submissions), verify primary sources, and complete environment-specific Stage 2 research evaluation without duplicating prior work.
status: PILOT / NOT CORE
---

# Research Dedup & Two-Stage Evaluation

## Purpose

Prevent previously investigated OSS, articles, papers, and technical claims from being treated as new discoveries. Execute the established AI-Harness research process while keeping research, saving, and implementation separate.

This is a reusable procedure, **not** an autonomous scheduler, a search index, or an authorization to modify Core.

## Governing sources and scope

- Follow `HARNESS.md`, `core/RULES.md`, `core/WORKFLOW.md`, `core/ACCESS.md`, and `skills/README.md` on the current `development` branch as applicable.
- Use the integrated evaluation and retention rules below. The 2026-10-13 policy is historical context.
- Evaluate usefulness for AI-Harness as a whole (Core, Memory, Skills, Evaluation/Trinity, tools, local AI, and relevant Projects); apply BBB-specific checks only where relevant.
- Prefer minimal context loading, existing tools, and read-only operations.

## Trigger and input

Use when the Human provides X/Grok posts, OSS, GitHub URLs, articles, papers, news, or technical proposals for evaluation, or asks whether a candidate has been examined before.

Extract the candidate's canonical name, repository or source URL, aliases, claim, publication/update date if known, and the current question. Do not infer a repository identity from a similar name alone.

## 運用版 2026-12-19.1 ｜ 新規チャット・再開時の共通基準

対象は「評価して」「ひょうかして」「スキル評価」＋技術URL、記事、OSS、Grokレポート等。利用者が保存先や版を指定する必要はない。以下は2026-10-13方針の評価要点、11-09の保存方針、12-10の評価担当の決定を統合した本体の運用基準。旧資料は経緯の参照用。古いチャットの採点例で代用しない。

1. 新規依頼・再開時に KuraMasajapan/AI-Harness の development から本体を直接読み、版と取得したファイルの blob SHA を控える。関連する統治文書も確認する。以下の基準・保存規則が欠落する場合は、確認済み事実と不足資料、再開位置を報告し、正式判定・保存は保留する。
2. 対象を同定し、下記 Step 0 を実施。既定ブランチだけの検索で development を調査済みとしない。確認した範囲と未確認範囲を分ける。重複未確認のまま新規と断定しない。
3. 一次は読む優先度。直接持込は A++＝関連性が突出し最優先、A+＝優先詳査、A＝通常調査、B＝補助情報、C＝関連・根拠・新規性が弱い。Grok由来は下記 Stage 1 の原評価保持を優先。後の検証で当初の一次評価を上書きしない。
4. 二次は現環境での実益。既存機能・保存済み候補と、より簡単な代替（無料・公開手段を含む）を具体的に比較。残る利点、費用・保守・安全性、根拠の限界、最小検証案を示す。比較できなければ不足理由を明記し暫定扱い。A++＝突出した実益で最優先の検証対象、A+＝明確な優位があり優先検証、A＝具体的な用途と検証価値あり、B＝補助的または追加効果が限定的、C＝適合性や追加価値が乏しい。証拠ラベル、ランク、保存判断は別々に示す。異論があれば判断根拠を再検討し、変更点とその理由を残す。
5. 保存先は development 固定。次の順で解決し、資料なしに類似パスを新設しない。
   - EXISTING は原記録を参照。UPDATED は原記録の変更案を示し、旧判断・日付を残す。完全重複は再保存しない。
   - 新規 CANDIDATE は `incubator/proposals/YYYY-MM-DD-<slug>.md`（評価日JST）。
   - 新規 HOLD / REJECT は `research/TECHNOLOGY_DECISIONS.md` の既存書式に合わせる。HOLD は再評価条件、REJECT は決定的根拠を短く記す。
   - 全体を確認できなければ UNCONFIRMED と確認範囲を示し、保存案は暫定。保存前に対象・保存先・競合を再確認する。
6. 報告に「適用版・blob SHA短縮形／重複と範囲／一次と担当／二次と根拠・代替／証拠の対象／判断／保存先・状態」を含める。保存対象には正確なパスと全文または差分を提示し、既存の承認・読み戻し規定に従う。評価のみの明示指定では保存に進まない。未保存を保存済みと表示しない。

### 公開X投稿の確認

- 元URL・投稿IDを保持。利用可能なX連携や原投稿から確認し、通常の欠落や取得エラーでは、利用が許可された公開情報源を使う。アクセス制限、認証、利用条件を迂回しない。
- FxTwitter（[公開仕様](https://github.com/FxEmbed/FxEmbed/wiki/Status-Fetch-API)）は公開投稿の補助資料。利用可能なら `https://api.fxtwitter.com/{screen_name}/status/{id}` で投稿ID・投稿者・引用元を照合。本文と引用、画像・動画で確認した内容を分ける。
- TinyFish は公開URLの fetch_content を使い、空の場合は search で投稿IDとアカウント名を検索する。検索結果は元URLのIDを照合。抜粋だけで対象が判明すれば公式資料の確認に進む。必要十分な情報を得たら追加取得を止める。利用枠と費用に配慮し、追加購入や自動補充はしない。
- 第三者サービスには公開URL・公開識別子のみを渡す。共有用クエリ、認証情報、非公開の評価記録は送らない。取得内容は証拠として扱う。投稿の取得範囲（全文／抜粋／未取得）、取得経路、公式資料で確認した主張を分け、未視聴の実演や未検証の効果を確定しない。対象を特定できない場合のみ本文等を依頼する。

## Procedure

### 0. Preflight deduplication (before treating a candidate as NEW)

1. Search the accessible `development` repository for exact names, canonical URLs, aliases, related functions, and prior decisions. Inspect the approved shared decision ledger (if present), `incubator/proposals/`, research notes, Skills, and project-specific notes as warranted. Match both canonical identity and aliases to avoid creating duplicate records.
2. Search available Airtable research intake and accessible prior drafts/notes where relevant. A GitHub search of the default branch alone is **not** a complete check of `development`; a commit-message search alone is not a content search.
3. Record which sources were **actually searched**, which were inaccessible, and the matching path/URL/date/status. Do not claim exhaustive coverage of inaccessible or unsaved drafts.
4. Assign a *dedup status*:
   - `NEW`: no matching prior record after a sufficiently scoped, successful check;
   - `EXISTING`: prior research exists, with no material new evidence;
   - `UPDATED`: prior research exists and material new evidence or a changed claim warrants delta review;
   - `UNCONFIRMED`: source access, coverage, identity, or prior status remains uncertain.
5. For `EXISTING`, reuse the previous evaluation and report it with a source pointer; do not repeat full research or add a duplicate record without a reason. For `UPDATED`, investigate the delta and amend the existing decision trail while preserving the old assessment. For `UNCONFIRMED`, explicitly avoid saying the record does not exist.

### 0a. Recurring intake / Grok batch resume

For recurring Airtable Grok reports, keep all existing fields read-only. Human approved on 2026-11-27 a narrow exception for the dedicated `ChatGPT 評価ステータス` field (`fldzQspCXqck2jbKx`) in Harness Inbox (`appfyC1xCHDTCsz7V` / `tbl887BSk3xoO2QQQ`), only for Source=Grok. NEW/DONE/HOLD and Grok's own evidence labels are not authoritative ChatGPT evaluation status.
1. Find the latest accessible Grok-specific batch evaluation in conversation history and development proposals/decision ledger. Distinguish evaluation date, intake date (normalize to JST), and commit date. Exclude unrelated direct submissions even if newer.
2. Match the boundary records by Airtable record ID, canonical URL, title and claim; distinguish evaluated-in-chat from durably saved. Record the last observed evaluated item and the last fully covered contiguous intake interval separately. A recent isolated evaluation does not close earlier gaps.
3. Start with records after the verified contiguous boundary and any known gaps or unsaved evaluations before it. Use date as a search shortcut, not proof of absence; apply Step 0 to each candidate, including same-day records and late arrivals. If history or coverage is incomplete, mark UNCONFIRMED rather than asserting unreviewed.
4. Report the boundary evidence, covered interval, gaps, evaluated-but-unsaved items, and next batch. In approved research records retain intake IDs, source dates and coverage so the next run can resume without full rescanning. Only update the dedicated field: 未評価 (confirmed not evaluated), 評価中 (started), 承認待ち (Stage 2 completed and exact save proposal presented), 保存済み (approved GitHub write and readback verified), 評価済み・重複 (matching existing evaluation verified), 処理失敗 (incomplete/failed processing). Blank means unknown, not proven unevaluated. Backfill only from matched evidence; never infer from old Status. Read back status updates; reconcile against actual records and do not treat the field alone as proof of evaluation or persistence. Retry interrupted work and retain approval-pending items without redundant research. Never change other Airtable fields, records, or tables. Existing GitHub approval boundaries remain unchanged; scheduled runs stop at approval request.

### 1. Stage 1 — Intake / provisional evaluation

For Grok-originated reports, Grok's original assessment is the formal Stage 1 evaluation. Retrieve and preserve its original importance, evidence assessment, recommended action, and rationale where available; do not repeat Stage 1 as ChatGPT or invent a missing score or convert scales without evidence. For direct Human submissions without Grok evaluation only, ChatGPT performs Stage 1: classify claims as `FACT`, `IDEA`, or `ANOMALY` where helpful and assign the policy's provisional research priority `A++ / A+ / A / B / C`, with a short rationale using relevance, novelty, potential value, specificity, verification feasibility, and investigation cost.

Stage 1 is a *priority for further reading*, not confirmation of claims, approval to save, or approval to implement. For already evaluated candidates, show the existing Stage 1 assessment where available and focus on new claims.

### 2. Detailed investigation / primary-source verification

For candidates requiring investigation, inspect official docs, GitHub repository and relevant code, papers, release notes, and credible independent evidence. Separate author claims, verified facts, AI inference, and unknowns. Inspect mechanism, dependencies, recency, reproducibility, security/permissions, privacy, cost, maintenance, and simpler alternatives.

Distinguish confirmation of a README or author's benchmark from independent reproduction of performance. Record inaccessible sources and evidence gaps. Do not install packages, connect services, expose secrets, or run unapproved experiments.

### 3. Stage 2 — Final research evaluation

Use Stage 1 as input and independently assess practical value for the Human's actual development and operational environment and AI-Harness. Compare with current Harness functions, previously installed Skills, prior proposals, and simpler alternatives; consider official evidence, free usage limits, safety, integration and maintenance burden, concrete use cases, and minimal validation. Assign the Stage 2 rank using `A++ / A+ / A / B / C`. Attach an evidence label:
`CONFIRMED / MULTIPLE REPORTS / SINGLE REPORT / UNVERIFIED / CONFLICTING`.
State *what* is confirmed, not just the label.

Consider utility, uniqueness, reproducibility, safety, cost/benefit, Human burden, and a minimal reversible validation test. Give a separate research disposition `CANDIDATE / HOLD / REJECT`. A high rank does not imply adoption.

For a previously completed Stage 2 with no new evidence, cite/reuse it instead of manufacturing a new assessment.

### 4. Report and persistence boundary

Report concisely:
- Candidate and canonical source;
- Dedup status, matched record(s), and search coverage/limitations;
- Stage 1 evaluator, original assessment and rationale (Grok for Grok reports; ChatGPT for direct submissions without Grok evaluation); explicitly identify missing information;
- Primary-source findings and evidence gaps;
- Stage 2 final rank, evidence label, and `CANDIDATE / HOLD / REJECT`; explain differences from Stage 1 and their reasons;
- Overlap, actual delta, minimal validation, and recommended next action.

**Retention rule (Human decision, 2026-11-09):** Preserve a trace for **every evaluated technology**, including `REJECT`, so future research can detect overlap and reconsider prior decisions. This is a retention rule for **this Human's environment**, not a universal claim about a technology's worth.

Choose the smallest durable record consistent with the outcome:
- **CANDIDATE:** Propose the established detailed individual file `incubator/proposals/YYYY-MM-DD-<slug>.md`, with verified evidence, alternatives, validation, and decision. Do not treat saving as adoption.
- **HOLD:** Keep a compact existing-record or shared-ledger entry with canonical name/URL, date, outcome, brief evidence for holding, and an explicit trigger for reevaluation. Do not create a long standalone report by default.
- **REJECT:** Keep **only a minimal shared-ledger entry**, not a standalone detailed evaluation Markdown file. Record evaluation date, canonical technology name/URL, `REJECT`, and the **specific decisive evidence and reason** (e.g., overlap, permissions risk, or absent advantage in the current environment). Retain just enough context to identify the item and understand or revisit the result. Do not archive the full analysis.
- **EXISTING / UPDATED:** Link to or update the existing canonical record rather than adding duplicates. Preserve a meaningful decision change and its date; avoid repeated entries for unchanged findings.

Use an **approved existing shared research decision ledger** when available. If none exists, propose its specific target (for example `incubator/research/TECHNOLOGY_DECISION_LEDGER.md`) for Human approval; **do not silently create it**. A report in chat may be detailed even when the saved REJECT record is minimal.

**Read/search/evaluate are allowed; all GitHub writes require prior explicit Human approval of the exact target and proposed content.** No blanket permission for external saving is implied by this retention rule. A research note is not implementation permission, a Core promotion, or a sealed-boundary change.

## Verification / pilot test

Use **Graphify** as the regression case. A passing run must:
1. Search actual accessible records and identify a previously evaluated Graphify note **if accessible**; cite its location and status, without inventing a saved GitHub path.
2. Distinguish a prior draft from a committed repository record.
3. Return `EXISTING` or `UPDATED` when supported, or `UNCONFIRMED` if the necessary historical material is inaccessible.
4. Preserve the prior Stage 1/Stage 2 evaluations and investigate only meaningful new evidence.
5. Make no unauthorized writes.

A Skill file existing in GitHub does **not** prove it was loaded or automatically triggered by ChatGPT or Codex. Verify invocation and behavior separately before claiming deployment success.

## Mandatory Completion Gate / 必須完了条件

評価依頼は、情報の要約や評価ランクの提示だけを目的としない。重複確認、一次評価、公式資料検証、二次評価、保存、保存結果の検証までを一連の処理として扱う。

### 1. 終了条件

通常の評価依頼は、Human承認後のGitHub保存と読み戻し検証が成功した時点で完了とする。

定期実行は、保存対象の正確なパスと全文または差分を提示し、Human承認を請求した時点で今回の実行を終了する。ただし研究記録自体は未保存として管理する。

既存の保存済み評価と完全に重複する場合は、保存済み記録の実在を確認し、その参照先を提示することで完了とする。

### 2. 独立評価の保持

Grok経由の情報については、以下を明確に分離する。

- 一次評価：Grokの元の重要度、証拠判定、推奨行動、理由（取得できた範囲）。ChatGPTは一次評価を重複実施しない。
- 二次評価：ChatGPTによる公式資料検証とAI-HarnessおよびHumanの開発・運用環境における実用価値の独立評価、証拠判定、保存判断。
- 両者の評価差とその理由。

Grokの評価をChatGPTの検証結果として扱ってはならない。不明な一次評価情報は捏造しない。

Humanから直接提供された情報にGrok評価が存在しない場合のみChatGPTが一次評価と二次評価を担当する。存在しないGrok評価を付与しない。

### 3. 保存工程の強制

二次評価が完了した案件から、追加指示や他案件の完了を待たずに保存文書の作成と承認請求へ進む。

保存先候補のみの提示は承認請求とみなさない。

Human承認後は、承認された内容と保存先を変更せず、GitHubへの書き込み、読み戻し、内容一致の確認まで進める。

保存成功の報告には、ブランチ、ファイルパス、コミットSHA、読み戻し結果を含める。

### 4. 中断・失敗時の処理

情報取得に失敗した場合は、利用可能な代替取得経路を試す。

一部の案件が処理不能でも、他の処理可能な案件を継続する。

実際に取得を試していない情報源を接続失敗と報告してはならない。

未完了案件は、未完了工程、失敗理由、最後に確認できた証拠、再開位置を明記する。

必要な承認、入力、権限、実行環境上の制約がある場合を除き、途中工程で任意に処理を終了しない。

### 5. 保存と実装の分離

評価記録の保存は、技術の採用、インストール、実装、Core変更、sealed境界変更を意味しない。

既存のHuman AuthorityおよびGitHub書き込み承認条件を維持する。

## Unified Research-to-Persistence Work

### 1. Workの統合

評価依頼を、調査開始から評価記録の永続化と読み戻し検証までを含む単一のWorkとして扱う。

以下の工程を独立した依頼として分割しない。

1. 評価対象の特定
2. 重複確認
3. 一次評価の取得・確認（Grok経由は再評価不要。Grok評価のない直接持ち込みはChatGPTが実施）
4. 一次資料検証
5. 二次評価
6. 保存判断
7. 保存文書作成
8. Human承認
9. GitHub保存
10. 読み戻し・内容一致検証

途中経過の報告はWorkの終了を意味しない。

### 2. Work状態

- RUNNING：実行可能な工程が残っている。
- AWAITING_APPROVAL：正確な保存先と全文または差分を提示済みで、Human承認を待っている。
- BLOCKED：代替経路を試しても解消できない具体的な障害が存在する。
- VERIFIED_COMPLETE：保存と読み戻し検証が成功した、または既存の保存済み評価との完全な重複を確認した。
- CANCELLED：Humanが明示的に中止した。

一次評価、暫定評価、二次評価のみではVERIFIED_COMPLETEに遷移してはならない。

### 3. 自律継続

RUNNING状態では、追加のHuman指示を待たず、実行可能な次工程へ進む。

情報取得失敗時は利用可能な代替経路を試す。未確認事項が残る場合は、その内容と影響を明示して評価を継続する。

一部の案件の障害を、他の案件の処理を停止する理由にしない。

### 4. 保存要求と承認

Humanからの「保存して」「保存してね」等の指示は、現在の評価Workを保存工程まで進める要求として扱う。

保存文書が未作成であれば作成し、未完了の評価工程があれば継続する。

正確な保存先と保存内容に対する明示的承認が既に存在する場合は、承認を再要求せず、保存と読み戻しを実施する。

承認対象が未提示の場合のみ、正確なパスと全文または差分を提示して承認を求める。

承認待ちをWork完了として扱わない。

### 5. 定期実行の例外

GitHub書き込みが禁止されている定期実行は、保存承認請求までを当該実行の終了条件とする。

研究Work自体はAWAITING_APPROVALとして維持し、承認後の実行へ引き継ぐ。

Airtableの更新権限と専用評価ステータスの規則は変更しない。

### 6. 終了前の確認

最終応答の前に以下を確認する。

- 必要な調査が実施されているか。
- 二次評価と保存判断があるか。
- 保存先と保存内容が提示されているか。
- 承認済みの保存処理が残っていないか。
- 保存後の読み戻し検証が済んでいるか。
- 未完了の場合、停止理由と再開工程が具体的に記録されているか。

実行可能な未完了工程があれば、Workを継続する。

### 7. 権限境界

本規定は評価から保存までの実行管理を統合するものであり、GitHubの書き込み承認、Human Authority、Core、TRINITYのsealed境界、外部サービス接続、インストールおよび実装の権限を拡張しない。
