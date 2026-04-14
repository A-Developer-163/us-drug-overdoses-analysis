<script>
	export let message = 'Loading...';
</script>

<div class="flex flex-col items-center justify-center p-10 bg-white rounded-lg shadow-sm">
	<div class="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mb-4"></div>
	<p class="text-gray-600 font-medium">{message}</p>
	<p class="text-gray-400 text-sm mt-2">Please wait while we fetch the data</p>
</div>
