---
service: DNS Doctor
slug: dns-doctor
category: dev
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

# DNS Doctor

## 概要

ドメインのDNSやメール認証の設定を点検するサービス向けのコネクタ。SPF・DKIM・DMARCの問題検出や、レコードの伝播状況の確認を行える設計になっている。

## 用途・向いている作業

- ドメインのSPF・DKIM・DMARC設定の点検
- DNSレコードと世界各地への伝播状況の確認
- 公開すべきDMARCレコードの提示やドメイン監視の登録
- 向いていない作業:DNSレコードの実際の変更作業は、ドメインを管理する側で行う必要がある。

## 認証方式

- 接続用のURLからサービス側で認証する方式。無料アカウントでも監視などの一部機能が使える設計になっている。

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
