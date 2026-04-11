<!-- 
  Visualization: Bubble Chart (D3 Pack) 
 -->
<script>
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  
  // --- Props ---
  // Expects an array of objects: { drug_1: 'String', drug_2: 'String', combination_count: Number }
  export let data = []; 

  let canvas;

  // Re-run draw function when data updates
  $: if (data && data.length > 0 && canvas) {
    draw();
  }

  function draw() {
    // --- 1. Setup Canvas & DPI Scaling ---
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);
    
    const width = rect.width;
    const height = rect.height;
    ctx.clearRect(0, 0, width, height);

    // --- 2. Calculate Layout (D3 Pack) ---
    const root = d3.hierarchy({ children: data })
      .sum(d => d.combination_count)
      .sort((a, b) => b.value - a.value);

    const pack = d3.pack()
      .size([width, height])
      .padding(15);

    const nodes = pack(root).leaves();

    // --- 3. Define Scales ---
    const maxCount = d3.max(data, d => d.combination_count);
    const colorScale = d3.scaleSequential(d3.interpolateBlues).domain([0, maxCount]);

    // --- 4. Render Nodes ---
    nodes.forEach(node => {
      const d = node.data;
      
      // Draw Bubble Circle
      ctx.beginPath();
      ctx.arc(node.x, node.y, node.r, 0, 2 * Math.PI);
      ctx.fillStyle = colorScale(d.combination_count);
      ctx.fill();
      
      // Add Stroke
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 4;
      ctx.stroke();

      // Determine Text Color (Contrast)
      // Darker bubbles (high value) get white text; lighter bubbles get dark text
      const isHighValue = d.combination_count > (maxCount * 0.4);
      const colorPrimary = isHighValue ? '#ffffff' : '#1e293b'; 
      const colorSecondary = isHighValue ? '#e2e8f0' : '#475569';

      // Render Labels (only if bubble is large enough)
      if (node.r > 25) {
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        
        // Drug 1
        ctx.fillStyle = colorPrimary;
        ctx.font = '600 12px system-ui, sans-serif';
        ctx.fillText(d.drug_1, node.x, node.y - 10);
        
        // Drug 2
        ctx.fillStyle = colorSecondary;
        ctx.font = '11px system-ui, sans-serif';
        ctx.fillText(`+ ${d.drug_2}`, node.x, node.y + 4);
        
        // Count
        ctx.font = '10px system-ui, sans-serif';
        ctx.fillText(d.combination_count.toLocaleString(), node.x, node.y + 18);
      }
    });
  }
</script>

<!-- Container -->
<div class="w-full h-[500px] rounded-xl bg-gray-50 p-6 border border-gray-200 shadow-sm overflow-hidden">
  <canvas 
    bind:this={canvas} 
    class="w-full h-full block"
  ></canvas>
</div>