<!-- 
  Visualization Type: Time Series Area Chart 
  Dependencies: Svelte, D3.js, HTML5 Canvas
-->
<script>
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- Props ---
  // Expects an array of objects: { month: "date-string", death_count: number }
  export let data = [];

  // --- Configuration & State ---
  let canvas;
  const chartColor = '#2563EB'; 
  const margin = { top: 20, right: 20, bottom: 40, left: 50 };
  
  onMount(() => {
    draw();
    window.addEventListener('resize', draw);
    
    // Cleanup listener on destroy
    return () => window.removeEventListener('resize', draw);
  });

  // --- Main Drawing Function ---
  function draw() {
    // Guard clause: Exit if no data or canvas reference
    if (!data || data.length === 0 || !canvas) return;

    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    
    // 1. Handle High-DPI Scaling & Resizing
    const rect = canvas.getBoundingClientRect();
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);

    const width = rect.width;
    const height = rect.height;

    // Clear previous frame
    ctx.clearRect(0, 0, width, height);

    // 2. Define Scales
    const x = d3.scaleTime()
      .domain(d3.extent(data, d => new Date(d.month)))
      .range([margin.left, width - margin.right]);

    const y = d3.scaleLinear()
      .domain([0, d3.max(data, d => d.death_count) || 0]) 
      .range([height - margin.bottom, margin.top]);

    // 3. Shape Generators
    const area = d3.area()
      .x(d => x(new Date(d.month)))
      .y0(height - margin.bottom)
      .y1(d => y(d.death_count))
      .context(ctx);

    const line = d3.line()
      .x(d => x(new Date(d.month)))
      .y(d => y(d.death_count))
      .context(ctx);

    // 4. Draw Area (Gradient Fill)
    ctx.beginPath();
    area(data);
    const gradient = ctx.createLinearGradient(0, margin.top, 0, height - margin.bottom);
    gradient.addColorStop(0, 'rgba(37, 99, 235, 0.5)'); 
    gradient.addColorStop(1, 'rgba(37, 99, 235, 0.0)'); 
    ctx.fillStyle = gradient;
    ctx.fill();

    // 5. Draw Line (Stroke)
    ctx.beginPath();
    line(data);
    ctx.strokeStyle = chartColor;
    ctx.lineWidth = 2;
    ctx.stroke();

    // 6. Render Axes
    drawAxes(ctx, x, y, width, height);
  }

  // --- Helper: Axis Rendering ---
  function drawAxes(ctx, x, y, width, height) {
    const { top, right, bottom, left } = margin;

    // Text Styles
    ctx.fillStyle = '#4B5563'; 
    ctx.font = '12px sans-serif'; 
    ctx.textAlign = 'center';

    // --- X Axis Line ---
    ctx.beginPath();
    ctx.strokeStyle = '#9CA3AF';
    ctx.lineWidth = 1;
    ctx.moveTo(left, height - bottom);
    ctx.lineTo(width - right, height - bottom);
    ctx.stroke();

    // --- Y Axis Line ---
    ctx.beginPath();
    ctx.moveTo(left, top);
    ctx.lineTo(left, height - bottom);
    ctx.stroke();

    // --- X Axis Ticks & Labels ---
    const xTicks = x.ticks(5);
    xTicks.forEach(d => {
      const xPos = x(d);
      ctx.fillText(d3.timeFormat('%b')(d), xPos, height - bottom + 20);
    });

    // --- Y Axis Ticks, Labels & Gridlines ---
    ctx.textAlign = 'right';
    const yTicks = y.ticks(5);
    yTicks.forEach(d => {
      const yPos = y(d);
      
      // Label
      ctx.fillText(d, left - 10, yPos + 4);

      // Gridline
      ctx.save();
      ctx.strokeStyle = '#E5E7EB'; 
      ctx.beginPath();
      ctx.moveTo(left, yPos);
      ctx.lineTo(width - right, yPos);
      ctx.stroke();
      ctx.restore();
    });
  }
</script>

<canvas 
  bind:this={canvas} 
  class="w-full h-[300px] block"
></canvas>