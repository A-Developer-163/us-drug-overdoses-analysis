<script lang="ts">
	import NavVisButtons from '$lib/components/NavVisButtons.svelte';
	import { title } from 'process';
	const navItems = [
		{ title: 'US Regions', href: '/vis/by-US-Region' },
		{ title: 'Statistics by Substances', href: '/vis/by-substances' },
		{ title: 'Demographics statistics', href: '/vis/by-demographics' }
	];

	const researchQ = [
		{ title: 'Dummy 1', href: 'Link/to/vis' },
		{ title: 'Dummy 1', href: 'Link/to/vis' },
		{ title: 'Dummy 2', href: 'Link/to/vis' },
		{ title: 'Dummy 3', href: 'Link/to/vis' },
		{ title: 'Dummy 4', href: 'Link/to/vis' },
		{ title: 'Dummy 5', href: 'Link/to/vis' }
	];
</script>

<svelte:head>
	<title>Home</title>
	<meta name="description" content="Svelte demo app" />
</svelte:head>

<section>
	<h1>
		Interactivitely View CDC data from : <a href="">link</a>
	</h1>
	<div>
		<h2>View Accidental drug death data by:</h2>
		<div>
			{#each navItems as item}
				<NavVisButtons href={item.href} title={item.title} />
			{/each}
		</div>
	</div>

	<div>
		<h2>View research questions</h2>
		<ul>
			{#each researchQ as item}
				<li><a href={item.href}> {item.title}</a></li>
			{/each}
		</ul>
	</div>
</section>
