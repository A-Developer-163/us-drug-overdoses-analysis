<!-- 
  Visualization: Multi-Line Time Series Chart 
  Description: Displays death count trends over time grouped by region using HTML5 Canvas and D3.js.
-->

<script>
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- Configuration ---
  const VISUALIZATION_TYPE = 'Time Series: Multi-Line Chart';
  const margin = { top: 40, right: 100, bottom: 40, left: 50 };

  // --- Props ---
  // Expects an array of objects: { month: '2022-01', region: 'Northeast', death_count: 120 }
  export let data = []; 


  // --- State ---
  let canvas;
  let width, height;

  // --- Lifecycle & Reactivity ---
  
  // Reactive: Trigger redraw when data is available and canvas is ready
  $: if (data && data.length > 0 && canvas) {
    draw();
  }

  function draw() {
    // --- 1. Canvas Setup & High DPI Scaling ---
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    
    // Set actual canvas size accounting for pixel ratio
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    
    // Normalize coordinate system to match CSS size
    ctx.scale(dpr, dpr);
    
    // Update layout dimensions
    width = rect.width;
    height = rect.height;
    
    // Clear previous frame
    ctx.clearRect(0, 0, width, height);

    // --- 2. Data Processing ---
    // Group data entries by region for distinct lines
    const groupedData = d3.group(data, d => d.region);
    
    // --- 3. Scale Configuration ---
    
    // X Scale: Time
    const x = d3.scaleTime()
      .domain(d3.extent(data, d => new Date(d.month)))
      .range([margin.left, width - margin.right]);

    // Y Scale: Linear
    const y = d3.scaleLinear()
      .domain([0, d3.max(data, d => d.death_count)])
      .range([height - margin.bottom, margin.top]);

    // Color Scale: Categorical for Regions
    const color = d3.scaleOrdinal()
      .domain(['Northeast', 'Midwest', 'South', 'West'])
      .range(d3.schemeCategory10);

    // --- 4. Rendering Data Lines ---
    groupedData.forEach((values, region) => {
      // Define the line generator
      const line = d3.line()
        .x(d => x(new Date(d.month)))
        .y(d => y(d.death_count))
        .curve(d3.curveMonotoneX) 
        .context(ctx);

      // Draw path
      ctx.beginPath();
      line(values);
      ctx.lineWidth = 2;
      ctx.strokeStyle = color(region);
      ctx.stroke();
    });

    // --- 5. Rendering Axes ---
    drawAxes(ctx, x, y, margin, width, height);

    // --- 6. Rendering Legend ---
    drawLegend(ctx, color, width, height, margin);
  }

  // Helper: Draws X-axis labels and Y-axis gridlines

  function drawAxes(ctx, x, y, margin, w, h) {
    ctx.beginPath();
    ctx.strokeStyle = '#E5E7EB'; 
    ctx.fillStyle = '#6B7280';   
    ctx.font = '10px sans-serif';

    // X Axis Labels (Months)
    ctx.textAlign = 'center';
    x.ticks(6).forEach(d => {
      ctx.fillText(d3.timeFormat('%b')(d), x(d), h - margin.bottom + 15);
    });

    // Y Axis Gridlines & Labels
    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    y.ticks(5).forEach(d => {
      // Gridline
      ctx.beginPath();
      ctx.moveTo(margin.left, y(d));
      ctx.lineTo(w - margin.right, y(d));
      ctx.stroke();
      
      // Label
      ctx.fillText(d, margin.left - 5, y(d));
    });
  }

  // Helper: Draws the color legend on the right side
   
  function drawLegend(ctx, color, w, h, margin) {
    const regions = color.domain();
    const legendX = w - margin.right + 10;
    let legendY = margin.top;

    regions.forEach(region => {
      // Draw Color Circle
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

      // Increment vertical position for next item
      legendY += 20;
    });
  }
</script>


<canvas 
  bind:this={canvas} 
  class="w-full h-[350px]"
></canvas>