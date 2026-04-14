<!--
  Visualization: Packed Bubble Chart
  Description: Renders hierarchical data as circles, sized by combination count.
-->

<script>
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- Props ---
  // Expected structure: { drug_1: string, drug_2: string, combination_count: number }
  export let data = [];

  // --- State ---
  let canvas;

  // --- Lifecycle ---
  onMount(() => {
    draw();
    window.addEventListener('resize', draw);
    return () => window.removeEventListener('resize', draw);
  });

  // --- Drawing Logic ---
  function draw() {
    // 1. Setup Canvas & Context (HiDPI support)
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();

    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);

    const width = rect.width;
    const height = rect.height;

    ctx.clearRect(0, 0, width, height);

    // 2. Data Preparation
    // Create hierarchy and calculate layout using D3 Pack
    const root = d3.hierarchy({ children: data })
      .sum(d => d.combination_count);

    const pack = d3.pack()
      .size([width, height])
      .padding(10);

    const nodes = pack(root).leaves();

    // 3. Rendering Configuration
    const colorScale = d3.scaleOrdinal(d3.schemePaired);

    // 4. Render Nodes
    nodes.forEach(node => {
      const d = node.data;

      // Draw Bubble Circle
      ctx.beginPath();
      ctx.arc(node.x, node.y, node.r, 0, 2 * Math.PI);
      ctx.fillStyle = colorScale(d.drug_1);
      ctx.fill();
      
      // Draw Border
      ctx.strokeStyle = '#FFF';
      ctx.lineWidth = 2;
      ctx.stroke();

      // Draw Labels
      ctx.fillStyle = '#FFF';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';

      // Only render text if the bubble is large enough
      if (node.r > 20) {
        // Drug Names
        ctx.font = '10px sans-serif';
        ctx.fillText(`${d.drug_1}`, node.x, node.y - 7);
        ctx.fillText(`+ ${d.drug_2}`, node.x, node.y + 7);

        // Count
        ctx.font = 'bold 12px sans-serif';
        ctx.fillText(d.combination_count, node.x, node.y + 20);
      }
    });
  }
</script>

<canvas bind:this={canvas} class="w-full h-[400px]"></canvas>