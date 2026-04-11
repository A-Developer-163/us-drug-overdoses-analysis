<!--
   Visualisation Type: Grid Heatmap
   Description: Renders a grid of US states colored by death count. 
   Highlights the top 3 states with specific colors and handles hover interactions.
-->

<script>
 
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- Props ---
  // Expected structure: { state_code: 'TX', death_count: 1000 }
  export let data = []; 

  // --- Local State ---
  let canvas;
  let mouseX = 0;
  let mouseY = 0;
  let hoveredData = null;

  // --- Configuration ---
  const gridSize = 60;
  const padding = 10;

  // --- Reactive Logic ---

  // Calculate the rank (1, 2, 3) for the top 3 states based on death count
  $: top3Map = data
    ? [...data]
        .sort((a, b) => b.death_count - a.death_count)
        .slice(0, 3)
        .reduce((acc, d, i) => {
          acc[d.state_code] = i + 1;
          return acc;
        }, {})
    : {};

  // Automatically redraw when data becomes available or the canvas mounts
  $: if (data && data.length > 0 && canvas) {
    draw();
  }

  // --- Lifecycle ---
  onMount(() => {
    draw();
    window.addEventListener('resize', draw);
    return () => window.removeEventListener('resize', draw);
  });

  // --- Event Handlers ---

  function handleMouseMove(e) {
    const rect = canvas.getBoundingClientRect();
    mouseX = e.clientX - rect.left;
    mouseY = e.clientY - rect.top;

    const cols = Math.max(1, Math.floor(rect.width / gridSize));
    
    // Ignore hover events in the padding area
    if (mouseX < padding || mouseY < padding) {
      hoveredData = null;
      draw();
      return;
    }

    // Determine grid position
    const col = Math.floor((mouseX - padding) / gridSize);
    const row = Math.floor((mouseY - padding) / gridSize);
    const index = row * cols + col;

    // Set hovered data if index is valid
    if (index >= 0 && index < data.length) {
      hoveredData = data[index];
    } else {
      hoveredData = null;
    }
    
    requestAnimationFrame(draw);
  }

  function handleMouseLeave() {
    hoveredData = null;
    requestAnimationFrame(draw);
  }

  // --- Rendering Logic ---

  function draw() {
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    
    // Handle High DPI displays for crisp text
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);
    
    const width = rect.width;
    const height = rect.height;
    
    ctx.clearRect(0, 0, width, height);

    if (!data || data.length === 0) return;

    const maxVal = d3.max(data, d => d.death_count);
    const cols = Math.max(1, Math.floor(width / gridSize));

    // Color Scale: Gradient for standard states
    const colorScale = d3.scaleSequential(d3.interpolateBlues).domain([0, maxVal]);

    // Palette for Top 3 (Tailwind Blue shades)
    const TOP_COLORS = {
      1: '#1E3A8A', // Blue-900
      2: '#3B82F6', // Blue-500
      3: '#93C5FD'  // Blue-300
    };
    const HOVER_BORDER_COLOR = '#F59E0B'; // Amber-500

    // Draw Grid Items
    data.forEach((d, i) => {
      const col = i % cols;
      const row = Math.floor(i / cols);
      
      const x = col * gridSize + padding;
      const y = row * gridSize + padding;
      
      // Stop drawing if outside vertical bounds
      if (y > height) return;

      const rank = top3Map[d.state_code];
      const isHovered = hoveredData === d;

      // 1. Determine Background Color
      if (rank) {
        ctx.fillStyle = TOP_COLORS[rank];
      } else {
        ctx.fillStyle = colorScale(d.death_count);
      }

      ctx.fillRect(x, y, gridSize - 5, gridSize - 5);

      // 2. Draw Borders (Hover or Top 3)
      if (isHovered) {
        ctx.lineWidth = 3;
        ctx.strokeStyle = HOVER_BORDER_COLOR;
        ctx.strokeRect(x, y, gridSize - 5, gridSize - 5);
      } else if (rank) {
        // Subtle border for top states to separate from neighbors
        ctx.lineWidth = 2;
        ctx.strokeStyle = 'rgba(0,0,0,0.2)';
        ctx.strokeRect(x, y, gridSize - 5, gridSize - 5);
      }

      // 3. Draw Text (State Code)
      // Determine text color based on background luminance
      const isDarkBg = rank === 1 || rank === 2 || d.death_count > maxVal * 0.4;
      ctx.fillStyle = isDarkBg ? '#FFF' : '#1F2937'; // White or Gray-800
      
      ctx.font = 'bold 12px sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(d.state_code, x + (gridSize-5)/2, y + (gridSize-5)/2);
    });

    // Draw Tooltip if hovering
    if (hoveredData) {
      drawTooltip(ctx, hoveredData, mouseX, mouseY, width);
    }
  }

  function drawTooltip(ctx, d, x, y, canvasWidth) {
    const tooltipPadding = 8;
    const text = `${d.state_code}: ${d.death_count.toLocaleString()} deaths`;
    
    ctx.font = '12px sans-serif';
    const textMetrics = ctx.measureText(text);
    const boxWidth = textMetrics.width + tooltipPadding * 2;
    const boxHeight = 28;
    
    let toolX = x + 15;
    let toolY = y - 35;

    // Prevent tooltip from going off-screen (Right edge)
    if (toolX + boxWidth > canvasWidth) {
      toolX = x - boxWidth - 10;
    }

    // Tooltip Background
    ctx.fillStyle = 'rgba(31, 41, 55, 0.9)'; // Gray-800 with opacity
    ctx.beginPath();
    ctx.roundRect(toolX, toolY, boxWidth, boxHeight, 4);
    ctx.fill();

    // Tooltip Text
    ctx.fillStyle = '#FFF';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(text, toolX + tooltipPadding, toolY + boxHeight / 2);
  }
</script>

<canvas 
  bind:this={canvas} 
  class="w-full h-[300px]"
  on:mousemove={handleMouseMove}
  on:mouseleave={handleMouseLeave}
></canvas>