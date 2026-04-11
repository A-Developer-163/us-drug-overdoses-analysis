<script lang="ts">
	import NavBar from '$lib/components/NavBar.svelte';
	import Footer from '$lib/components/Footer.svelte';
	let { children } = $props();
</script>

<div class="app">
	<NavBar />

	<main>
		{@render children()}
	</main>

	<Footer />
</div>
