---
service: Link by Stripe
slug: stripe-link
category: commerce
access_route: [built-in]
status: unverified
verification_level: L0
last_verified: 
next_review_due: 
auth_type: other
connection_state: not-tested
tested_operations: []
source_docs: [https://stripe.com/gb/legal/onelink]
---

# Link by Stripe

## 概要

買い物時の支払いに使う消費者向けウォレットとの連携である。承認された購入に対して一時的なカードが使われ、店舗側に実際のカード情報が渡らない仕組みとされる。

## 用途・向いている作業

- 対応するチェックアウトでの支払い
- 保存済み支払い方法や配送先の確認
- 支出上限の確認
- 向いていない作業: 自社の売上管理には向いていない（別の決済管理連携の担当）。

## 認証方式

- ウォレット専用の接続手続きで支払い方法を登録する方式であり、カード情報は専用ページでのみ扱う。チャットでカード情報を送っても登録されない。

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

- 出典: https://stripe.com/gb/legal/onelink
- 2026-12-06: 初版作成（紹介ページ）
