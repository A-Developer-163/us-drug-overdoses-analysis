<script>
  import { onMount } from 'svelte';

  import MonthlyTrend from '$lib/components/visualisations/MonthlyTrend.svelte';
  import SeasonalTrend from '$lib/components/visualisations/SeasonalTrend.svelte';
  import StateBreakdown from '$lib/components/visualisations/StateBreakdown.svelte';
  import TopAgeGroup from '$lib/components/visualisations/TopAgeGroup.svelte';
  import PolysubstanceMap from '$lib/components/visualisations/PolysubstanceMap.svelte';
  import TopComorbidities from '$lib/components/visualisations/TopComorbidities.svelte';
  import LoadingSpinner from '$lib/components/LoadingSpinner.svelte';

  // State to hold the API data
  let dashboardData = {};
  let loading = true;
  let error = null;

  onMount(async () => {
    try {
      const response = await fetch('/api/v1/dashboard/demographics');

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
  <h1 class="text-3xl font-bold mb-2 text-gray-900">Demographics & Trends</h1>
  <p class="text-gray-600 mb-6">Analysis of victims, locations, and time-based patterns.</p>

  <!-- LOADING STATE -->
  {#if loading}
    <LoadingSpinner message="Loading demographics data..." />

  {:else if error}
    <div class="p-10 text-center bg-white rounded-lg shadow-sm">
      <p class="text-red-600 font-bold text-lg">Error loading data</p>
      <p class="text-gray-600 mt-2">{error}</p>
      <p class="text-sm text-gray-400 mt-1">Check the console (F12) for more details.</p>
    </div>

  {:else}
    
    <!-- ROW 1: The Big Picture (Time) -->
    <div class="grid grid-cols-1 mb-5">
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">National Fatality Trend</h2>
        
        <MonthlyTrend data={dashboardData.monthlyTrend} />
      </div>
    </div>

    <!-- ROW 2: High Level Stats & Geography -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-5 mb-5">
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Primary Age Group</h2>
        <!-- FIX: Pass only the specific object/array -->
        <TopAgeGroup data={dashboardData.topAgeGroup} />
      </div>
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Seasonal Impact</h2>
        <SeasonalTrend data={dashboardData.seasonalTrend} />
      </div>
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Top Comorbidities</h2>
        <TopComorbidities data={dashboardData.topComorbidities} />
      </div>
    </div>

    <!-- ROW 3: Geography & Complexity -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-5 mb-5">
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Geographic Distribution</h2>
        <p class="text-xs text-gray-500 mb-4">Deaths per State</p>
        <StateBreakdown data={dashboardData.stateStats} />
      </div>
      <div class="bg-white rounded-lg shadow-sm border border-gray-100 p-4 flex flex-col">
        <h2 class="text-xl font-semibold text-gray-800 mt-0 mb-4">Complexity by Demographic</h2>
        <p class="text-xs text-gray-500 mb-4">Average number of drugs involved per death</p>
        <PolysubstanceMap data={dashboardData.polysubstanceDemographics} />
      </div>
    </div>

  {/if}
</div>