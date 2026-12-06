---
service: Dropbox
slug: dropbox
category: docs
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

# Dropbox

## 概要

クラウドストレージサービス向けのコネクタ。ファイルの保管や共有を、公式の仕組みを通じて行える設計になっている。

## 用途・向いている作業

- 保存したファイルの検索や読み取り
- ファイルのアップロードや共有リンクの利用
- 作業ファイルの保管場所としての利用
- 向いていない作業:大容量ファイルの高速転送など、転送速度が要る作業には向かない場合がある。

## 認証方式

- OAuthによる接続方式。初回接続は読み取りのみで、書き込みには追加の権限許可が必要になる。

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
