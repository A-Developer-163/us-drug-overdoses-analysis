
<!--
/**
     Visualization: Single Metric Donut Chart
     Description: Renders a circular progress indicator to display the highest death count by age group.

-->

<script>
  
  // --- Props ---
  // Expected structure:  { age_group: string, death_count: number }
  export let data = null; 

  let canvas;

  // --- Lifecycle & Reactivity ---
  // Re-render the chart when data is populated and the canvas element is mounted
  $: if (data && data.death_count > 0 && canvas) {
    draw();
  }

  function draw() {
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();

    // --- Canvas Setup (High DPI/Retina Support) ---
    // Scale the canvas resolution to match the display density for crisp text
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);

    const width = rect.width;
    const height = rect.height;
    const centerX = width / 2;
    const centerY = height / 2;
    const radius = Math.min(width, height) / 3;

    // Clear previous frame
    ctx.clearRect(0, 0, width, height);

    // --- Drawing: Background Track ---
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
    ctx.strokeStyle = '#E5E7EB'; 
    ctx.lineWidth = 20;
    ctx.stroke();

    // --- Drawing: Foreground Value ---
    // Represents the "Top" group; always renders a full ring
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
    ctx.strokeStyle = '#4F46E5'; 
    ctx.lineWidth = 20;
    ctx.stroke();

    // --- Drawing: Primary Text (Age Group) ---
    ctx.fillStyle = '#111827'; 
    ctx.font = 'bold 28px sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(data.age_group, centerX, centerY - 12);
    
    // --- Drawing: Secondary Text (Death Count) ---
    ctx.font = '18px sans-serif';
    ctx.fillStyle = '#6B7280'; 
    ctx.fillText(`${data.death_count.toLocaleString()} Deaths`, centerX, centerY + 20);
  }
</script>

<canvas bind:this={canvas} class="w-full h-[250px]"></canvas> 