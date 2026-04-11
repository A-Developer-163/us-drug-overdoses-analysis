<script>
</script>

<div class="max-w-6xl mx-auto px-5 py-10 font-sans text-gray-800">
  
  <!-- HERO / TITLE SECTION -->
  <header class="text-center mb-12 animate-[fadeIn_0.8s_ease-in]">
    <h1 class="text-4xl font-extrabold mb-3 text-gray-900">Accidental Drug Fatality Analytics</h1>
    <p class="text-xl text-gray-500">The visualisation of mortality trends, demographics, and substance correlations.</p>
  </header>

  <!-- DATA SOURCE INFO CARD -->
  <section class="bg-gray-100 border-l-[5px] border-gray-500 p-6 rounded-lg mb-12 leading-relaxed shadow-sm">
    <h2 class="mt-0 text-xl font-semibold text-gray-800 mb-3">📊 About the Data</h2>
    <p class="mb-3 text-gray-700">
      This dashboard visualizes data sourced from the <strong class="text-gray-900"> <a href="https://catalog.data.gov/dataset/accidental-drug-related-deaths-2012-2018"> CDC: Accidental Drug Related Deaths 2012-2024 </a> </strong> dataset.
    
    </p>
    <p class="text-sm text-gray-500 italic">
      Technologies: SvelteKit, Express.js, MySQL, D3.js (Canvas).
    </p>
  </section>

  <!-- NAVIGATION / DASHBOARD LINKS -->
  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
    
    <!-- Card 1: Demographics -->
    <a href="/vis/demographics" class="group bg-white border border-gray-200 rounded-xl p-8 text-current transition-all duration-300 relative shadow-sm hover:shadow-lg hover:-translate-y-1 hover:border-blue-500 flex flex-col h-full">
      <div class="text-5xl mb-4">👥</div>
      <h3 class="my-0 mb-3 text-gray-900 text-2xl font-bold group-hover:text-blue-600 transition-colors">Demographics</h3>
      <p class="mb-5 text-gray-500 flex-grow">Analyze victim profiles, age groups, seasonal trends, and state-level distribution.</p>
      <div class="text-xl text-blue-500 text-right font-bold group-hover:translate-x-1 transition-transform">→</div>
    </a>

    <!-- Card 2: Substances -->
    <a href="/vis/substances" class="group bg-white border border-gray-200 rounded-xl p-8 text-current transition-all duration-300 relative shadow-sm hover:shadow-lg hover:-translate-y-1 hover:border-blue-500 flex flex-col h-full">
      <div class="text-5xl mb-4">💊</div>
      <h3 class="my-0 mb-3 text-gray-900 text-2xl font-bold group-hover:text-blue-600 transition-colors">Substance Analysis</h3>
      <p class="mb-5 text-gray-500 flex-grow">Explore the most common drugs found, fatal combinations, and polysubstance trends.</p>
      <div class="text-xl text-blue-500 text-right font-bold group-hover:translate-x-1 transition-transform">→</div>
    </a>

    <!-- Card 3: Regions -->
    <a href="/vis/regions" class="group bg-white border border-gray-200 rounded-xl p-8 text-current transition-all duration-300 relative shadow-sm hover:shadow-lg hover:-translate-y-1 hover:border-blue-500 flex flex-col h-full">
      <div class="text-5xl mb-4">🗺️</div>
      <h3 class="my-0 mb-3 text-gray-900 text-2xl font-bold group-hover:text-blue-600 transition-colors">Regional Trends</h3>
      <p class="mb-5 text-gray-500 flex-grow">Compare fatality rates across Northeast, Midwest, South, and West census regions.</p>
      <div class="text-xl text-blue-500 text-right font-bold group-hover:translate-x-1 transition-transform">→</div>
    </a>

  </div>
</div>

<style>
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
  }
</style>