# 数据字典 · Data dictionary

七张 CSV 均使用 UTF-8 BOM、英文逗号和小数点。日期为 YYYY-MM-DD。空单元格按缺失读取，数值 0 表示记录值为零。

All seven files use UTF-8 with BOM, comma delimiters and decimal points. Dates follow YYYY-MM-DD. Empty cells indicate missing or unavailable values. Numeric zeros are recorded zeros.

## 关联键 · Keys

| 文件 · Table | 唯一键 · Unique key | 行数 · Rows |
|---|---|---:|
| [daily_emissions.csv](../data/daily_emissions.csv) | `iata`, `date` | 42,912 |
| [daily_operations.csv](../data/daily_operations.csv) | `iata`, `date` | 42,912 |
| [daily_aircraft.csv](../data/daily_aircraft.csv) | `iata`, `date` | 42,912 |
| [daily_top10.csv](../data/daily_top10.csv) | `iata`, `date` | 42,912 |
| [daily_cluster.csv](../data/daily_cluster.csv) | `date` | 1,808 |
| [airports.csv](../data/airports.csv) | `iata` | 24 |
| [aircraft_parameters.csv](../data/aircraft_parameters.csv) | `aircraft_type` | 31 |

`iata` 为机场三字码，`date` 为记录的自然日。前四张表的键完全一致。按机场分析时可以直接连接这四张表。比较全群日总量时，请使用第五张表。

`iata` identifies an airport by its three-letter code. `date` is the recorded calendar day. The first four tables share identical keys. Use the fifth table for cluster totals on complete days.

## 排放与机型 · Emissions and aircraft

| 字段 · Field | 单位 · Unit | 定义 · Definition |
|---|---|---|
| `lto_fuel_kg` | kg | 日度 LTO 估算燃油消耗量 · Estimated daily LTO fuel consumption |
| `lto_co2_kg` | kg CO₂ | 日度 LTO 估算排放量 · Estimated daily LTO CO₂ |
| `lto_co2_t` | t CO₂ | 同一排放量以公吨表示 · Same estimate in metric tonnes |
| `aircraft_type` | text | 机型分组标签，对应机型表的列名 · Aircraft group matching a column in daily_aircraft |
| `fuel_kg_per_lto` | kg/LTO | 研究采用的各机型单循环燃油消耗参数 · Study fuel parameter per aircraft LTO cycle |
| `co2_kg_per_kg_fuel` | kg CO₂/kg | 燃油排放系数 3.16 · Fuel conversion factor of 3.16 |

`daily_aircraft` 的 31 个机型列均为出港架次。每一列乘以同名机型的单循环油耗，逐行求和得到燃油消耗量，再乘以 3.16 得到千克 CO₂。参数为研究采用的机型代表值，未逐班调整发动机、滑行时间或实际载荷。

Each of the 31 aircraft columns counts departures. Multiply each count by its matching fuel parameter, sum across aircraft types, then multiply by 3.16 to obtain kg CO₂. The study uses representative values per type without flight-specific adjustments for engines, taxi times or payload.

## 运营 · Operations

| 字段 · Field | 单位 · Unit | 定义 · Definition |
|---|---|---|
| `scheduled_movements` | 架次 | 进出港计划航班量 · Scheduled arrivals and departures |
| `actual_movements` | 架次 | 进出港实际航班量 · Actual arrivals and departures |
| `departures_by_type` | 架次 | 31 类机型出港架次之和 · Departures summed across aircraft groups |
| `airlines` | 家 | 承运航空公司数量 · Number of operating airlines |
| `routes` | 条 | 当日记录的航线数 · Reported route count |
| `seats` | 座 | 进出港提供座位总数 · Seat supply across arrivals and departures |
| `execution_pct` | % | 实际架次除以计划架次乘 100，可超过 100 · Actual movements as a percentage of scheduled movements, possibly above 100 |
| `release_normal_pct` | % | 记录的放行正常率，原表零码置空 · Reported normal flight release rate, with source zero codes treated as unavailable |

## 通航点 · Top ten points

`point_1` 至 `point_10` 为按记录顺序排列的通航点三字码，`count_1` 至 `count_10` 为相应班次。未列出的位置留空。只保留前十位，未入榜的通航点不能视为班次为零。

`point_1` through `point_10` contain three-letter codes in recorded rank order. Each `count_i` gives the corresponding reported flight count. Unfilled ranks are blank. Points outside the top ten cannot be inferred to have zero traffic.

## 机场与全群 · Airports and cluster

| 字段 · Field | 定义 · Definition |
|---|---|
| `province`, `city`, `airport_zh` | 省级行政区、服务城市和机场中文标签 · Province-level division, served city and Chinese airport label |
| `core_hub` | 研究分组。PVG、SHA、HGH、NKG、HFE 为 1，其余为 0 · Study grouping with five core hubs coded 1 and all others 0 |
| `airport_count` | 当日纳入全群汇总的机场数 · Number of airports included in a complete daily total |

全群表按日加总计划架次、实际架次、座位数、分机型出港架次与 LTO 排放量。芜宣机场自 2021-04-30 纳入，之前为 23 场，之后为 24 场。全群内航班的起飞和到达各计一次机场起降活动，排放以出港架次核算。

The cluster table sums scheduled and actual movements, seats, departures by type and LTO CO₂ on dates with full coverage. WHA joins on 2021-04-30, increasing coverage from 23 to 24 airports. A flight within the cluster contributes two movements and one departure to the emission calculation.

## 统计范围 · Coverage

机场表剔除通航前记录、有进出港但各机型架次均为零的记录，以及机型覆盖异常的 2019-11-10。保留有计划且实际执行为零的记录。未插补缺失日期。全群表仅保留当期全部机场均有记录的日期。

The airport panel excludes pre-opening rows, movements without any recorded departures by type, and 2019-11-10 due to atypical aircraft coverage. Scheduled days with zero recorded movements remain in the panel. No missing dates are imputed. Cluster totals require coverage of every in-scope airport on a given day.
