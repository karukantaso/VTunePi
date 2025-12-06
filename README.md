# VTunePi

Raspberry Pi 5とHailo-8L搭載AI HATを使って、顔や姿勢の情報を取得し、PC側のVTuberアプリ（例: VSeeFace）へOSCで送信するためのトラッカーです。

## 概要

- Raspberry Pi 5上で、Hailoモジュールを用いて推論を行います。
- 顔検出・顔向きなどの情報を、OSCメッセージとして送信します。
- PC側のVTuberソフト（VSeeFaceなど）と、ネットワーク経由で連携できます。

## 動作環境

- Raspberry Pi 5（64bit OS）
- Hailo-8L アクセラレータボード
- Python 3.10以降
- PC側:Windows10/11と、VTuberアプリ（VSeeFaceなど）

## インストール

Raspberry Pi上で以下を実行します。

```
git clone https://github.com/karukantaso/VTunePi.git
cd VTunePi
./setup_env.sh # または ./install.sh
```

スクリプトの中身は、自分の環境に合わせて編集して使ってください。

## 使い方

```
cd VTunePi
python3 ultimate_vtuber_tracker.py
```

- 設定は `config.yaml`および、`resources/resources_config.yaml`を編集して調整します。
- PC側のVSeeFaceなどから、Raspberry PiのIPアドレスとOSCポートを指定して接続してください。
- 本スクリプトのデフォルトOSCポートは 39541 です。VSeeFace側でも同じポート番号を指定してください。
- 現在は試験的実装のため「JawOpen」のみ実装し、「顔をカメラに近づけると口を開く」挙動になっています。

## モデルと追加リソース

このリポジトリには、Hailo 向けの `.hef` モデルファイルや大容量の動画ファイルは含めていません。  
これらのファイルは別途用意し、Raspberry Pi 上の適切なディレクトリに配置してください（詳細は後日追記予定です）。

## ライセンス

ライセンスについては`LICENSE`ファイルを参照してください。