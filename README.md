# bag_time_left

ロボットのカメラやセンサーのデータを rosbag に記録するとき、保存先にあと何秒分の空きがあるかを推定する ROS 2 パッケージです。記録前に予定時間を確保できるか確認したり、実験中に別のノードで残り時間を監視したりできます。

ノードは保存先のファイルシステムの空き容量を毎秒取得します。記録速度には利用者が指定した一定値を使います。録画の開始・停止やファイルの削除は行いません。

## 動作環境

Ubuntu 24.04、ROS 2 Jazzy、Python 3.12 を想定しています。ROS 2 のセットアップ済み環境で、以下を実行してください。WSLではUbuntuのターミナルを使用します。

## インストール

```bash
source /opt/ros/jazzy/setup.bash
sudo apt update
sudo apt install -y git python3-colcon-common-extensions python3-pytest ros-jazzy-std-msgs ros-jazzy-ros2run ros-jazzy-rclpy ros-jazzy-ros2topic
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/s25c1046ea-star/bag_time_left.git
cd ~/ros2_ws
colcon build --packages-select bag_time_left
source install/setup.bash
```

ZIPから使う場合は、git clone の代わりに、展開したパッケージを ~/ros2_ws/src/bag_time_left に置きます。直下に package.xml があることを確認してください。

## 使い方

### ターミナル1で推定を開始

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run bag_time_left estimate --ros-args -p path:="$HOME" -p rate_mib_s:=10 -p reserve_gib:=1
```

### ターミナル2で結果を受信

```bash
source /opt/ros/jazzy/setup.bash
ros2 topic echo /bag_time_left/seconds
```

出力例

```yaml
data: 512
---
```

空き容量が6 GiBで、1 GiBを残し、毎秒10 MiBずつ記録する場合、(6 − 1) × 1024 ÷ 10 = 512 秒（8分32秒）です。端数は切り捨てます。終了するときは各ターミナルで Ctrl+C を押してください。

## 入出力

ノード名は `bag_time_left` です。トピック `/bag_time_left/seconds` に `std_msgs/msg/Int64` 型で毎秒1回送信します。

| data | 意味 |
| --- | --- |
| 1以上 | 記録可能な秒数の目安 |
| 0 | 余裕を残すと1秒分も記録できない |
| -1 | 保存先が存在しないなどの理由で容量を取得できない。次の周期で再試行する |

### 起動時のパラメーター

| 名前 | 型 | 既定値 | 指定方法 |
| --- | --- | --- | --- |
| path | 文字列 | . | 実際の記録先と同じファイルシステムにある既存のディレクトリ。既定は起動時の作業ディレクトリ |
| rate_mib_s | 整数 | 10 | 1以上。想定する記録速度（MiB/秒） |
| reserve_gib | 整数 | 1 | 0以上。残しておく空き容量（GiB） |

速度は、短時間の試し録りで増えた容量を秒数で割り、余裕を持って切り上げて設定してください。実際の書き込み速度や他のアプリの使用量で結果は変わります。空き容量が変わらない間は推定秒数も変わりません。WSLの仮想ディスクではWindows側の空き容量も確認してください。

## テスト

ビルド後、ワークスペースで実行します。

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
source install/setup.bash
python3 -m pytest -v src/bag_time_left/test
```

計算の境界値、不正な設定、保存先の読み取りを確認します。通信テストでは一時ディレクトリに対して大きな予約容量を指定し、実際に起動したノードから0秒のメッセージを2回受信できるか確認します。GitHub Actionsでもプッシュ時とプルリクエスト時にビルドとテストを実行します。

## 著作権とライセンス

Copyright (c) 2026 合志壮良

[MIT License](LICENSE) のもとで配布します。
