<!--
  Visualization Type: Bar Chart 
  Description: Displays death counts per season using HTML5 Canvas. 

-->

<script>
  
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

   // --- Props ---
  // Expected structure: [{ season, death_count }
  export let data = []; 

  let canvas;
  let hoveredData = null;
  let xScale, yScale; // Store scales to use in mouse events

  onMount(() => {
    draw();
    window.addEventListener('resize', draw);
    return () => window.removeEventListener('resize', draw);
  });

  function draw() {
    if (!data.length) return;

    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    
    // --- Canvas Setup ---
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);
    
    const width = rect.width;
    const height = rect.height;
    const margin = { top: 30, right: 20, bottom: 30, left: 40 };

    ctx.clearRect(0, 0, width, height);

    // --- Scale Configuration ---
    xScale = d3.scaleBand()
      .domain(data.map(d => d.season))
      .range([margin.left, width - margin.right])
      .padding(0.2);

    yScale = d3.scaleLinear()
      .domain([0, d3.max(data, d => d.death_count)])
      .range([height - margin.bottom, margin.top]);

    const maxDeath = d3.max(data, d => d.death_count);

    // --- Render Bars & Labels ---
    data.forEach(d => {
      const barX = xScale(d.season);
      const barY = yScale(d.death_count);
      const barHeight = yScale(0) - yScale(d.death_count);
      
      // Highlight bar with max value
      ctx.fillStyle = d.death_count === maxDeath ? '#00008B' : '#6366F1'; // Dark Blue vs Indigo
      ctx.fillRect(barX, barY, xScale.bandwidth(), barHeight);
      
      // Draw X-Axis Labels
      ctx.fillStyle = '#374151'; 
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      ctx.font = '12px sans-serif';
      ctx.fillText(d.season, barX + xScale.bandwidth()/2, height - margin.bottom + 8);
    });

    // --- Render Tooltip ---
    if (hoveredData) {
      const d = hoveredData;
      const cx = xScale(d.season) + xScale.bandwidth() / 2;
      const cy = yScale(d.death_count);
      
      const text = d.death_count.toString();
      ctx.font = 'bold 12px sans-serif';
      const textWidth = ctx.measureText(text).width;
      const boxPadding = 6;
      const boxHeight = 24;

      // Tooltip Background
      ctx.fillStyle = 'rgba(0, 0, 0, 0.8)';
      ctx.fillRect(
        cx - textWidth / 2 - boxPadding, 
        cy - boxHeight - 8, 
        textWidth + (boxPadding * 2), 
        boxHeight
      );

      // Tooltip Text
      ctx.fillStyle = '#ffffff';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(text, cx, cy - boxHeight / 2 - 8);
    }
  }

  // --- Event Handlers ---
  function handleMouseMove(e) {
    if (!xScale) return;
    const rect = canvas.getBoundingClientRect();
    const mouseX = e.clientX - rect.left;

    // Determine which bar is hovered based on X coordinates
    const d = data.find(item => {
      const xStart = xScale(item.season);
      const xEnd = xStart + xScale.bandwidth();
      return mouseX >= xStart && mouseX <= xEnd;
    });

    if (d !== hoveredData) {
      hoveredData = d;
      requestAnimationFrame(draw);
    }
  }

  function handleMouseLeave() {
    if (hoveredData) {
      hoveredData = null;
      requestAnimationFrame(draw);
    }
  }
</script>

<canvas 
  bind:this={canvas} 
  class="w-full h-[250px]"
  on:mousemove={handleMouseMove}
  on:mouseleave={handleMouseLeave}
></canvas>