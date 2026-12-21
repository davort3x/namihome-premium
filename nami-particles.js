/* ==========================================================================
   Nami Home — Lazy-Loaded 3D Architectural Pure Hairlines Portal (Option B)
   Zero dependencies, ~1.8 KB gzipped, loaded on-demand below the fold via
   IntersectionObserver so initial PageSpeed remains 100/100 Mobile & Desktop.
   ========================================================================== */
(function () {
  if (window.__namiParticlesLoaded) return;
  window.__namiParticlesLoaded = true;

  // Exact Nami Home logo arch geometry measured from logo-mark-light.png (144x260, R=64)
  var S = 1 / 118;
  var CX = 71.5;
  var CY = 130;

  function norm(x, y) {
    return [(x - CX) * S, -(y - CY) * S];
  }

  function arcPts(cx, cy, r, a0, a1, steps) {
    var out = [];
    for (var i = 0; i <= steps; i++) {
      var a = a0 + (a1 - a0) * (i / steps);
      out.push(norm(cx + Math.cos(a) * r, cy + Math.sin(a) * r));
    }
    return out;
  }

  var archTL = arcPts(67, 67, 64, Math.PI, Math.PI * 1.5, 24)
    .concat([norm(67, 89)])
    .concat(arcPts(3, 89, 64, 0, Math.PI * 0.5, 24))
    .concat([norm(3, 67)]);

  var archTR = [norm(76, 25)]
    .concat(arcPts(76, 89, 64, -Math.PI * 0.5, 0, 24))
    .concat([norm(140, 153)])
    .concat(arcPts(140, 89, 64, Math.PI * 0.5, Math.PI, 24))
    .concat([norm(76, 25)]);

  var archBL = [norm(3, 162)]
    .concat(arcPts(3, 226, 64, -Math.PI * 0.5, 0, 24))
    .concat([norm(67, 256), norm(3, 256), norm(3, 162)]);

  var archBR = arcPts(140, 226, 64, Math.PI, Math.PI * 1.5, 24)
    .concat([norm(140, 256), norm(76, 256), norm(76, 226)]);

  var ARCHES = [archTL, archTR, archBL, archBR];
  var RIB_STOPS = [0, 8, 16, 24, 32, 40, 48];
  var reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function easeOutCubic(t) {
    var c = Math.max(0, Math.min(1, t));
    return 1 - Math.pow(1 - c, 3);
  }

  function mountCanvas(canvas) {
    if (canvas.__namiMounted) return;
    canvas.__namiMounted = true;

    var ctx = canvas.getContext("2d");
    if (!ctx) return;

    var host = canvas.closest("section") || canvas.parentElement;
    var W = 0, H = 0, dpr = 1;
    var mouseX = 0, mouseY = 0, sMouseX = 0, sMouseY = 0;
    var mousePxX = -9999, mousePxY = -9999;
    var mouseActive = 0, targetMouseActive = 0;
    var visible = false;
    var rafId = 0;
    var drawStart = 0;

    function resize() {
      var rect = host.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      var isMobile = window.innerWidth < 768;
      dpr = Math.min(window.devicePixelRatio || 1, isMobile ? 1.5 : 2);
      W = rect.width;
      H = rect.height;
      canvas.width = Math.max(1, Math.floor(W * dpr));
      canvas.height = Math.max(1, Math.floor(H * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    function project(x, y, z, yaw, pitch, scale) {
      var cy = Math.cos(yaw), sy = Math.sin(yaw);
      var x1 = x * cy + z * sy;
      var z1 = -x * sy + z * cy;
      var cx = Math.cos(pitch), sx = Math.sin(pitch);
      var y2 = y * cx - z1 * sx;
      var z2 = y * sx + z1 * cx;
      var cam = 4.2;
      var persp = cam / (cam - z2);
      return [W * 0.5 + x1 * scale * persp, H * 0.5 - y2 * scale * persp];
    }

    function strokePoly3D(pts, z, yaw, pitch, scale, progress, color, width) {
      if (progress <= 0) return;
      var total = pts.length - 1;
      var exact = total * Math.min(1, progress);
      var count = Math.floor(exact);
      var frac = exact - count;

      ctx.beginPath();
      var p0 = project(pts[0][0], pts[0][1], z, yaw, pitch, scale);
      ctx.moveTo(p0[0], p0[1]);
      for (var i = 1; i <= count; i++) {
        var p = project(pts[i][0], pts[i][1], z, yaw, pitch, scale);
        ctx.lineTo(p[0], p[1]);
      }
      if (count < total && frac > 0.001) {
        var a = pts[count], b = pts[count + 1];
        var pm = project(a[0] + (b[0] - a[0]) * frac, a[1] + (b[1] - a[1]) * frac, z, yaw, pitch, scale);
        ctx.lineTo(pm[0], pm[1]);
      }
      ctx.strokeStyle = color;
      ctx.lineWidth = width;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.stroke();
    }

    function drawFrame(now) {
      if (!W || !H) return;
      var t = now * 0.001;
      var elapsed = reducedMotion ? 10 : (now - drawStart) * 0.001;

      sMouseX += (mouseX - sMouseX) * 0.06;
      sMouseY += (mouseY - sMouseY) * 0.06;
      mouseActive += (targetMouseActive - mouseActive) * 0.06;

      var yaw = reducedMotion ? 0.14 : Math.sin(t * 0.36) * 0.15 + sMouseX * 0.22 * mouseActive;
      var pitch = reducedMotion ? 0.04 : Math.cos(t * 0.26) * 0.055 - sMouseY * 0.12 * mouseActive;
      var scale = Math.min(W * 0.34, H * 0.36);
      var depth = 0.18;

      ctx.clearRect(0, 0, W, H);

      // Subtle localized brass light-sweep under cursor
      if (!reducedMotion && mouseActive > 0.01) {
        var grad = ctx.createRadialGradient(mousePxX, mousePxY, 0, mousePxX, mousePxY, 190);
        grad.addColorStop(0, "rgba(212, 191, 162, " + (0.08 * mouseActive).toFixed(3) + ")");
        grad.addColorStop(1, "rgba(212, 191, 162, 0)");
        ctx.fillStyle = grad;
        ctx.fillRect(0, 0, W, H);
      }

      var pBack = easeOutCubic((elapsed - 0.1) / 1.25);
      var pFront = easeOutCubic((elapsed - 0.24) / 1.35);
      var pRibs = easeOutCubic((elapsed - 0.75) / 0.8);

      // 1. Back face wireframe
      for (var i = 0; i < ARCHES.length; i++) {
        strokePoly3D(ARCHES[i], -depth, yaw, pitch, scale, pBack, "rgba(184, 155, 118, 0.26)", 0.9);
      }

      // 2. 3D extrusion depth ribs
      if (pRibs > 0.01) {
        ctx.strokeStyle = "rgba(184, 155, 118, " + (0.24 * pRibs).toFixed(3) + ")";
        ctx.lineWidth = 0.85;
        for (var j = 0; j < ARCHES.length; j++) {
          var arch = ARCHES[j];
          for (var k = 0; k < RIB_STOPS.length; k++) {
            var idx = RIB_STOPS[k];
            if (idx >= arch.length) continue;
            var pt = arch[idx];
            var pA = project(pt[0], pt[1], -depth, yaw, pitch, scale);
            var pB = project(pt[0], pt[1], -depth + 2 * depth * pRibs, yaw, pitch, scale);
            ctx.beginPath();
            ctx.moveTo(pA[0], pA[1]);
            ctx.lineTo(pB[0], pB[1]);
            ctx.stroke();
          }
        }
      }

      // 3. Crisp front face architectural hairlines
      for (var m = 0; m < ARCHES.length; m++) {
        strokePoly3D(ARCHES[m], depth, yaw, pitch, scale, pFront, "rgba(228, 216, 198, 0.52)", 1.3);
      }
    }

    function loop(now) {
      if (!visible) { rafId = 0; return; }
      drawFrame(now);
      if (!reducedMotion) rafId = requestAnimationFrame(loop);
    }

    if (host && !reducedMotion) {
      host.addEventListener("pointermove", function (e) {
        var rect = host.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        mousePxX = e.clientX - rect.left;
        mousePxY = e.clientY - rect.top;
        mouseX = (mousePxX / rect.width) * 2 - 1;
        mouseY = (mousePxY / rect.height) * 2 - 1;
        targetMouseActive = 1;
      }, { passive: true });
      host.addEventListener("pointerleave", function () {
        targetMouseActive = 0;
      });
    }

    resize();
    window.addEventListener("resize", function () {
      resize();
      if (visible && reducedMotion) drawFrame(performance.now());
    }, { passive: true });

    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          visible = entry.isIntersecting;
          if (visible) {
            resize();
            if (!drawStart) drawStart = performance.now();
            canvas.classList.add("is-ready");
            if (!rafId) rafId = requestAnimationFrame(loop);
          } else if (rafId) {
            cancelAnimationFrame(rafId);
            rafId = 0;
          }
        });
      }, { rootMargin: "100px" });
      io.observe(canvas);
    } else {
      visible = true;
      drawStart = performance.now();
      canvas.classList.add("is-ready");
      rafId = requestAnimationFrame(loop);
    }
  }

  window.initNamiParticles = function () {
    var nodes = document.querySelectorAll("canvas[data-nami-particles]");
    for (var i = 0; i < nodes.length; i++) mountCanvas(nodes[i]);
  };

  window.initNamiParticles();
})();
