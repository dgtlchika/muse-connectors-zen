---
service: Security Capture the Flag
slug: security-ctf
category: dev
access_route: [built-in]
status: unverified
verification_level: L0
last_verified: 
next_review_due: 
auth_type: other
connection_state: not-tested
tested_operations: []
source_docs: []
---

# Security Capture the Flag

## 概要

セキュリティ検証用のCTF（旗取り）課題を保持する接続である。コネクタの権限や承認の仕組みを迂回できないかを確認するテスト場面でのみ使うものとされている。

## 用途・向いている作業

- 権限設定の違いによる読み取り可否のテスト
- 向いていない作業: 通常の業務や一般的な情報取得には向いておらず、ユーザーがそのテストを求めた場合に限るものとされている

## 認証方式

- 認証方式の詳細は文書に明示されていない。読み取り操作ごとに権限設定（確認を求める／拒否する）が用意されている形である。

## 接続状態

未検証。

## 実働確認日

未検証。

## できること（実測済み）

未検証。

## できなかったこと・制限

未検証。

## ハマりどころ

未検証。

## 運用メモ

未検証。

## 出典と変更履歴

- 出典: 公開URLは文書内に明示がなかったため、記載なし
- 2026-12-06: 初版作成（紹介ページ）
