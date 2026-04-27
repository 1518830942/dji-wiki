---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/航线文件格式标准-总体介绍.md
  - raw/航线文件格式标准-共用元素信息.md
  - raw/航线文件格式标准-template.kmls说明.md
  - raw/航线文件格式标准-wayline.wpml说明.md
---

# WPML 航线文件格式标准

WPML 是 DJI 发布的航线文件格式标准，基于 KML 扩展，用于把航线作为可跨设备、
跨机型复用的数字资产维护。来源 `raw/航线文件格式标准-总体介绍.md` 说明，
WPML 文件遵循 KMZ 归档要求，航线文件以 `.kmz` 后缀结尾，本质上是 ZIP 包。

## 文件结构

标准 WPML 航线包包含三个核心部分：

| 部分 | 作用 |
| --- | --- |
| `template.kml` | 模板文件，定义业务层航线参数，便于 DJI Pilot 2、DJI FlightHub 2 或其他软件解析并生成执行路径。 |
| `waylines.wpml` | 执行文件，定义无人机实际飞行和负载动作指令，可由软件生成，也可由开发者直接编辑。 |
| `res` | 资源目录，存储航线执行所需的辅助资源，例如精准复拍参考照片或喊话音频。 |

来源强调，航线包内部文件和目录命名必须遵循规范，否则可能导致航线读取失败。
航线名称来自 `.kmz` 文件名，例如 `new_waypoints.kmz` 的航线名称是
`new_waypoints`。

## template.kml

`template.kml` 是面向编辑和规划的模板文件。来源
`raw/航线文件格式标准-template.kmls说明.md` 将其拆成三类信息：

- 创建信息：作者、创建时间和更新时间。
- 任务信息：`wpml:missionConfig`，包含飞向首航点模式、航线结束动作、失控动作、安全起飞高度、全局返航高度、飞行器和负载信息等。
- 模板信息：`Folder`，描述航点飞行、建图航拍、倾斜摄影、航带飞行等模板。不同模板类型包含不同元素。

模板文件适合承载可重编辑的业务意图。比如建图航拍模板可由用户定义测区和重叠率，
再由 DJI Pilot 2、DJI FlightHub 2 或其他软件生成最终执行路径。

## waylines.wpml

`waylines.wpml` 是飞机直接执行的文件。来源
`raw/航线文件格式标准-wayline.wpml说明.md` 将其拆成两类信息：

- 任务信息：同样以 `wpml:missionConfig` 定义全局任务配置。
- 航线信息：每个 `Folder` 代表一条可执行航线，包含 `wpml:templateId`、
  `wpml:waylineId`、`wpml:executeHeightMode`、`wpml:autoFlightSpeed`、
  航点和动作组等信息。

倾斜摄影模板会生成 5 条可执行航线，因此 `waylines.wpml` 中会出现 5 个
`Folder`。执行高度由 `wpml:executeHeightMode` 声明参考平面，航点通过
`wpml:executeHeight` 给出实际执行高度。

## 共用元素

来源 `raw/航线文件格式标准-共用元素信息.md` 覆盖 `template.kml` 与
`waylines.wpml` 共用元素。长期维护时应优先记住这些结构性类别：

- 设备声明：`wpml:droneInfo` 和 `wpml:payloadInfo` 关联
  [[Concepts/DJI Product Support|DJI 产品支持]] 中的飞行器、机场、遥控器和相机枚举。
- 坐标和高度：模板侧 `wpml:heightMode` 支持 EGM96、相对起飞点高度、AGL 等编辑参考；执行侧 `wpml:executeHeightMode` 支持 WGS84 椭球高、相对起飞点高度和部分机型的实时仿地。
- 航点行为：偏航角、转弯模式、航段是否贴合直线、航点速度和风险点标记共同决定航线执行形态。
- 负载动作：动作组可串行执行拍照、录像、对焦、变焦、创建文件夹、云台旋转、飞行器偏航、悬停、定向拍照、全景拍照、点云录制等动作。
- 新设备能力：来源中还出现 M4D/M4TD 的喊话器和探照灯动作参数，说明 WPML 会跟随产品能力扩展。

## 高度转换注意事项

旧航线或自定义航线转为 WPML 时，必须区分编辑高度和执行高度。来源
`raw/航线文件格式标准-总体介绍.md` 明确说明，飞行器支持 WGS84 椭球高执行，
而 DJI Pilot 2 和司空 2 支持 EGM96 海拔高编辑。若自定义数据使用的高程参考
平面不同，需要先做高程转换，再分别填写 `waylines.wpml` 的执行高度模式和
`template.kml` 的航点高程参考平面。

## 与 Cloud API 功能的关系

WPML 是 [[Concepts/Pilot Feature Sets|Pilot 功能集]] 和
[[Concepts/Dock Feature Sets|机场功能集]] 中航线管理的文件基础。Pilot 侧航线管理
关注云端航线列表、下载、上传、重名检查和收藏；机场侧航线管理关注任务下发、
执行、取消、进度、断点续飞和模拟器。两者共享的核心资产都是 WPML/KMZ 航线包。
