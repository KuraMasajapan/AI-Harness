# 外部 cron でペーパートレードの24時間検証を起動する

`main` にワークフローが反映されたら、[cron-job.org](https://cron-job.org/) の無料枠から
各4時間足確定の2分前に GitHub Actions を起動します。

1. GitHub で fine-grained personal access token を作成します。Resource owner は
   `KuraMasajapan`、Repository access は **Only select repositories** で
   `AI-Harness` のみ、Repository permissions は **Actions: Read and write** のみを追加します
   （GitHub が必須にする Metadata: Read はそのまま）。有効期限は検証に必要な最短期間にし、
   トークンは下記の認証ヘッダーだけに入力してください。
2. cron-job.org でジョブを作成し、以下を設定します。

   | 項目 | 設定値 |
   | --- | --- |
   | URL | `https://api.github.com/repos/KuraMasajapan/AI-Harness/actions/workflows/paper-validation-24h.yml/dispatches` |
   | Request method | `POST` |
   | Timezone | `UTC` |
   | Schedule | `58 3,7,11,15,19,23 * * *`（分: 58、時: 3・7・11・15・19・23、毎日） |

   **Headers**

   ```text
   Authorization: Bearer <YOUR_FINE_GRAINED_PAT>
   Accept: application/vnd.github+json
   X-GitHub-Api-Version: 2022-11-28
   Content-Type: application/json
   ```

   **Body**

   ```json
   {"ref":"main","inputs":{"run_id":"dryrun-20261221"}}
   ```

3. 応答は **HTTP 204 No Content** が正常です。これは起動受付であり、約定や検証の
   成功を示すものではありません。GitHub Actions の実行ログと
   `paper-validation-state` の `paper-validation/dryrun-20261221/summary.json` を確認してください。
   確定後5〜35秒の板取得窓は変わらないため、ランナー起動が遅い場合は見送りになります。
   同じ検証中は毎回同じ `run_id` を送り、`complete: true` になったら外部ジョブを停止し、
   トークンを失効させてください。
