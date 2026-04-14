<script>
  // 1. Import SvelteKit's navigation helper
  import { goto } from '$app/navigation';

  // 2. Define state for the mobile menu
  let menuOpen = false;

  // 3. Create functions to handle events
  function handleNavigation(path) {
    menuOpen = false; // Close menu on click
    goto(path);       // Navigate using SvelteKit
  }

  function toggleMenu() {
    menuOpen = !menuOpen;
  }
</script>

<nav class="fixed top-0 w-full bg-white border-b border-gray-200 z-50 h-16 flex justify-between items-center px-6">
  
  <!-- Logo -->
  <!-- Note: Use on:click={...} instead of onclick="..." -->
  <div class="font-bold text-xl cursor-pointer hover:text-blue-600" on:click={() => handleNavigation('/')}>
    DataViz<span class="text-blue-600">Core</span>
  </div>

  <!-- Mobile Menu Button -->
  <button class="md:hidden text-gray-600" on:click={toggleMenu}>
    {#if menuOpen}
        ✕ <!-- Close icon if open -->
    {:else}
        ☰ <!-- Hamburger if closed -->
    {/if}
  </button>

  <!-- Navigation Links -->
  <!-- 
       class:hidden={!menuOpen} dynamically toggles the 'hidden' class 
       based on the 'menuOpen' variable.
  -->
  <ul 
    class="hidden md:flex gap-6 items-center bg-white md:bg-transparent absolute md:static top-16 left-0 w-full md:w-auto border-t md:border-0 p-4 md:p-0 shadow-md md:shadow-none {menuOpen ? '' : 'hidden'}"
  >
    <li class="cursor-pointer text-gray-500 hover:text-blue-600" on:click={() => handleNavigation('/')}>
      Home
    </li>
    <li class="cursor-pointer text-gray-500 hover:text-blue-600" on:click={() => handleNavigation('/vis/demographics')}>
      Demographics
    </li>
    <li class="cursor-pointer text-gray-500 hover:text-blue-600" on:click={() => handleNavigation('/vis/substances')}>
      Substances
    </li>
    <li class="cursor-pointer text-gray-500 hover:text-blue-600" on:click={() => handleNavigation('/vis/regions')}>
      Regions
    </li>
  </ul>
</nav>

