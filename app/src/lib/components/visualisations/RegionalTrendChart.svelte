<!--
    Visualization: Multi-Line Chart (Time Series) 

-->

<script>
  import { onMount } from 'svelte';
  import * as d3 from 'd3';


  // --- Props ---
  // Expected structure: { month: '2022-01', region: 'Northeast', death_count: 120 }
  export let data = []; 

  // --- STATE & DIMENSIONS ---
  let canvas;
  let width, height;
  const margin = { top: 40, right: 100, bottom: 40, left: 50 };

  // --- REACTIVE DRAW ---
  // Redraw chart whenever data or canvas availability changes
  $: if (data && data.length > 0 && canvas) {
    draw();
  }

  // --- MAIN RENDER FUNCTION ---
  function draw() {
    // Setup Canvas Context & Resolution
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);
    
    width = rect.width;
    height = rect.height;

    // Clear Canvas
    ctx.clearRect(0, 0, width, height);

    // Empty State Handling
    if (!data || data.length === 0) {
      ctx.fillStyle = '#999';
      ctx.textAlign = 'center';
      ctx.font = '16px sans-serif';
      ctx.fillText('No data available for this selection', width / 2, height / 2);
      return; 
    }

    // --- DATA PROCESSING ---
    // Group data by Region for separate lines
    const groupedData = d3.group(data, d => d.region);
    
    // --- SCALES ---
    // X Scale: Time
    const x = d3.scaleTime()
      .domain(d3.extent(data, d => new Date(d.month)))
      .range([margin.left, width - margin.right]);

    // Y Scale: Linear
    const maxCount = d3.max(data, d => d.death_count) || 100;
    const y = d3.scaleLinear()
      .domain([0, maxCount])
      .range([height - margin.bottom, margin.top]);

    // Color Scale: Categorical
    const color = d3.scaleOrdinal()
      .domain(['Northeast', 'Midwest', 'South', 'West', 'Unknown'])
      .range(d3.schemeCategory10);

    // --- RENDER DATA LINES ---
    groupedData.forEach((values, region) => {
      const line = d3.line()
        .x(d => x(new Date(d.month)))
        .y(d => y(d.death_count))
        .curve(d3.curveMonotoneX)
        .context(ctx);

      ctx.beginPath();
      line(values);
      ctx.lineWidth = 2;
      ctx.strokeStyle = color(region);
      ctx.stroke();
    });

    // --- RENDER COMPONENTS ---
    drawAxes(ctx, x, y, margin, width, height);
    drawLegend(ctx, color, width, height, margin);
  }

  // --- AXIS RENDERER ---
  function drawAxes(ctx, x, y, margin, w, h) {
    ctx.beginPath();
    ctx.strokeStyle = '#E5E7EB';
    ctx.fillStyle = '#6B7280';
    ctx.font = '10px sans-serif';
    ctx.textAlign = 'center';

    // X Axis Labels
    x.ticks(6).forEach(d => {
      ctx.fillText(d3.timeFormat('%b')(d), x(d), h - margin.bottom + 15);
    });

    // Y Axis Gridlines & Labels
    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    y.ticks(5).forEach(d => {
      ctx.beginPath();
      ctx.moveTo(margin.left, y(d));
      ctx.lineTo(w - margin.right, y(d));
      ctx.stroke();
      ctx.fillText(d, margin.left - 5, y(d));
    });
  }

  // --- LEGEND RENDERER ---
  function drawLegend(ctx, color, w, h, margin) {
    const regions = color.domain();
    const legendX = w - margin.right + 10;
    let legendY = margin.top;

    regions.forEach(region => {
      // Draw Color Indicator
      ctx.beginPath();
      ctx.arc(legendX, legendY, 5, 0, 2 * Math.PI);
      ctx.fillStyle = color(region);
      ctx.fill();

      // Draw Region Label
      ctx.fillStyle = '#374151';
      ctx.textAlign = 'left';
      ctx.textBaseline = 'middle';
      ctx.font = '12px sans-serif';
      ctx.fillText(region, legendX + 10, legendY);

      legendY += 20;
    });
  }
</script>

<canvas bind:this={canvas} class="w-full h-[350px]"></canvas>