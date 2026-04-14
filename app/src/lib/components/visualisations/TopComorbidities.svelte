

<!--

   Visualization: Treemap
   Description: Renders a hierarchical tree map of comorbidity frequencies.
-->

<script>
  
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- Props: Data Input ---
  // Expects an array of objects with comorbidity_condition and frequency
  export let data = [];

  let canvas;

  onMount(() => {
    // --- Lifecycle: Mount & Resize ---
    // Initialize drawing and handle window resizing
    draw();
    window.addEventListener('resize', draw);
    return () => window.removeEventListener('resize', draw);
  });

  function draw() {
    // --- Setup: Canvas & Scaling ---
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();

    // --- Step: Adjust Resolution ---
    // Adjust canvas resolution for high-DPI displays
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);

    const width = rect.width;
    const height = rect.height;

    ctx.clearRect(0, 0, width, height);

    // --- Data: Hierarchy & Layout ---
    const root = d3.hierarchy({ children: data })
      .sum(d => d.frequency)
      .sort((a, b) => b.value - a.value);

    const treemap = d3.treemap()
      .size([width, height])
      .padding(2)
      .round(true);

    treemap(root);
    const leaves = root.leaves();
    const color = d3.scaleOrdinal(d3.schemeTableau10);

    // --- Helper: Text Wrapping ---
    function getLines(ctx, text, maxWidth) {
      const words = text.split(' ');
      const lines = [];
      let currentLine = words[0];

      for (let i = 1; i < words.length; i++) {
        const word = words[i];
        const width = ctx.measureText(currentLine + " " + word).width;
        if (width < maxWidth) {
          currentLine += " " + word;
        } else {
          lines.push(currentLine);
          currentLine = word;
        }
      }
      lines.push(currentLine);
      return lines;
    }

    // --- Drawing: Nodes ---
    leaves.forEach(leaf => {
      const d = leaf.data;
      const boxW = leaf.x1 - leaf.x0;
      const boxH = leaf.y1 - leaf.y0;

      // --- Drawing: Tile Background ---
      ctx.fillStyle = color(d.comorbidity_condition);
      ctx.fillRect(leaf.x0, leaf.y0, boxW, boxH);

      // --- Drawing: Text Content ---
      // Draw Text Content (if box is large enough)
      if (boxW > 50 && boxH > 30) {
        const cx = leaf.x0 + boxW / 2;
        const cy = leaf.y0 + boxH / 2;

        // --- Config: Text Styles ---
        // Text Configuration
        ctx.fillStyle = '#d1d5db';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        
        const titleFont = 'bold 12px sans-serif';
        const freqFont = '12px sans-serif';
        const lineHeight = 14;
        const paddingX = 6;
        const gap = 4;

        // --- Calculation: Layout Metrics ---
        // Calculate Layout
        ctx.font = titleFont;
        const maxWidth = boxW - (paddingX * 2);
        const lines = getLines(ctx, d.comorbidity_condition, maxWidth);
        
        const textBlockHeight = lines.length * lineHeight;
        
        ctx.font = freqFont;
        const freqWidth = ctx.measureText(d.frequency).width; 
        
        const totalContentHeight = textBlockHeight + gap + lineHeight;
        let currentY = cy - (totalContentHeight / 2);

        // --- Drawing: Title Lines ---
        // Draw Title Lines
        ctx.font = titleFont;
        lines.forEach((line) => {
          ctx.fillText(line, cx, currentY);
          currentY += lineHeight;
        });

        // --- Drawing: Frequency ---
        // Draw Frequency
        ctx.font = freqFont;
        ctx.fillText(d.frequency, cx, currentY + gap);
      }
    });
  }
</script>

<canvas 
  bind:this={canvas} 
  class="w-full h-[400px] block bg-white rounded-lg shadow-sm border border-gray-200"
></canvas>