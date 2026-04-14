<!--
  Visualization Type: Time Series Area Chart 
  Dependencies: D3.js (Scales), HTML5 Canvas (Rendering)
-->
  
<script>
  

  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- State & Props ---
  export let data = [];

  let canvas;
  let width, height;
  const margin = { top: 20, right: 20, bottom: 40, left: 50 };

  // --- Lifecycle & Reactive Logic ---
  // Redraw chart when data is available or the canvas element mounts
  $: if (data && data.length > 0 && canvas) {
    draw();
  }

  function draw() {
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;

    // --- 1. Canvas Setup & Resizing ---
    const rect = canvas.getBoundingClientRect();
    
    // Handle High-DPI displays (Retina) for sharp text/lines
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);
    
    width = rect.width;
    height = rect.height;
    
    ctx.clearRect(0, 0, width, height);

    if (!data || data.length === 0) return;

    // --- 2. Data Preparation ---
    // Sort chronologically to ensure the line draws correctly left-to-right
    const sortedData = [...data].sort((a, b) => new Date(a.month) - new Date(b.month));

    // --- 3. Scale Configuration ---
    const x = d3.scaleTime()
      .domain(d3.extent(sortedData, d => new Date(d.month)))
      .range([margin.left, width - margin.right]);

    const y = d3.scaleLinear()
      .domain([0, d3.max(sortedData, d => d.death_count)])
      .range([height - margin.bottom, margin.top]);

    // --- 4. Generators ---
    // Area Generator (Fill)
    const area = d3.area()
      .x(d => x(new Date(d.month)))
      .y0(height - margin.bottom)
      .y1(d => y(d.death_count))
      .context(ctx);

    // Line Generator (Stroke)
    const line = d3.line()
      .x(d => x(new Date(d.month)))
      .y(d => y(d.death_count))
      .context(ctx);

    // --- 5. Render Data Layer ---
    
    // Draw Area
    ctx.beginPath();
    area(sortedData);
   
    ctx.fillStyle = "rgba(59, 130, 246, 0.2)"; 
    ctx.fill();

    // Draw Line on top
    ctx.beginPath();
    line(sortedData);
    ctx.lineWidth = 2;
    ctx.strokeStyle = "#2563eb"; 
    ctx.stroke();

    // --- 6. Render Axes Layer ---
    drawAxes(ctx, x, y, margin, width, height);
  }

  function drawAxes(ctx, x, y, margin, w, h) {
    // --- Gridlines (Y-Axis) ---
    const yAxisTicks = y.ticks(5);
    
    ctx.textAlign = "right";
    ctx.font = "10px sans-serif";
    ctx.strokeStyle = "#e5e7eb"; 
    ctx.lineWidth = 1;

    yAxisTicks.forEach(tick => {
      // Draw horizontal gridline
      ctx.beginPath();
      ctx.moveTo(margin.left, y(tick));
      ctx.lineTo(w - margin.right, y(tick));
      ctx.stroke();

      // Draw Tick Label
      ctx.fillStyle = "#6b7280"; 
      ctx.fillText(tick, margin.left - 10, y(tick) + 3);
    });

    // --- Axis Lines ---
    ctx.lineWidth = 1;
    ctx.strokeStyle = "#9ca3af"; 

    // Y-Axis Line
    ctx.beginPath();
    ctx.moveTo(margin.left, margin.top);
    ctx.lineTo(margin.left, h - margin.bottom);
    ctx.stroke();

    // X-Axis Line
    ctx.beginPath();
    ctx.moveTo(margin.left, h - margin.bottom);
    ctx.lineTo(w - margin.right, h - margin.bottom);
    ctx.stroke();
  }
</script>


<canvas 
  bind:this={canvas} 
  class="block w-full h-[300px]"
></canvas>