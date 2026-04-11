<!-- 
  Visualization Type: Heatmap 
  Description: Displays average drug count per fatality across Race and Sex dimensions.
-->
<script>
  import { onMount } from 'svelte';
  import * as d3 from 'd3';

  // --- Props ---
  // Expects an array of objects: { race_name, sex, avg_drugs_per_fatality }
  export let data = []; 

  let canvas;

  // --- Reactive Watcher ---
  // Triggers a redraw whenever data is updated or the canvas becomes available
  $: if (data && data.length > 0 && canvas) {
    requestAnimationFrame(draw);
  }

  function draw() {
    // --- Guard Clause ---
    // Prevents errors if the component unmounts or canvas isn't ready
    if (!canvas) return; 

    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    
    // --- Canvas Setup & High DPI Handling ---
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);
    
    const width = rect.width;
    const height = rect.height;
    const margin = { top: 40, right: 20, bottom: 40, left: 70 };

    ctx.clearRect(0, 0, width, height);

    // --- Data Cleaning ---
    // Filter out entries with missing values
    const validData = data.filter(d => d.avg_drugs_per_fatality != null);

    if (validData.length === 0) {
      ctx.fillStyle = '#9CA3AF'; 
      ctx.textAlign = 'center';
      ctx.fillText('No polysubstance data available', width / 2, height / 2);
      return;
    }

    // --- Scale Configuration ---
    // 1. X Axis: Sex
    // 2. Y Axis: Race
    // 3. Color: Sequential scale based on drug count
    const races = [...new Set(data.map(d => d.race_name))];
    const sexes = [...new Set(data.map(d => d.sex))];

    const x = d3.scaleBand()
      .domain(sexes)
      .range([margin.left, width - margin.right])
      .padding(0.1);

    const y = d3.scaleBand()
      .domain(races)
      .range([margin.top, height - margin.bottom])
      .padding(0.1);

    const maxDrugs = d3.max(validData, d => Number(d.avg_drugs_per_fatality));
    
    const color = d3.scaleSequential(d3.interpolateOranges)
      .domain([1, maxDrugs]); 

    // --- Rendering Cells ---
    data.forEach(d => {
      const value = d.avg_drugs_per_fatality;
      
      // Fill Cell (Default to gray-200 if empty)
      ctx.fillStyle = value ? color(value) : '#E5E7EB'; 
      ctx.fillRect(x(d.sex), y(d.race_name), x.bandwidth(), y.bandwidth());
      
      // Draw Value Text
      if (value) {
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.font = '12px sans-serif';
        
        const numberValue = Number(value);
        ctx.fillStyle = numberValue > maxDrugs * 0.6 ? '#FFF' : '#000';
        ctx.fillText(numberValue.toFixed(1), x(d.sex) + x.bandwidth()/2, y(d.race_name) + y.bandwidth()/2);
      }
    });

    // --- Rendering Axis Labels ---
    ctx.fillStyle = '#374151'; 
    
    // X Labels (Bottom)
    ctx.textAlign = 'center';
    sexes.forEach(s => ctx.fillText(s, x(s) + x.bandwidth()/2, height - 10));
    
    // Y Labels (Left)
    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    races.forEach(r => ctx.fillText(r, margin.left - 10, y(r) + y.bandwidth()/2));
  }
</script>

<canvas bind:this={canvas} class="w-full h-[300px]"></canvas>