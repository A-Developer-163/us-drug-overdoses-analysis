<!-- 
    Visualization: Horizontal Bar Chart 
 -->
<script>
  import * as d3 from 'd3';

   // --- Props ---
  // Expected structure: { substance_name: 'String', occurrence_count: Number }
  export let data = []; 
  let canvas;

  // --- Reactive Statement ---
  // Redraw chart whenever 'data' updates and canvas is available
  $: if (data && data.length > 0 && canvas) {
    draw();
  }

  function draw() {
    // --- Canvas Setup & High-DPI Handling ---
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();

    // Adjust canvas resolution for sharp rendering on retina displays
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);

    const width = rect.width;
    const height = rect.height;

    // --- Dimensions & Layout ---
    const margin = { top: 20, right: 50, bottom: 10, left: 130 };

    // Clear previous drawing
    ctx.clearRect(0, 0, width, height);

    // --- D3 Scales Configuration ---
    const y = d3.scaleBand()
      .domain(data.map(d => d.substance_name))
      .range([margin.top, height - margin.bottom])
      .padding(0.2);

    const x = d3.scaleLinear()
      .domain([0, d3.max(data, d => d.occurrence_count)])
      .range([margin.left, width - margin.right]);

    // --- Rendering ---
    data.forEach(d => {
      const yPos = y(d.substance_name);
      const barHeight = y.bandwidth();

      // 1. Draw Bar
      ctx.fillStyle = '#3B82F6'; 
      ctx.fillRect(margin.left, yPos, x(d.occurrence_count) - margin.left, barHeight);

      // 2. Draw Y-Axis Label (Substance Name)
      ctx.fillStyle = '#374151'; 
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      ctx.font = '12px sans-serif';
      ctx.fillText(d.substance_name, margin.left - 10, yPos + barHeight / 2);

      // 3. Draw Value Label (Occurrence Count)
      ctx.fillStyle = '#6B7280'; 
      ctx.textAlign = 'left';
      ctx.fillText(d.occurrence_count.toLocaleString(), x(d.occurrence_count) + 5, yPos + barHeight / 2);
    });
  }
</script>


<canvas 
  bind:this={canvas} 
  class="w-full h-[250px]"
></canvas>