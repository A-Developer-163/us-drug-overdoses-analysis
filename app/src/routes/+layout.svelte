<script>
	import favicon from '$lib/assets/favicon.svg';
	import '../app.css';
	import Navbar from '$lib/components/Navbar.svelte';
	let { children } = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>
<Navbar />
<div class="pt-20 pb-10 min-h-screen bg-gray-50 font-sans text-gray-800">
{@render children()}
</div>