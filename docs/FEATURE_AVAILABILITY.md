# Feature availability / 功能可用性

[App Store](https://apps.apple.com/app/id6780299502) · [Public version record](app-store-release.json)

## English

<!-- public-release:en -->
| Channel | Verified version | Availability |
| --- | --- | --- |
| **Public App Store** | **8.19** | Released. [Apple's public lookup](https://itunes.apple.com/lookup?id=6780299502&country=us) reports `2026-12-28T03:30:30Z`. The [Apple listing](https://apps.apple.com/app/id6780299502) and [generated public record](app-store-release.json) identify later public updates. |
| **My T Companion** | [signed deployment recommendation](https://raw.githubusercontent.com/MatchHar/My-T-Companion/main/hostbox/myt-stack.json) · [upstream latest](https://github.com/MatchHar/My-T-Companion/releases/latest) | HostBox deploys the signed recommendation; My T also discovers capabilities at `/api/v1/capabilities`. A newer upstream tag is informational until validated. |

**Changes in 8.19**

- Charging animations now show progress on the Overview battery ring, Lock Screen and Dynamic Island. An unknown charging limit stays unspecified.
- Editing one session’s rate updates costs in the calendar and saved places. Totals stay separate for each currency.
- Short stops are easier to spot. Footprint Passport marks missing trip distances so they no longer appear as zero.
- Charging diagnostics help identify sessions that lack an end time. Vehicle software updates are less likely to be marked complete prematurely.

My T includes long-term parking and vehicle-activity monitoring,
observed lock/opening/security/climate/charging changes, verified trajectories,
destination-trip history, optional Live Activities and device-local alert sounds.
Missing upstream door/window
observations cannot be reconstructed. Push is not guaranteed instantaneous.

[Together and Friend Together](TOGETHER.md) distinguish two cars on one
authorized server from temporary cross-server access approved by both owners.
Each friend server requires enabled Companion and a secured guest HTTPS origin;
installing a new App or pairing notifications alone does not enable sharing.

Standard TeslaMate/TeslaMateAPI trips, charging and statistics do not require
Companion. Push and Live Activity delivery remain inactive until secure pairing
is completed.

## 简体中文

<!-- public-release:zh-Hans -->
| 渠道 | 已核对版本 | 可用状态 |
| --- | --- | --- |
| **App Store 公开版** | **8.19** | 已上架。[Apple 公开查询](https://itunes.apple.com/lookup?id=6780299502&country=us)报告发布时间为 `2026-12-28T03:30:30Z`。之后的公开更新以 [Apple 产品页](https://apps.apple.com/app/id6780299502)及[自动生成的公开记录](app-store-release.json)为准。 |
| **My T Companion** | [签名部署建议](https://raw.githubusercontent.com/MatchHar/My-T-Companion/main/hostbox/myt-stack.json) · [上游最新版本](https://github.com/MatchHar/My-T-Companion/releases/latest) | HostBox 部署签名建议版本；My T 还会通过 `/api/v1/capabilities` 发现能力。较新的上游标签在验证前只作提示。 |

**8.19 更新内容**

- 概览电量环、锁屏和灵动岛新增充电进度动画。充电上限未知时，不再显示为 100%。
- 修改单次充电电价后，日历和收藏地点会同步更新费用。不同币种分别汇总。
- 短暂停车更容易辨认。足迹护照会标出缺少里程的行程，避免误显示为零。
- 充电诊断更容易找出缺少结束时间的记录，并减少了将车辆软件更新误报为已完成的情况。

My T 包括长期停车与车辆活动监控、真实观测的锁车／开闭／安防／空调／
充电变化、可验证轨迹、目的地行程历史，以及可选实时活动和本机提示音。
来源未报告的快速开关门窗动作不能补造；推送不保证瞬时更新。

[同行与朋友同行](TOGETHER.md)区分同一授权服务器的两车，以及双方车主批准的
临时跨服务器共享。每台朋友服务器都需要启用 Companion 和安全的访客 HTTPS 入口；
安装新版 App 或通知配对本身不会启用共享。

普通 TeslaMate／TeslaMateAPI 行程、充电和统计不依赖 Companion。未完成安全
配对时，推送和实时活动保持关闭。

## 繁體中文

<!-- public-release:zh-Hant -->
| 渠道 | 已核對版本 | 可用狀態 |
| --- | --- | --- |
| **App Store 公開版** | **8.19** | 已上架。[Apple 公開查詢](https://itunes.apple.com/lookup?id=6780299502&country=us)回報發布時間為 `2026-12-28T03:30:30Z`。之後的公開更新以 [Apple 產品頁](https://apps.apple.com/app/id6780299502)及[自動產生的公開記錄](app-store-release.json)為準。 |
| **My T Companion** | [簽章部署建議](https://raw.githubusercontent.com/MatchHar/My-T-Companion/main/hostbox/myt-stack.json) · [上游最新版本](https://github.com/MatchHar/My-T-Companion/releases/latest) | HostBox 會部署簽章建議版本；My T 也會透過 `/api/v1/capabilities` 探測能力。較新的上游標籤在驗證前只作提示。 |

**8.19 更新內容**

- 總覽電量環、鎖定畫面和動態島新增充電進度動畫。充電上限未知時，不再顯示為 100%。
- 修改單次充電電價後，行事曆和收藏地點會同步更新費用。不同幣別分開加總。
- 短暫停車更容易辨認。足跡護照會標示缺少里程的行程，避免誤顯示為零。
- 充電診斷更容易找出缺少結束時間的紀錄，也減少了將車輛軟體更新誤報為已完成的情況。

My T 包括長期停車與車輛活動監控、真實觀測的上鎖／開關／保全／空調／
充電變化、可驗證軌跡、目的地行程歷史，以及選用即時動態和本機提示音。
來源未回報的快速開關門窗動作不能補造；推播不保證瞬時更新。

[同行與朋友同行](TOGETHER.md)區分同一授權伺服器的兩車，以及雙方車主核准的
臨時跨伺服器共享。每台朋友伺服器都需要啟用 Companion 和安全的訪客 HTTPS 入口；
安裝新版 App 或通知配對本身不會啟用共享。

一般 TeslaMate／TeslaMateAPI 行程、充電及統計不依賴 Companion。未完成安全
配對時，推播及即時動態維持關閉。
