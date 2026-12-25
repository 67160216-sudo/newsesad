from collections import deque
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
STATE = {}
HISTORY = {}

HTML = """
<!doctype html>
<html lang="th">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>EEG Emotion Dashboard</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    * { box-sizing: border-box; }
    body {
      font-family: 'Segoe UI', Tahoma, sans-serif;
      background: #0f172a;
      color: #f8fafc;
      margin: 0;
      padding: 24px;
    }
    h1 { margin: 0 0 8px 0; font-size: 1.6rem; }
    .subtitle { color: #94a3b8; margin-bottom: 24px; font-size: 0.9rem; }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
      gap: 20px;
    }
    .card {
      background: #1e293b;
      border: 1px solid #334155;
      border-radius: 14px;
      padding: 20px;
    }
    .card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
    }
    .badge {
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 600;
    }
    .badge-ok { background: #064e3b; color: #34d399; }
    .badge-warn { background: #78350f; color: #fbbf24; }
    .emotion { font-size: 2.2rem; font-weight: bold; margin: 8px 0; }
    .pos { color: #34d399; }
    .neg { color: #f87171; }
    .warn { color: #fbbf24; }
    .bar-bg {
      background: #334155;
      border-radius: 8px;
      height: 12px;
      overflow: hidden;
      margin: 10px 0 16px 0;
    }
    .bar-fill { height: 100%; transition: width 0.3s ease; }
    .stats {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      text-align: center;
      margin-top: 12px;
    }
    .stat-box {
      background: #0f172a;
      border-radius: 10px;
      padding: 10px;
    }
    .stat-val { font-size: 1.3rem; font-weight: bold; }
    .stat-lbl { font-size: 0.75rem; color: #94a3b8; }
    .chart-wrap { height: 180px; margin-top: 16px; }
    .history-list {
      margin-top: 14px;
      max-height: 150px;
      overflow-y: auto;
      font-size: 0.85rem;
      border-top: 1px solid #334155;
      padding-top: 10px;
    }
    .history-item {
      display: flex;
      justify-content: space-between;
      padding: 4px 0;
      border-bottom: 1px dashed #334155;
    }
    .empty { color: #94a3b8; text-align: center; padding: 40px; }
  </style>
</head>
<body>
  <h1>🧠 Real-time EEG Emotion Dashboard</h1>
  <div class="subtitle">แสดงสถานะอารมณ์, ความมั่นใจ, คุณภาพสัญญาณ, สถิติรวม และกราฟย้อนหลัง</div>
  <div id="content" class="grid">
    <div class="empty">กำลังรอข้อมูลจาก realtime_infer.py...</div>
  </div>

  <script>
    const charts = {};

    function getOrCreateChart(uid, canvas) {
      if (charts[uid]) return charts[uid];
      charts[uid] = new Chart(canvas.getContext('2d'), {
        type: 'line',
        data: {
          labels: [],
          datasets: [{
            label: 'ความมั่นใจ (%)',
            data: [],
            borderColor: '#38bdf8',
            backgroundColor: 'rgba(56, 189, 248, 0.15)',
            tension: 0.3,
            fill: true,
            pointRadius: 2
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          animation: false,
          scales: {
            y: { min: 0, max: 100, grid: { color: '#334155' }, ticks: { color: '#94a3b8' } },
            x: { grid: { display: false }, ticks: { color: '#94a3b8', maxTicksLimit: 6 } }
          },
          plugins: { legend: { display: false } }
        }
      });
      return charts[uid];
    }

    async function refresh() {
      const res = await fetch('/api/dashboard');
      const data = await res.json();
      const users = Object.keys(data);
      const wrap = document.getElementById('content');

      if (users.length === 0) return;

      if (wrap.querySelector('.empty')) wrap.innerHTML = '';

      for (const uid of users) {
        const info = data[uid].latest;
        const hist = data[uid].history;
        const stats = data[uid].stats;

        let card = document.getElementById(`card-${uid}`);
        if (!card) {
          card = document.createElement('div');
          card.className = 'card';
          card.id = `card-${uid}`;
          card.innerHTML = `
            <div class="card-header">
              <div>ผู้ใช้: <b id="uid-${uid}">${uid}</b></div>
              <span id="sig-${uid}" class="badge"></span>
            </div>
            <div id="emo-${uid}" class="emotion">-</div>
            <div>ความมั่นใจ: <b id="conf-${uid}">0%</b> | เวลา: <span id="time-${uid}">0s</span></div>
            <div class="bar-bg"><div id="bar-${uid}" class="bar-fill" style="width:0%"></div></div>
            <div class="stats">
              <div class="stat-box"><div id="pos-${uid}" class="stat-val pos">0</div><div class="stat-lbl">Positive</div></div>
              <div class="stat-box"><div id="neg-${uid}" class="stat-val neg">0</div><div class="stat-lbl">Negative</div></div>
              <div class="stat-box"><div id="tot-${uid}" class="stat-val">0</div><div class="stat-lbl">รวมทั้งหมด</div></div>
            </div>
            <div class="chart-wrap"><canvas id="chart-${uid}"></canvas></div>
            <div class="history-list" id="hist-${uid}"></div>
          `;
          wrap.appendChild(card);
        }

        const isPos = info.emotion === 'Positive';
        const cls = !info.signal_ok ? 'warn' : (isPos ? 'pos' : 'neg');
        const barColor = !info.signal_ok ? '#fbbf24' : (isPos ? '#34d399' : '#f87171');
        const confPct = (info.confidence * 100).toFixed(1);

        const sigEl = document.getElementById(`sig-${uid}`);
        sigEl.className = `badge ${info.signal_ok ? 'badge-ok' : 'badge-warn'}`;
        sigEl.textContent = info.signal_ok ? 'สัญญาณปกติ' : 'สัญญาณรบกวน';

        const emoEl = document.getElementById(`emo-${uid}`);
        emoEl.className = `emotion ${cls}`;
        emoEl.textContent = info.emotion;

        document.getElementById(`conf-${uid}`).textContent = `${confPct}%`;
        document.getElementById(`time-${uid}`).textContent = `${info.timestamp}s`;

        const barEl = document.getElementById(`bar-${uid}`);
        barEl.style.width = `${confPct}%`;
        barEl.style.background = barColor;

        document.getElementById(`pos-${uid}`).textContent = stats.positive;
        document.getElementById(`neg-${uid}`).textContent = stats.negative;
        document.getElementById(`tot-${uid}`).textContent = stats.total;

        const chart = getOrCreateChart(uid, document.getElementById(`chart-${uid}`));
        chart.data.labels = hist.map(h => `${h.timestamp}s`);
        chart.data.datasets[0].data = hist.map(h => +(h.confidence * 100).toFixed(1));
        chart.update();

        const recent = hist.slice(-8).reverse();
        document.getElementById(`hist-${uid}`).innerHTML = recent.map(h => {
          const c = !h.signal_ok ? 'warn' : (h.emotion === 'Positive' ? 'pos' : 'neg');
          return `<div class="history-item">
            <span>${h.timestamp}s</span>
            <span class="${c}"><b>${h.emotion}</b></span>
            <span>${(h.confidence * 100).toFixed(1)}%</span>
          </div>`;
        }).join('');
      }
    }

    setInterval(refresh, 1000);
    refresh();
  </script>
</body>
</html>
"""


@app.route("/")
def index():
  return render_template_string(HTML)


@app.route("/api/update", methods=["POST"])
def update():
  data = request.get_json(force=True)
  uid = data.get("user_id", "friend_a")
  STATE[uid] = data
  HISTORY.setdefault(uid, deque(maxlen=60)).append(data)
  return jsonify({"ok": True})


@app.route("/api/state")
def get_state():
  return jsonify(STATE)


@app.route("/api/dashboard")
def get_dashboard():
  out = {}
  for uid, latest in STATE.items():
    hist = list(HISTORY.get(uid, []))
    pos = sum(1 for h in hist if h.get("emotion") == "Positive")
    neg = sum(1 for h in hist if h.get("emotion") == "Negative")
    out[uid] = {
        "latest": latest,
        "history": hist,
        "stats": {"positive": pos, "negative": neg, "total": len(hist)},
    }
  return jsonify(out)


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)