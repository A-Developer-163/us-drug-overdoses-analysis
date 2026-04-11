<script lang="ts">
	import { onMount } from 'svelte';
	import { fetchFatalities, fetchFatality, type DrugFatality } from '$lib/api';

	// Example 1 – load the whole list
	let fatalityList: DrugFatality[] = [];
	let listError: string | null = null;

	onMount(async () => {
		try {
			fatalityList = await fetchFatalities();
		} catch (e) {
			listError = (e as Error).message;
		}
	});

	// Example 2 – load a single record (maybe via a route param)
	export let fatalityId: string | number;
	let singleFatality: DrugFatality | null = null;
	let singleError: string | null = null;

	$: if (fatalityId) {
		(async () => {
			try {
				singleFatality = await fetchFatality(fatalityId);
				singleError = null;
			} catch (e) {
				singleFatality = null;
				singleError = (e as Error).message;
			}
		})();
	}
</script>

{#if listError}
	<p class="error">❌ {listError}</p>
{:else}
	<ul>
		{#each fatalityList as f}
			<li>{f.fatality_id}</li>
		{/each}
	</ul>
{/if}

{#if fatalityId}
	{#if singleError}
		<p class="error">❌ {singleError}</p>
	{:else if singleFatality}
		<h2>Fatality #{singleFatality.fatality_id}</h2>
		<!-- render whatever fields you have -->
		<pre>{JSON.stringify(singleFatality, null, 2)}</pre>
	{/if}
{/if}
