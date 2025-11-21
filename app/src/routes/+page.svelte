<script lang="ts">
	import NavVisButtons from "$lib/components/NavVisButtons.svelte";
	const navItems = [{ title: "Geographical Location",href: "/vis/by-geographical-location"},
		{ title: "Death Statistics",href: "/vis/by-death-statistics"},
				{ title: "Date overtime",href: "/vis/by-date"}
	]
</script>

<svelte:head>
	<title>Home</title>
	<meta name="description" content="Svelte demo app" />
</svelte:head>

<section>
	<h1>
		

		to your new<br />SvelteKit app
	</h1>
	<div>
		<h2> View Accidental drug death data by: </h2>
		<div>
			{#each navItems as item }
				<NavVisButtons href={item.href} title={item.title} />
			{/each}
		</div>
	</div>

</section>

