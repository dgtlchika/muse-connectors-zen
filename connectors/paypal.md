---
service: PayPal
slug: paypal
category: commerce
access_route: [built-in]
status: unverified
verification_level: L0
last_verified: 
next_review_due: 
auth_type: oauth
connection_state: not-tested
tested_operations: []
source_docs: []
---

# PayPal

## 概要

決済サービスのアカウント接続状態を確認し、連携中のアカウント情報を読み取るための接続。ウォレット系の連携として設定画面から接続する。

## 用途・向いている作業

- 接続状態を確認し、必要に応じて再接続の判断をする
- 連携中のアカウントの登録情報（名前や住所など）を確認する
- 向いていない作業:送金や支払いの実行そのものは、この紹介の範囲では確認していない

## 認証方式

- 設定画面のウォレット項目から、認可リンクを使ってサインインして接続する方式。再接続する場合は一度切断してから接続し直す。

## 接続状態

未検証

## 実働確認日

未検証

## できること（実測済み）

未検証

## できなかったこと・制限

未検証

## ハマりどころ

未検証

## 運用メモ

未検証

## 出典と変更履歴

- 出典: コネクタ文書内に公式ドキュメント等の公開URLの記載なし
- 2026-12-06: 初版作成（紹介ページ）
