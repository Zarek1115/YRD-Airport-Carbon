# 长三角机场群日度碳排放与运营数据库

**Yangtze River Delta Airport Cluster Daily Carbon Emissions and Operations Database**

[DOI · 10.5281/zenodo.25471294](https://doi.org/10.5281/zenodo.25471294)　·　[Zenodo](https://zenodo.org/records/25471294)

[下载完整数据 · Download ZIP](https://github.com/Zarek1115/YRD-Airport-Carbon/releases/download/v1.0.0/YRD-Airport-Carbon-v1.0.0.zip)　·　[数据字典 · Dictionary](docs/dictionary.md)　·　[引用 · Citation](CITATION.cff)　·　[CC BY 4.0](LICENSE)

2019—2023 年，上海、江苏、浙江、安徽 24 个运输机场的日度航空器起降循环（LTO）燃油消耗与 CO₂ 排放估算，以及同日航班、座位供给、机型和通航点数据。可按机场逐日分析，也可使用已汇总的机场群序列。

This dataset links daily estimates of aircraft landing and take-off (LTO) fuel use and CO₂ emissions with operations, seat supply, aircraft mix and connected airports across Shanghai, Jiangsu, Zhejiang and Anhui, China.

![长三角机场群各月日均 LTO 排放量 · Monthly means of daily LTO CO₂](docs/overview.svg)

## 数据下载 · Data files

| 文件 · CSV | 内容 · Contents | 行数 · Rows |
|---|---|---:|
| [daily_emissions](data/daily_emissions.csv) | 机场日度 LTO 油耗及排放量 · Airport fuel and CO₂ | 42,912 |
| [daily_operations](data/daily_operations.csv) | 航班、运力、航线及运行指标 · Flight and supply indicators | 42,912 |
| [daily_aircraft](data/daily_aircraft.csv) | 31 类机型出港架次 · Departures by aircraft type | 42,912 |
| [daily_top10](data/daily_top10.csv) | 前十位通航点及班次 · Ranked points and counts | 42,912 |
| [daily_cluster](data/daily_cluster.csv) | 机场群日度汇总 · Complete cluster days | 1,808 |
| [airports](data/airports.csv) | 机场代码与分组 · Airport directory | 24 |
| [aircraft_parameters](data/aircraft_parameters.csv) | 分机型油耗及排放因子 · LTO parameters | 31 |

## 使用方法 · Quick start

按 `iata` 和 `date` 连接机场日度表。下例读取上海浦东机场 2023 年每天的排放量和出港架次。

Join airport tables on `iata` and `date`. This example reads daily emissions and departures at Shanghai Pudong in 2023.

```python
import pandas as pd

emissions = pd.read_csv("data/daily_emissions.csv")
operations = pd.read_csv("data/daily_operations.csv")
panel = emissions.merge(operations, on=["iata", "date"], validate="one_to_one")
pvg = panel[(panel.iata == "PVG") & panel.date.str.startswith("2023-")]
print(pvg[["date", "lto_co2_t", "departures_by_type"]].head())
```

每个机场每日的 LTO 排放量（吨）为各机型出港架次与单次 LTO 油耗（千克）的乘积之和，再乘以 3.16 并除以 1,000。核算包括航空器滑行、起飞、爬升和进近阶段，排除巡航和机场地面设施用能。

Daily LTO CO₂ in tonnes equals the sum of departures multiplied by fuel per LTO cycle across aircraft types, multiplied by 3.16 and divided by 1,000. The estimate covers taxi/idle, take-off, climb-out and approach. Cruise emissions and airport facility energy use are outside the scope.

全群时间序列仅纳入当期机场记录齐全的日期。各表覆盖范围及缺失值规则见[数据字典](docs/dictionary.md)。在解压目录运行 `python verify.py` 可检查七张表的 SHA-256 校验值、重算排放并核对全群汇总（Python 3.9 及以上，无需第三方包）。

The cluster series uses complete dates only. See the [data dictionary](docs/dictionary.md) for coverage and missing values. Run `python verify.py` from the extracted directory to check all seven CSVs, recalculate emissions and verify the cluster series with Python 3.9+ and its standard library.

## 引用与许可 · Citation and license

王泽源（2026）. 长三角机场群日度碳排放与运营数据库（版本 1.0.0）[数据集]. Zenodo. [https://doi.org/10.5281/zenodo.25471294](https://doi.org/10.5281/zenodo.25471294)

Wang, Z. (2026). *长三角机场群日度碳排放与运营数据库* [Yangtze River Delta Airport Cluster Daily Carbon Emissions and Operations Database] (Version 1.0.0) [Data set]. Zenodo. [https://doi.org/10.5281/zenodo.25471294](https://doi.org/10.5281/zenodo.25471294)

**作者 · Author**　王泽源 Zeyuan Wang　｜　**指导 · Supervision**　余海珊 Haishan Yu

上海交通大学中英国际低碳学院 · China-UK Low Carbon College, Shanghai Jiao Tong University

[知识共享署名 4.0 国际许可协议 · Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
