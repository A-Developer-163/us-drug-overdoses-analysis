<script>
  import { onMount } from 'svelte';
  import RegionalTrendChart from '$lib/components/visualisations/RegionalTrendChart.svelte';
  import { json } from '@sveltejs/kit';

  // State to hold the API data
  let regionalData = {};
  let loading = true;
  let error = null;

  onMount(async () => {
    try {
     
      console.log("Fetching from: /api/v1/dashboard/regions");

      const response = await fetch('/api/v1/dashboard/regions');
      
      
      if (!response.ok) {
        throw new Error(`Server responded with ${response.status}`);
      }

      regionalData = await response.json();
      console.log(regionalData)
    } catch (err) {
      console.error(err);
      error = err.message;
    } finally {
      loading = false;
      
    }
  });
</script>

<div class="max-w-7xl mx-auto p-6 font-sans">
  <h1 class="text-3xl font-bold mb-2 text-gray-900">US Regional Analysis</h1>
  <p class="text-gray-600 mb-6">Trends aggregated by US Census Region.</p>

  {#if loading}
    <div class="p-10 text-center bg-white rounded-lg shadow-sm">
      <p class="text-gray-500">Loading regional data...</p>
    </div>

  {:else if error}
    <div class="p-10 text-center bg-white rounded-lg shadow-sm">
      <p class="text-red-600 font-bold">Error: {error}</p>
      <p class="text-gray-600 mt-2">Check the console (F12) for more details.</p>
      <p class="text-sm text-gray-400 mt-1">Ensure the backend is running on port 3000.</p>
    </div>

  {:else}
    <div class="grid grid-cols-1 gap-5 mb-5">
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Death Trend by Region</h2>
        <RegionalTrendChart data={regionalData.regionalTrend} />
      </div>
    </div>
  {/if}
</div>