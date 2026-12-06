---
service: Apple Health
slug: apple-healthkit
category: health
access_route: [built-in]
status: partially-verified
verification_level: L1
last_verified: 2026-12-06
next_review_due: 2027-01-05
auth_type: other
connection_state: connected
tested_operations: []
source_docs: []
---

# Apple Health

## 概要

iPhone と同期された Apple Health のデータを読み取るためのコネクタ。歩数や睡眠、ワークアウトなど、健康関連の記録や生データの確認が想定されている。他のアプリやウェアラブルから Apple Health に共有された記録も含まれることがある。

## 用途・向いている作業

- 期間を指定して健康指標の推移を確認する
- 睡眠やワークアウトの記録を参照する
- 同期されているカテゴリや期間を確認する
- 向いていない作業: Android 端末の健康データの取得（そちらは別の仕組みが対象）

## 認証方式

- サービスへのログインではなく、iPhone 側で健康データの同期を許可する方式。削除操作には都度の承認が必要とされている。

## 接続状態

接続状態の表示のみ確認。個別操作は未検証

## 実働確認日

接続状態の表示のみ確認。個別操作は未検証（最終確認日: 2026-12-06）

## できること（実測済み）

接続状態の表示のみ確認。個別操作は未検証

## できなかったこと・制限

接続状態の表示のみ確認。個別操作は未検証

## ハマりどころ

接続状態の表示のみ確認。個別操作は未検証

## 運用メモ

接続状態の表示のみ確認。個別操作は未検証

## 出典と変更履歴

- 出典: コネクタ文書内に公開URLの記載なし
- 2026-12-06: 初版作成（紹介ページ）
