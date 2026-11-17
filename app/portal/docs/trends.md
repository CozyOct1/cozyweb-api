# 七天资源趋势

import HistoryCharts from "../../components/HistoryCharts";

# 七天资源趋势

这里展示服务器已采集的历史指标。采集器每五分钟写入一次数据，最多保留七天；新建采集器未满七天时，图表会如实显示已有的时间范围。

<HistoryCharts />

数据来源：[历史指标 API](/docs/reference)。本页与接口均由 Caddy Basic Auth 保护。
