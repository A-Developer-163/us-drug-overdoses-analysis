<script>
  import { onMount } from 'svelte';


  import Top5Substances from '$lib/components/visualisations/Top5Substances.svelte';
  import CommonCombinations from '$lib/components/visualisations/CommonCombinations.svelte';
  import LoadingSpinner from '$lib/components/LoadingSpinner.svelte';

  // State to hold the API data
  let dashboardData = {};
  let loading = true;
  let error = null;

  onMount(async () => {
    try {
      const response = await fetch('/api/v1/dashboard/substances');

      if (!response.ok) {
        throw new Error(`Server responded with ${response.status}`);
      }

      dashboardData = await response.json();
    } catch (err) {
      console.error(err);
      error = err.message;
    } finally {
      loading = false;
    }
  });
</script>

<div class="max-w-7xl mx-auto p-6 font-sans">
  <h1 class="text-3xl font-bold mb-2 text-gray-900">Substance Analysis</h1>
  <p class="text-gray-600 mb-6">A Deep dive into most detected drugs and their fatal combinations.</p>

  <!-- LOADING STATE -->
  {#if loading}
    <LoadingSpinner message="Loading substance data..." />

  {:else if error}
    <div class="p-10 text-center bg-white rounded-lg shadow-sm">
      <p class="text-red-600 font-bold text-lg">Error loading data</p>
      <p class="text-gray-600 mt-2">{error}</p>
      <p class="text-sm text-gray-400 mt-1">Check the console (F12) for more details.</p>
    </div>

  <!-- DATA STATE -->
  {:else}
    
    <!-- ROW 1: The Top Drivers -->
    <div class="grid grid-cols-1 mb-5">
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Top 5 Detected Substances</h2>
        <p class="text-xs text-gray-500 mb-4">
          The most frequently found drugs in toxicology reports.
        </p>
        <!-- We pass the specific 'top5Substances' array -->
        <Top5Substances data={dashboardData.top5Substances} />
      </div>
    </div>

    <!-- ROW 2: The Danger of Mixing -->
    <div class="grid grid-cols-1 mb-5">
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Most Fatal Drug Combinations</h2>
        <p class="text-xs text-gray-500 mb-4">
          Larger bubbles indicate combinations found most frequently together.
        </p>
      
        <CommonCombinations data={dashboardData.commonCombinations} />
      </div>
    </div>

  {/if}
</div>