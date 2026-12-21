/**
 * QiemanChart — 且慢 App 图表 UI 组件
 * 用法：QiemanChart.render(el, spec)
 * spec.type: bidirectional | column | scale | pie | treemap | gauge | radar | correlation
 */
(function (global) {
  var BANDS = [
    "var(--chart-band-01)",
    "var(--chart-band-02)",
    "var(--chart-band-03)",
    "var(--chart-band-04)",
    "var(--chart-band-05)"
  ];
  var PIE_COLORS = [
    "var(--chart-01)",
    "var(--brand-primary)",
    "var(--chart-03)",
    "var(--chart-02)",
    "var(--chart-04)",
    "var(--chart-06)"
  ];

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function resolveEl(target) {
    if (typeof target === "string") return document.querySelector(target);
    return target;
  }

  function formatPercent(v) {
    var n = Number(v);
    if (isNaN(n)) return esc(v);
    var prefix = String(v).indexOf(">") === 0 ? ">" : "";
    return prefix + String(n.toFixed(2)).replace(/\.?0+$/, "") + "%";
  }

  function legendHtml(items, opts) {
    opts = opts || {};
    var cls = "qdm-chart-legend" + (opts.align === "start" ? " is-start" : "");
    return (
      '<div class="' +
      cls +
      '">' +
      items
        .map(function (it) {
          var shape = opts.dot ? " is-dot" : "";
          var value = it.value != null ? '<span class="qdm-legend-value">' + esc(it.value) + "</span>" : "";
          return (
            '<div class="qdm-legend-item">' +
            '<span class="qdm-legend-swatch' +
            shape +
            '" style="background:' +
            esc(it.color) +
            '"></span>' +
            '<span class="qdm-legend-label">' +
            esc(it.label) +
            "</span>" +
            value +
            "</div>"
          );
        })
        .join("") +
      "</div>"
    );
  }

  function yHtml(labels, extraClass, height) {
    var style = height ? ' style="height:' + height + 'px"' : "";
    return (
      '<div class="qdm-chart-y' +
      (extraClass ? " " + extraClass : "") +
      '"' +
      style +
      ">" +
      labels.map(function (l) { return "<p>" + esc(l) + "</p>"; }).join("") +
      "</div>"
    );
  }

  function xHtml(labels) {
    if (!labels || !labels.length) return "";
    return (
      '<div class="qdm-chart-x">' +
      labels.map(function (l) { return "<p>" + esc(l) + "</p>"; }).join("") +
      "</div>"
    );
  }

  function footHtml(spec) {
    if (!spec.source && !spec.disclaimer) return "";
    return (
      '<div class="qdm-chart-foot">' +
      (spec.source ? '<p class="qdm-chart-source">' + esc(spec.source) + "</p>" : "") +
      (spec.disclaimer ? '<p class="qdm-chart-disclaimer">' + esc(spec.disclaimer) + "</p>" : "") +
      "</div>"
    );
  }

  function card(inner, extraClass) {
    return (
      '<article class="qdm-chart-card' +
      (extraClass ? " " + extraClass : "") +
      '">' +
      inner +
      "</article>"
    );
  }

  function headHtml(spec) {
    var sub = spec.subtitle
      ? '<p class="qdm-chart-subtitle">' + esc(spec.subtitle) + "</p>"
      : "";
    return (
      '<div class="qdm-chart-head"><h3 class="qdm-chart-title">' +
      esc(spec.title || "Chart Title") +
      "</h3>" +
      sub +
      "</div>"
    );
  }

  function fmtNum(n, digits) {
    var x = Number(n);
    if (isNaN(x)) return "";
    var s = x.toFixed(digits == null ? 2 : digits);
    return String(s).replace(/\.?0+$/, "");
  }

  function polar(cx, cy, r, t) {
    var a = Math.PI * (1 - t);
    return { x: cx + r * Math.cos(a), y: cy - r * Math.sin(a) };
  }

  function semiArc(cx, cy, r) {
    var n = 48;
    var d = "";
    for (var i = 0; i <= n; i++) {
      var p = polar(cx, cy, r, i / n);
      d += (i ? "L" : "M") + p.x.toFixed(2) + "," + p.y.toFixed(2);
    }
    return d;
  }

  function upTick(x, y) {
    return (
      '<polygon points="' +
      x.toFixed(1) +
      "," +
      (y - 4).toFixed(1) +
      " " +
      (x - 3.6).toFixed(1) +
      "," +
      (y + 3.2).toFixed(1) +
      " " +
      (x + 3.6).toFixed(1) +
      "," +
      (y + 3.2).toFixed(1) +
      '" fill="#333"/>'
    );
  }

  function defaultBandItems(variant) {
    if (variant === "positive") {
      return [
        { label: "Item1", value: 70.75, text: "70.75%" },
        { label: "Item2", value: 55.75, text: ">55.75%" },
        { label: "Item3", value: 40.75, text: ">40.75%" },
        { label: "Item4", value: 20.75, text: ">20.75%" },
        { label: "Item5", value: 0.75, text: ">0.75%" }
      ];
    }
    return [
      { label: "Item1", value: -0.75, text: "-0.75%" },
      { label: "Item2", value: -5.75, text: "-5.75%" },
      { label: "Item3", value: -7.75, text: "-7.75%" },
      { label: "Item4", value: -20.75, text: "-20.75%" },
      { label: "Item5", value: -25.6, text: "-25.6%" }
    ];
  }

  function renderBidirectional(spec) {
    var variant = spec.variant || "negative";
    var title = spec.title || "Chart Title";
    var items = spec.items && spec.items.length ? spec.items : defaultBandItems(variant);
    var legends = (spec.legends || items).map(function (it, i) {
      return { color: it.color || BANDS[i] || BANDS[BANDS.length - 1], label: it.label || "Item" + (i + 1) };
    });

    if (variant === "band-line") {
      var yLabels = spec.yLabels || ["100°C", "80°C", "40°C", "20°C", "0°C"];
      var xLabels = spec.xLabels || ["2023-10", "2024-11", "2025-01", "2026-01", "2027-03"];
      var line = spec.line || [14, 28, 16, 20, 46, 58, 72];
      var bands = BANDS.slice().reverse();
      var bandDivs = bands
        .map(function (c) {
          return '<div class="qdm-band" style="background:' + c + '"></div>';
        })
        .join("");
      var pts = line
        .map(function (v, i) {
          var x = line.length === 1 ? 50 : (i / (line.length - 1)) * 100;
          var y = 100 - Math.max(0, Math.min(100, Number(v)));
          return x.toFixed(2) + "," + y.toFixed(2);
        })
        .join(" ");
      return card(
        '<div class="qdm-chart-head"><h3 class="qdm-chart-title">' +
          esc(title) +
          "</h3>" +
          legendHtml(legends) +
          "</div>" +
          '<div class="qdm-chart-plot">' +
          yHtml(yLabels, "", 141) +
          '<div class="qdm-chart-body">' +
          '<div class="qdm-bands">' +
          bandDivs +
          '<svg class="qdm-band-line" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">' +
          '<polyline fill="none" stroke="var(--chart-line)" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke" points="' +
          pts +
          '" />' +
          "</svg></div>" +
          xHtml(xLabels) +
          "</div></div>" +
          footHtml(spec)
      );
    }

    var isPos = variant === "positive";
    var yLabels = spec.yLabels || (isPos ? ["100%", "50%", "0%"] : ["50%", "-30%"]);
    var maxAbs = 0;
    items.forEach(function (it) {
      maxAbs = Math.max(maxAbs, Math.abs(Number(it.value) || 0));
    });
    if (!maxAbs) maxAbs = 1;
    var plotH = isPos ? 140 : 90;
    var bars = items
      .map(function (it, i) {
        var h = Math.max(9, Math.round((Math.abs(Number(it.value) || 0) / maxAbs) * (isPos ? 99 : 90)));
        if (!spec.items) {
          h = isPos ? [99, 75, 52, 24, 9][i] || h : [9, 18, 34, 75, 90][i] || h;
        }
        var text = it.text || (it.value != null ? formatPercent(it.value) : "");
        var color = it.color || BANDS[i] || BANDS[BANDS.length - 1];
        return (
          '<div class="qdm-bar' +
          (isPos ? " is-sm" : "") +
          '" style="height:' +
          h +
          "px;background:" +
          color +
          '">' +
          esc(text) +
          "</div>"
        );
      })
      .join("");

    return card(
      '<div class="qdm-chart-head"><h3 class="qdm-chart-title">' +
        esc(title) +
        "</h3>" +
        legendHtml(legends) +
        "</div>" +
        '<div class="qdm-chart-plot">' +
        yHtml(yLabels, "", plotH) +
        '<div class="qdm-chart-body"><div class="qdm-bars' +
        (isPos ? "" : " is-down") +
        '" style="height:' +
        plotH +
        'px">' +
        bars +
        "</div></div></div>" +
        footHtml(spec)
    );
  }

  function renderColumn(spec) {
    var variant = spec.variant || "single";
    var title = spec.title || "Chart Title";
    var yLabels = spec.yLabels || ["50%", "40%", "20%", "10%", "0%"];
    var xLabels = spec.xLabels || ["2023-10", "2024-11", "2025-01", "2026-01", "2027-03"];
    var series = spec.series;
    if (!series || !series.length) {
      series =
        variant === "compare"
          ? [
              { name: "Item1", color: "var(--brand-primary)", data: [12, 0, 45, 0, 20] },
              { name: "Item2", color: "var(--semantic-success)", data: [0, 20, 0, 40, 42] }
            ]
          : [{ name: "Item1", color: "var(--brand-primary)", data: [12, 20, 45, 22, 42] }];
    }
    var yMax = 50;
    var all = [];
    series.forEach(function (s) {
      (s.data || []).forEach(function (v) { all.push(Number(v) || 0); });
    });
    if (all.length) yMax = Math.max.apply(null, all.concat([1]));
    var n = Math.max.apply(
      null,
      series.map(function (s) { return (s.data || []).length; }).concat([xLabels.length])
    );
    var legends = series.map(function (s) {
      return { color: s.color || "var(--brand-primary)", label: s.name };
    });
    var isCompare = variant === "compare" || series.length > 1;
    var tracks = "";
    if (isCompare && series.length === 2) {
      for (var i = 0; i < n; i++) {
        var v0 = Number(series[0].data[i] || 0);
        var v1 = Number(series[1].data[i] || 0);
        var use = v1 > v0 ? series[1] : series[0];
        var val = Math.max(v0, v1);
        var pct = Math.max(4, Math.round((val / yMax) * 100));
        tracks +=
          '<div class="qdm-track"><div class="qdm-track-fill" style="height:' +
          pct +
          "%;background:" +
          (use.color || "var(--brand-primary)") +
          '"></div></div>';
      }
    } else {
      for (var j = 0; j < n; j++) {
        var val2 = Number(series[0].data[j] || 0);
        var pct2 = Math.max(4, Math.round((val2 / yMax) * 100));
        tracks +=
          '<div class="qdm-track"><div class="qdm-track-fill" style="height:' +
          pct2 +
          "%;background:" +
          (series[0].color || "var(--brand-primary)") +
          '"></div></div>';
      }
    }

    return card(
      '<div class="qdm-chart-head"><h3 class="qdm-chart-title">' +
        esc(title) +
        "</h3>" +
        legendHtml(legends, { align: "start" }) +
        "</div>" +
        '<div class="qdm-chart-plot">' +
        yHtml(yLabels, "", 170) +
        '<div class="qdm-chart-body"><div class="qdm-tracks' +
        (isCompare ? " is-compare" : "") +
        '">' +
        tracks +
        "</div>" +
        xHtml(xLabels) +
        "</div></div>" +
        footHtml(spec)
    );
  }

  function renderScale(spec) {
    var tabs = spec.tabs || ["资产配置", "行业占比", "规模变动"];
    var active = spec.activeTab == null ? tabs.length - 1 : spec.activeTab;
    var items = spec.items && spec.items.length ? spec.items : [{ value: "314.63亿", label: "21年Q3", ratio: 0.36 }];
    var tabHtml = tabs
      .map(function (t, i) {
        var on = i === active;
        return (
          '<button type="button" class="qdm-scale-tab' +
          (on ? " is-on" : "") +
          '" data-tab="' +
          i +
          '">' +
          esc(t) +
          (on ? '<span class="qdm-scale-tab-bar"></span>' : "") +
          "</button>"
        );
      })
      .join("");
    var cols = items
      .map(function (it) {
        var ratio = Math.max(0.08, Math.min(1, Number(it.ratio) || 0.36));
        return (
          '<div class="qdm-scale-col">' +
          '<div class="qdm-scale-value">' +
          esc(it.value) +
          "</div>" +
          '<div class="qdm-scale-track"><div class="qdm-scale-fill" style="height:' +
          Math.round(ratio * 73) +
          'px"></div></div>' +
          '<div class="qdm-scale-label">' +
          esc(it.label) +
          "</div></div>"
        );
      })
      .join("");

    return card(
      '<div class="qdm-scale-head"><div class="qdm-scale-tabs">' +
        tabHtml +
        '</div><div class="qdm-scale-date">' +
        esc(spec.date || "2021-03-31") +
        "</div></div>" +
        '<div class="qdm-scale-row" data-count="' +
        items.length +
        '">' +
        cols +
        "</div>" +
        footHtml(spec)
    );
  }

  function renderPie(spec) {
    var items = spec.items && spec.items.length ? spec.items : [
      { name: "Item1", value: 34.5 },
      { name: "Item2", value: 34.5 }
    ];
    if (items.length > 6) {
      var head = items.slice(0, 5);
      var rest = items.slice(5).reduce(function (s, it) { return s + (Number(it.value) || 0); }, 0);
      head.push({ name: "其他", value: rest });
      items = head;
    }
    var total = items.reduce(function (s, it) { return s + (Number(it.value) || 0); }, 0) || 1;
    var acc = 0;
    var stops = items.map(function (it, i) {
      var start = (acc / total) * 360;
      acc += Number(it.value) || 0;
      var end = (acc / total) * 360;
      return (it.color || PIE_COLORS[i]) + " " + start.toFixed(2) + "deg " + end.toFixed(2) + "deg";
    });
    var legendItems = items.map(function (it, i) {
      var pct = ((Number(it.value) || 0) / total) * 100;
      return {
        color: it.color || PIE_COLORS[i],
        label: it.name,
        value: (Math.round(pct * 10) / 10).toFixed(1) + "%"
      };
    });

    return card(
      '<div class="qdm-chart-head"><h3 class="qdm-chart-title" style="font-size:17px">' +
        esc(spec.title || "chart") +
        "</h3></div>" +
        '<div class="qdm-pie-wrap">' +
        '<div class="qdm-pie" style="background:conic-gradient(' +
        stops.join(",") +
        ')" role="img" aria-label="' +
        esc(spec.title || "饼图") +
        '"></div>' +
        '<div class="qdm-pie-legend">' +
        legendItems
          .map(function (it) {
            return (
              '<div class="qdm-pie-row">' +
              '<div class="qdm-legend-item"><span class="qdm-legend-swatch is-dot" style="background:' +
              esc(it.color) +
              '"></span><span class="qdm-legend-label">' +
              esc(it.label) +
              "</span></div>" +
              '<span class="qdm-legend-value">' +
              esc(it.value) +
              "</span></div>"
            );
          })
          .join("") +
        "</div></div>" +
        footHtml(spec)
    );
  }

  function renderTreemap(spec) {
    var items = spec.items && spec.items.length
      ? spec.items
      : [
          { name: "货币现金", value: 3753.21 },
          { name: "货币现金", value: 3344.21 },
          { name: "中国纯债", value: 353.21 },
          { name: "货币现金", value: -333.21 },
          { name: "中国纯债", value: -353.21 },
          { name: "货币现金", value: 233.21 },
          { name: "货币", value: null },
          { name: "中国纯债", value: null },
          { name: "货币现金", value: -14.21 }
        ];
    function cell(it, extraClass) {
      var n = it.value;
      var has = n != null && !isNaN(Number(n));
      var rise = has && Number(n) >= 0;
      var cls = "qdm-tree-cell" + (has ? (rise ? " is-rise" : " is-fall") : " is-fall") + (extraClass ? " " + extraClass : "");
      var val = has
        ? '<div class="qdm-tree-value">' + (rise ? "+" : "") + fmtNum(n, 2) + "</div>"
        : "";
      return (
        '<div class="' +
        cls +
        '"><div class="qdm-tree-name">' +
        esc(it.name) +
        "</div>" +
        val +
        "</div>"
      );
    }
    var left = items.slice(0, 2);
    var right = items.slice(2, 5);
    var bottom = items.slice(5);
    if (!left.length) left = items.slice(0, 1);
    return card(
      headHtml(spec) +
        '<div class="qdm-treemap" role="img" aria-label="' +
        esc(spec.title || "矩形树图") +
        '">' +
        '<div class="qdm-treemap-top">' +
        '<div class="qdm-treemap-col is-wide">' +
        left.map(function (it) { return cell(it); }).join("") +
        "</div>" +
        '<div class="qdm-treemap-col">' +
        right.map(function (it) { return cell(it); }).join("") +
        "</div></div>" +
        '<div class="qdm-treemap-bottom">' +
        bottom.map(function (it) { return cell(it); }).join("") +
        "</div></div>" +
        footHtml(spec)
    );
  }

  function renderGauge(spec) {
    var variant = spec.variant || "percent";
    var value = spec.value == null ? (variant === "score" ? 65 : 50.52) : Number(spec.value);
    var min = spec.min == null ? 0 : Number(spec.min);
    var max = spec.max == null ? 100 : Number(spec.max);
    var t = Math.max(0, Math.min(1, (value - min) / (max - min || 1)));
    var cx = 67;
    var cy = 62;
    var r = 52;
    var svg = "";
    var hint = spec.hint || "";
    var uid = "qdmG" + Math.round(Math.random() * 1e6);
    var semi = semiArc(cx, cy, r);
    var tick = polar(cx, cy, r - 11, t);

    if (variant !== "score") {
      hint = hint || spec.rangeText || "合理范围: ≤60%";
      svg =
        '<path d="' +
        semi +
        '" fill="none" stroke="#E4EAF2" stroke-width="10" stroke-linecap="round" pathLength="100"/>' +
        '<path d="' +
        semi +
        '" fill="none" stroke="#B4C8F5" stroke-width="10" stroke-linecap="round" pathLength="100" stroke-dasharray="' +
        Math.max(2, t * 100).toFixed(2) +
        ' 100"/>' +
        upTick(tick.x, tick.y) +
        '<text x="' +
        cx +
        '" y="52" text-anchor="middle" class="qdm-gauge-score">' +
        fmtNum(value, 2) +
        "%</text>" +
        '<text x="' +
        cx +
        '" y="66" text-anchor="middle" class="qdm-gauge-hint-svg">' +
        esc(hint) +
        "</text>";
      hint = "";
    } else if (variant === "score") {
      hint = hint || spec.rangeText || "舒适区间:56～78";
      svg =
        '<defs><linearGradient id="' +
        uid +
        '" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#B8D4F8"/><stop offset="100%" stop-color="#F5D49A"/></linearGradient></defs>' +
        '<path d="' +
        semi +
        '" fill="none" stroke="url(#' +
        uid +
        ')" stroke-width="10" stroke-linecap="round"/>' +
        upTick(tick.x, tick.y) +
        '<text x="' +
        cx +
        '" y="52" text-anchor="middle"><tspan class="qdm-gauge-score">' +
        fmtNum(value, 0) +
        '</tspan><tspan class="qdm-gauge-unit">分</tspan></text>' +
        '<text x="' +
        cx +
        '" y="66" text-anchor="middle" class="qdm-gauge-hint-svg">' +
        esc(hint) +
        "</text>";
      hint = "";
    }

    return card(
      headHtml(spec) +
        '<div class="qdm-gauge-block" role="img" aria-label="' +
        esc(spec.title || "仪表盘") +
        '">' +
        '<svg class="qdm-gauge" viewBox="0 0 134 88" xmlns="http://www.w3.org/2000/svg">' +
        svg +
        "</svg></div>" +
        (hint ? '<p class="qdm-gauge-hint">' + esc(hint) + "</p>" : "") +
        footHtml(spec),
      "is-narrow"
    );
  }

  function renderRadar(spec) {
    var axes = spec.axes && spec.axes.length
      ? spec.axes
      : [
          { name: "偿债能力", value: 0.84 },
          { name: "财富自由", value: 0.8 },
          { name: "增值能力", value: 0.78 },
          { name: "应急能力", value: 0.8 },
          { name: "储蓄能力", value: 0.82 },
          { name: "保障能力", value: 0.84 }
        ];
    var n = axes.length;
    var cx = 171.5;
    var cy = 122;
    var r = 72;
    function vtx(i, ratio) {
      var ang = -Math.PI / 2 + (i / n) * Math.PI * 2;
      return { x: cx + r * ratio * Math.cos(ang), y: cy + r * ratio * Math.sin(ang) };
    }
    function ring(ratio) {
      return axes
        .map(function (_, i) {
          var p = vtx(i, ratio);
          return p.x.toFixed(1) + "," + p.y.toFixed(1);
        })
        .join(" ");
    }
    var grids = [0.33, 0.66, 1]
      .map(function (ratio) {
        return (
          '<polygon points="' +
          ring(ratio) +
          '" fill="none" stroke="#D8E4F0" stroke-width="1"/>'
        );
      })
      .join("");
    var spokes = axes
      .map(function (_, i) {
        var p = vtx(i, 1);
        return (
          '<line x1="' +
          cx +
          '" y1="' +
          cy +
          '" x2="' +
          p.x.toFixed(1) +
          '" y2="' +
          p.y.toFixed(1) +
          '" stroke="#D8E4F0" stroke-width="1"/>'
        );
      })
      .join("");
    var dataPts = axes.map(function (ax, i) {
      return vtx(i, Math.max(0.08, Math.min(1, Number(ax.value) || 0)));
    });
    var poly = dataPts.map(function (p) { return p.x.toFixed(1) + "," + p.y.toFixed(1); }).join(" ");
    var dots = dataPts
      .map(function (p) {
        return '<circle cx="' + p.x.toFixed(1) + '" cy="' + p.y.toFixed(1) + '" r="3.2" fill="#69B1F4"/>';
      })
      .join("");
    var labelPos = [
      { x: 171.5, y: 22, anchor: "middle" },
      { x: 286, y: 78, anchor: "start" },
      { x: 286, y: 168, anchor: "start" },
      { x: 171.5, y: 228, anchor: "middle" },
      { x: 58, y: 168, anchor: "end" },
      { x: 58, y: 78, anchor: "end" }
    ];
    var labels = axes
      .map(function (ax, i) {
        var lp = labelPos[i] || { x: vtx(i, 1.28).x, y: vtx(i, 1.28).y, anchor: "middle" };
        return (
          '<text x="' +
          lp.x +
          '" y="' +
          lp.y +
          '" text-anchor="' +
          lp.anchor +
          '" class="qdm-radar-label">' +
          esc(ax.name) +
          "</text>"
        );
      })
      .join("");

    return card(
      headHtml(spec) +
        '<svg class="qdm-radar" viewBox="0 0 343 239" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' +
        esc(spec.title || "网状图") +
        '">' +
        grids +
        spokes +
        '<polygon points="' +
        poly +
        '" fill="rgba(105,177,244,0.22)" stroke="#69B1F4" stroke-width="1"/>' +
        dots +
        labels +
        "</svg>" +
        footHtml(spec)
    );
  }

  function corrTone(v) {
    if (v == null || v === "" || v === "--" || v === "—") return { cls: "is-empty", text: "—" };
    var n = Number(v);
    if (isNaN(n)) return { cls: "is-empty", text: String(v) };
    var text = n.toFixed(2);
    if (n >= 0) return { cls: "is-pos", text: text };
    if (n <= -0.6) return { cls: "is-neg-strong", text: text };
    return { cls: "is-neg-soft", text: text };
  }

  function renderCorrelation(spec) {
    var labels = spec.labels && spec.labels.length
      ? spec.labels
      : [
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" },
          { name: "创金合信恒利超短债债", code: "006076" }
        ];
    var cols = spec.columns || 4;
    var demoRow = function (i) {
      var rows = [
        [1, 0.67, -0.43, -0.43],
        [0.67, 1, 0.67, 0.67],
        [-0.43, -0.43, 1, -0.43],
        [-0.78, -0.78, -0.78, 1],
        [-0.43, -0.43, -0.43, -0.43],
        [0.67, 0.67, 0.67, 0.67],
        [-0.43, -0.43, -0.43, -0.43],
        [-0.78, -0.78, -0.78, -0.78],
        [null, null, null, null],
        [-0.43, -0.43, -0.43, -0.43]
      ];
      return rows[i] || rows[rows.length - 1];
    };
    var matrix = spec.matrix || labels.map(function (_, i) { return demoRow(i); });
    var header =
      '<div class="qdm-corr-row">' +
      '<div class="qdm-corr-fund is-blank"></div>' +
      Array.apply(null, { length: cols })
        .map(function (_, i) {
          return '<div class="qdm-corr-col">' + (i + 1) + "</div>";
        })
        .join("") +
      "</div>";
    var rows = labels
      .map(function (lab, i) {
        var cells = (matrix[i] || []).slice(0, cols);
        while (cells.length < cols) cells.push(null);
        return (
          '<div class="qdm-corr-row">' +
          '<div class="qdm-corr-fund"><span class="qdm-corr-idx">' +
          (i + 1) +
          '</span><div class="qdm-corr-meta"><div class="qdm-corr-name">' +
          esc(lab.name) +
          '</div><div class="qdm-corr-code">' +
          esc(lab.code || "") +
          "</div></div></div>" +
          cells
            .map(function (v) {
              var tone = corrTone(v);
              return '<div class="qdm-corr-cell ' + tone.cls + '">' + esc(tone.text) + "</div>";
            })
            .join("") +
          "</div>"
        );
      })
      .join("");
    var dark = spec.variant === "dark";
    return card(
      headHtml(spec) +
        '<div class="qdm-corr" role="table" aria-label="' +
        esc(spec.title || "相关性") +
        '"><div class="qdm-corr-table">' +
        header +
        rows +
        "</div></div>" +
        footHtml(spec),
      dark ? "is-dark" : ""
    );
  }

  var renderers = {
    bidirectional: renderBidirectional,
    column: renderColumn,
    scale: renderScale,
    pie: renderPie,
    treemap: renderTreemap,
    gauge: renderGauge,
    radar: renderRadar,
    correlation: renderCorrelation
  };

  function render(target, spec) {
    var el = resolveEl(target);
    if (!el) throw new Error("QiemanChart.render: 找不到节点");
    spec = spec || {};
    var type = spec.type || "bidirectional";
    var fn = renderers[type];
    if (!fn) throw new Error("QiemanChart.render: 未知 type " + type);
    el.innerHTML = fn(spec);
    return el;
  }

  global.QiemanChart = {
    render: render,
    types: Object.keys(renderers),
    BANDS: BANDS,
    PIE_COLORS: PIE_COLORS
  };
})(typeof window !== "undefined" ? window : this);
