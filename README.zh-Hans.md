# My T

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md)

<p align="center">
  <img src="docs/images/my-t-logo.png" width="112" alt="My T App 图标">
</p>

**My T 是用于查看和理解用户自建 TeslaMate 数据的独立 iPhone 客户端。**

[前往 App Store 下载 My T](https://apps.apple.com/app/id6780299502) ·
[部署指南](docs/SETUP.zh-Hans.md) ·
[技术支持](SUPPORT.zh-Hans.md) ·
[隐私说明](PRIVACY.zh-Hans.md)

> **公开版本：** 实际可下载版本始终以
> [Apple App Store 产品页](https://apps.apple.com/app/id6780299502)为准。
> 版本徽章与[自动生成的公开版本记录](docs/app-store-release.json)会从 Apple
> 公开查询接口同步。下方带日期的记录只说明当天核对的版本，不预测非公开审核状态。Companion 按能力协商兼容，请使用
> [My T Companion 最新稳定版](https://github.com/MatchHar/My-T-Companion/releases/latest)，
> 用于增强停车历史、真实轨迹，以及安全配对后的可选实时活动与软件通知。详情请看
> [功能可用性说明](docs/FEATURE_AVAILABILITY.md)。

<!-- public-release:current -->
**My T 8.19** · [App Store 上架](https://apps.apple.com/ca/app/my-t-data/id6780299502) · 2026 年 12 月 28 日（UTC）

**8.19 更新摘要**

在概览电量环、锁屏和灵动岛上，通过动画查看充电进度。修改单次充电电价后，日历和收藏地点的费用会同步更新。[查看 8.19 的全部更新](docs/FEATURE_AVAILABILITY.md#简体中文)。

[![Companion 最新版本](https://img.shields.io/github/v/release/MatchHar/My-T-Companion?display_name=tag&sort=semver)](https://github.com/MatchHar/My-T-Companion/releases/latest)
[![App Store 版本](https://img.shields.io/itunes/v/6780299502?label=App%20Store)](https://apps.apple.com/app/id6780299502)
[![HostBox App Store 版本](https://img.shields.io/itunes/v/6798103086?label=HostBox%20App%20Store)](https://apps.apple.com/app/id6798103086)

需要服务器后端？可**[从 App Store 下载 HostBox](https://apps.apple.com/app/id6798103086)**，直接在 iPhone 部署 My T Server；也可查看 [HostBox 产品说明与上线视频](https://my-tesla.app/hostbox/)。

本仓库只包含公开的产品介绍、部署文档和支持资料，**不包含 My T App
源代码**。

## My T 以 TeslaMate 为核心

[TeslaMate](https://github.com/teslamate-org/teslamate) 是 My T 自建服务
体验的基础。它运行在用户自己的服务器上，负责连接车辆、记录车辆状态、行程、
充电、位置和能耗数据，并将历史保存在用户自己的 PostgreSQL 数据库。

My T 把 TeslaMate 保存的这些数据整理成适合 iPhone 使用的概览、可搜索行程、
充电分析、每日时间线、地图和路线回放。My T 不会替代 TeslaMate，不会另行连接
用户的 Tesla 账号，也不会把 TeslaMate 车辆历史转移到 My T 运营的云端。

四个组件分工不同：

| 组件 | 作用 |
| --- | --- |
| [TeslaMate](https://github.com/teslamate-org/teslamate) | 使用自建连接时的主要数据采集器和数据依据 |
| [TeslaMateAPI](https://github.com/tobiasehlert/teslamateapi) | 将普通 TeslaMate 数据以 JSON 提供给 My T 的连接层 |
| [My T 增强服务](https://github.com/MatchHar/My-T-Companion) | 选装的只读扩展：长期停车、真实行驶轨迹、充电/导航实时活动及车辆软件通知 |
| [HostBox](https://apps.apple.com/app/id6798103086) | App Store 上的 iPhone 部署 App：在用户自己的 VPS 安装与维护 My T Server 栈 |

新用户可使用 [HostBox](https://my-tesla.app/hostbox/) 引导部署 VPS，或按照
[TeslaMate 官方文档](https://docs.teslamate.org/)自行部署并验证，再连接 My T，
最后按需安装尚未包含的 My T 增强服务。

## My T 可以做什么

- 查看电量、续航、总里程、锁车状态、胎压、位置、软件更新，以及数据源提供的车门和四扇车窗状态。
- 将行程和停车整理为按日期分组的历史与综合时间线，并显示单次行程效率和更多遥测数据。
- 驾驶统计提供里程趋势、温度、常用目的地与工作日对比，并可沿道路动态回放行程。
- 查看充电电量、费用、实时充电遥测、续航增加速度，以及仅根据符合条件的数据计算的电池健康趋势。
- 数据服务支持时，提供寻车地图、真实行驶数据、目的地进度、预计到达时间与到达信息。
- 可选择在车辆锁好且车内无人时显示通知。每台 iPhone 独立选择通知声音；导入的音频与文件名只保存在该手机，不会发送给 Companion 或推送中继。
- 支持多个自建 TeslaMate 连接和多辆车。
- 也可将 Tessie 作为另一种独立数据源。
- 连接凭证保存在 iOS Keychain。

### 同行

同行模式在同一张地图显示两车的位置、已报告速度，以及从所选车辆前往另一辆车
的**导航道路距离**。可切换两车全览、以我为主和查看对方，选择正北向上或按车辆
行驶方向显示；有可用导航数据时显示预计到达信息。前往移动车辆最近观测位置的
路线只是估计，不代表保证多久能追上对方。

同一服务器的两车沿用已有授权连接；不同服务器、不同 Tesla 账号的朋友，可通过
**朋友同行**发送临时邀请，并由双方车主分别确认共享。双方服务器都需要启用功能
和独立的安全共享入口。通知配对成功不等于朋友同行已经启用。
[共享范围、部署要求与限制](docs/TOGETHER.md)。

<p><img src="docs/images/zh-Hans/11-together-preview.png" width="300" alt="6.01 同行：两辆演示车与导航道路距离显示在同一地图"></p>

此 6.01 产品图片使用演示车辆和位置。

<details>
<summary>同行首发视频与公告 · 2026 年 9 月 11 日</summary>

> My T 6.01 已公开上架。

<p><a href="https://www.my-tesla.app/zh-hans/#my-t-video"><img src="https://www.my-tesla.app/assets/promo/myt-6.01-zh-hans.jpg" width="220" alt="My T 6.01 宣传视频"></a></p>

[观看 My T 6.01 宣传视频](https://www.my-tesla.app/zh-hans/#my-t-video)。

</details>

### 长期停车：逐个动作查看

安装可选的 My T 增强服务后，停车监控可以持续保存 iPhone 挂起期间无法连续
采集的真实观测：

- 按时间顺序显示在线、离线、休眠、唤醒与充电状态；
- 在 TeslaMate 确实报告时，显示每个边界的电量百分比和额定续航；
- 插枪、拔枪、开始充电与停止充电；
- 锁车、解锁、车门、车窗、前后备厢及充电口变化；
- 哨兵、空调、预热与电池加热变化。

安装或重启后的第一个 MQTT 保留值只建立基线，不会生成假事件。缺少电量、
续航或动作数据时保持缺失，不估算。停车事件默认长期保存，并有容量上限防止
无限增长。未安装增强服务时，普通停车、行程与充电历史仍可正常使用。

## My T 如何配合 TeslaMate

```text
车辆 → TeslaMate → PostgreSQL
                       │
                       ├─ TeslaMateAPI → My T
                       │
                       └─ My T 增强服务（选装、只读）→ My T
```

普通车辆、行程、充电和统计数据通过
[TeslaMateAPI](https://github.com/tobiasehlert/teslamateapi) 读取。My T
可能选择性访问 TeslaMate 网页接口以显示服务器版本；普通车辆数据不依赖网页
接口。

[My T Companion 最新稳定版](https://github.com/MatchHar/My-T-Companion/releases/latest)
是推荐的服务器版本；此永久链接和上方徽章会自动指向 GitHub 当前正式版。它是选装服务器组件，用于真实的长期停车休眠/唤醒历史、状态边界的电量与额定
续航观测、已保留的插枪/充电/安防/开闭/空调等 MQTT 事件、可靠的正在行驶
轨迹、带真实起点／目的地变更／行程时间的导航会话历史，以及在完成安全配对
后、App 未打开时的可选充电/导航锁屏实时活动与软件通知。未安装时，My T
基础功能继续正常使用。Companion 也会链接回本仓库的 App 可用性与部署说明，
两个公开仓库共同说明同一条兼容使用路径。

## 界面预览

<p>
  <img src="docs/images/zh-Hans/01-overview-san-francisco.png" width="9%" alt="带演示位置的车辆概览">
  <img src="docs/images/zh-Hans/02-drives.png" width="9%" alt="按日期分组的行驶记录">
  <img src="docs/images/zh-Hans/03-charge-detail.png" width="9%" alt="充电详情与遥测数据">
  <img src="docs/images/zh-Hans/04-vehicle-safety.png" width="9%" alt="车门、车窗与车辆安全状态">
  <img src="docs/images/zh-Hans/05-drive-stats.png" width="9%" alt="驾驶统计仪表盘">
  <img src="docs/images/zh-Hans/06-drive-replay.png" width="9%" alt="沿道路的行程回放">
  <img src="docs/images/zh-Hans/07-battery-health.png" width="9%" alt="电池健康趋势">
  <img src="docs/images/zh-Hans/08-parking-detail.png" width="9%" alt="停车活动详情">
  <img src="docs/images/zh-Hans/09-navigation-map.png" width="9%" alt="目的地导航地图">
  <img src="docs/images/zh-Hans/10-connections.png" width="9%" alt="私有连接管理">
</p>

截图使用演示数据，不包含真实用户的位置、VIN、服务器地址或凭证。

公开版与预发布功能边界请看[功能可用性说明](docs/FEATURE_AVAILABILITY.md)；3.32 文案仅作为历史版本记录保留。

## 使用条件

- iOS 18 或更高版本的 iPhone。
- 已正常运行的自建 TeslaMate 与兼容的 TeslaMateAPI，或受支持的 Tessie 连接。
- iPhone 能通过可信局域网、VPN/Tailscale，或带认证的 HTTPS 安全访问 API。

My T 当前已验证 TeslaMateAPI `1.25.0`。上游项目升级后兼容性可能变化，修改
服务器版本前请查看带日期的[兼容性说明](docs/COMPATIBILITY.zh-Hans.md)。

## 开始使用

1. 按照 [TeslaMate 官方文档](https://docs.teslamate.org/docs/installation/docker/)
   部署并确认 TeslaMate 正常采集数据。
2. 安装并保护
   [TeslaMateAPI](https://github.com/tobiasehlert/teslamateapi)。
3. 在 My T 中打开“设置 → 管理连接 → TeslaMate 服务器”。
4. 填写 API 根地址和相应认证方式。
5. 执行“测试连接”并选择车辆。
6. 普通连接成功后，再按需要选装 My T 增强服务。

切勿把 TeslaMate、PostgreSQL、MQTT、Grafana 或无认证 API 直接暴露到公网。
请阅读[完整部署指南](docs/SETUP.zh-Hans.md)。

## 隐私

My T 不运营车辆历史数据库。车辆数据仍保存在用户选择的自建服务器或服务商，
App 直接从已配置的数据源读取。只有用户主动启用的软件通知或实时活动会使用
推送中继，并且只发送完成通知投递所需的最少数据；详见
[PRIVACY.zh-Hans.md](PRIVACY.zh-Hans.md)。

## 独立项目声明

My T 是独立第三方应用，与 Tesla, Inc.、TeslaMate 项目及 TeslaMateAPI 项目
不存在隶属、认可或官方支持关系。相关名称及商标归各自权利人所有。

## 公开仓库安全规则

- App 源代码、签名材料、内部构建文件和私人基础设施不会公开。
- 请勿在 Issue 中提交 API Token、密码、Cloudflare Secret、VIN、坐标、
  `.env`、原始日志或数据库导出。
- 安全问题请按照 [SECURITY.zh-Hans.md](SECURITY.zh-Hans.md) 私下报告。
- 文档贡献请遵循 [CONTRIBUTING.md](CONTRIBUTING.md)。

Copyright © 2026 My T。文档与产品素材使用条款见 [LICENSE.md](LICENSE.md)。
