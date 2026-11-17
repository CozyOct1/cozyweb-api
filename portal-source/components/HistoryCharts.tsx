import { useEffect, useState } from "react";

type Sample = {
  generated_at: string;
  cpu_percent: number;
  memory_available_bytes: number;
  swap_used_bytes: number;
  disk_free_bytes: number;
};

type HistoryResponse = { count: number; samples: Sample[] };

const GIB = 1024 ** 3;

const metrics = [
  { key: "cpu_percent", label: "CPU 使用率", unit: "%", color: "#3b82f6", convert: (value: number) => value, decimals: 1 },
  { key: "memory_available_bytes", label: "可用内存", unit: "GiB", color: "#10b981", convert: (value: number) => value / GIB, decimals: 2 },
  { key: "swap_used_bytes", label: "Swap 已用", unit: "GiB", color: "#f59e0b", convert: (value: number) => value / GIB, decimals: 2 },
  { key: "disk_free_bytes", label: "磁盘剩余", unit: "GiB", color: "#8b5cf6", convert: (value: number) => value / GIB, decimals: 1 },
] as const;

function localTime(value: string): string {
  return new Intl.DateTimeFormat("zh-CN", {
    timeZone: "Asia/Shanghai",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    hour12: false,
  }).format(new Date(value));
}

function MetricChart({ metric, samples }: { metric: (typeof metrics)[number]; samples: Sample[] }) {
  const values = samples.map((sample) => metric.convert(sample[metric.key]));
  const low = Math.min(...values);
  const high = Math.max(...values);
  const span = Math.max(high - low, high * 0.08, 0.1);
  const floor = Math.max(0, low - span * 0.15);
  const ceiling = high + span * 0.15;
  const left = 58;
  const top = 12;
  const width = 548;
  const height = 146;
  const points = values.map((value, index) => {
    const x = left + (index / Math.max(1, values.length - 1)) * width;
    const y = top + (1 - (value - floor) / (ceiling - floor)) * height;
    return `${x.toFixed(1)},${y.toFixed(1)}`;
  }).join(" ");
  const format = (value: number) => value.toFixed(metric.decimals);

  return (
    <section className="history-card">
      <div className="history-card-heading">
        <h2>{metric.label}</h2>
        <strong style={{ color: metric.color }}>{format(values.at(-1) ?? 0)} {metric.unit}</strong>
      </div>
      <svg viewBox="0 0 640 205" role="img" aria-label={`${metric.label}趋势，最新 ${format(values.at(-1) ?? 0)} ${metric.unit}`}>
        <title>{metric.label}趋势</title>
        {[0, 1, 2, 3].map((tick) => {
          const y = top + (tick / 3) * height;
          const value = ceiling - (tick / 3) * (ceiling - floor);
          return <g key={tick}><line x1={left} x2={left + width} y1={y} y2={y} className="history-grid" /><text x={left - 8} y={y + 4} textAnchor="end" className="history-axis">{format(value)}</text></g>;
        })}
        <polyline points={points} fill="none" stroke={metric.color} strokeWidth="2.5" strokeLinejoin="round" strokeLinecap="round" vectorEffect="non-scaling-stroke" />
        <text x={left} y="188" className="history-axis">{localTime(samples[0].generated_at)}</text>
        <text x={left + width} y="188" textAnchor="end" className="history-axis">{localTime(samples.at(-1)!.generated_at)}</text>
      </svg>
      <p className="history-range">最低 {format(low)} · 最高 {format(high)} {metric.unit}</p>
    </section>
  );
}

export default function HistoryCharts() {
  const [samples, setSamples] = useState<Sample[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const controller = new AbortController();
    fetch("/api/v1/infrastructure/history?limit=2016", { cache: "no-store", signal: controller.signal })
      .then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.json() as Promise<HistoryResponse>;
      })
      .then((data) => {
        setSamples(data.samples.filter((sample) => Number.isFinite(sample.cpu_percent) && Number.isFinite(sample.memory_available_bytes) && Number.isFinite(sample.swap_used_bytes) && Number.isFinite(sample.disk_free_bytes) && !Number.isNaN(Date.parse(sample.generated_at))));
      })
      .catch((reason: unknown) => {
        if (!controller.signal.aborted) setError(reason instanceof Error ? reason.message : "读取失败");
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });
    return () => controller.abort();
  }, []);

  if (loading) return <p role="status">正在读取历史指标…</p>;
  if (error) return <p role="alert">历史指标暂不可用：{error}。请确认当前登录状态后刷新页面。</p>;
  if (samples.length === 0) return <p role="status">采集器尚未写入历史数据。</p>;

  const hours = (new Date(samples.at(-1)!.generated_at).getTime() - new Date(samples[0].generated_at).getTime()) / 3_600_000;
  return <>
    <p className="history-summary">{samples.length} 个采样点 · 实际覆盖 {hours < 48 ? `${hours.toFixed(1)} 小时` : `${(hours / 24).toFixed(1)} 天`} · 北京时间 · 最长保留 7 天</p>
    <div className="history-grid-layout">{metrics.map((metric) => <MetricChart key={metric.key} metric={metric} samples={samples} />)}</div>
    <p className="history-note">CPU 为采样时刻的短时使用率；内存、Swap 和磁盘为当时的宿主机数值。图表直接读取现有历史接口，不另外保存指标。</p>
  </>;
}
