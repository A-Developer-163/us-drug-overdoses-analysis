<!--
  Visualization Type: Waffle Chart (Grid Layout)
  Description: Displays categorical data as a grid of colored tiles.
-->

<script>
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- Props ---
  export let data = [];
  let canvas;
  
  // Size of each individual tile in the grid
  const gridSize = 60; 

  // --- Lifecycle Management ---
  onMount(() => {
    draw();
    window.addEventListener('resize', draw);
    return () => window.removeEventListener('resize', draw);
  });

  // --- Rendering Logic ---
  function draw() {
    // 1. Canvas Setup & High-DPI Scaling
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    
    // Adjust canvas resolution for sharp rendering on retina displays
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);
    
    const width = rect.width;
    const height = rect.height;
    ctx.clearRect(0, 0, width, height);

    // 2. Scales
    const color = d3.scaleSequential(d3.interpolateBlues)
      .domain([0, d3.max(data, d => d.death_count) || 0]);

    // 3. Layout Calculation
    const cols = Math.floor(width / gridSize);
    
    // 4. Draw Elements
    data.forEach((d, i) => {
      const col = i % cols;
      const row = Math.floor(i / cols);
      
      // Calculate position with padding
      const x = col * gridSize + 10;
      const y = row * gridSize + 10;
      
      // Draw Tile Background
      ctx.fillStyle = color(d.death_count);
      ctx.fillRect(x, y, gridSize - 5, gridSize - 5);
      
      // Draw Text Label
      ctx.fillStyle = '#FFF';
      ctx.font = 'bold 12px sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(d.state_code, x + (gridSize-5)/2, y + (gridSize-5)/2 + 4);
    });
  }
</script>

<canvas bind:this={canvas} class="w-full h-[300px]"></canvas>