<script setup>
import { ref } from "vue";

// *******************************************************************
// NOTA IMPORTANTE: Asegúrate de que el servidor Flask esté corriendo
// en esta URL antes de probar la aplicación.
// *******************************************************************
const API_URL = "http://127.0.0.1:5000/api/general_probability";

// --- 1. ESTADO REACTIVO (Variables de la Distribución) ---
const mu = ref(18.7);
const sigma = ref(5.0);
const x = ref(21.0);
const x1 = ref(15.0);
const x2 = ref(25.0);

// --- 2. ESTADO DE LA INTERFAZ Y RESULTADOS ---
const calcType = ref("less_than"); // Tipo de límite único
const isRange = ref(false); // ¿Estamos en modo Rango?
const result = ref(null); // Almacena la respuesta JSON de Flask
const error = ref(null); // Almacena errores
const loading = ref(false); // Estado de carga para el botón

// --- 3. LÓGICA DE COMUNICACIÓN CON LA API ---
const handleSubmit = async () => {
	// Resetear estados
	error.value = null;
	result.value = null;
	loading.value = true;

	// Construir el cuerpo de la petición JSON
	let requestBody = { mu: mu.value, sigma: sigma.value };

	if (isRange.value) {
		// Caso Rango
		if (x1.value === null || x2.value === null) {
			error.value = "Debe especificar ambos límites (x1 y x2).";
			loading.value = false;
			return;
		}
		requestBody = { ...requestBody, x1: x1.value, x2: x2.value };
	} else {
		// Caso Límite Único
		if (x.value === null) {
			error.value = "Debe especificar el valor de corte 'x'.";
			loading.value = false;
			return;
		}
		requestBody = { ...requestBody, x: x.value, type: calcType.value };
	}

	// Llamada a la API de Flask (fetch)
	try {
		const response = await fetch(API_URL, {
			method: "POST",
			headers: { "Content-Type": "application/json" },
			body: JSON.stringify(requestBody),
		});

		const data = await response.json();

		if (response.ok) {
			result.value = data;
		} else {
			// Capturar errores devueltos por Flask (ej: sigma <= 0)
			error.value = data.error || "Ocurrió un error en el servidor de Flask.";
		}
	} catch (err) {
		// Capturar errores de red/conexión
		error.value = "Error de conexión con el servidor. ¿Está Flask corriendo?";
	} finally {
		loading.value = false;
	}
};
</script>

<template>
	<div
		id="container"
		class="relative w-full min-h-screen pt-12 pb-20 bg-gray-50">
		<main class="relative z-10 max-w-5xl mx-auto p-4 sm:p-6">
			<section
				id="hero"
				class="text-center mb-10 p-6 bg-white shadow-xl rounded-lg">
				<h1 class="text-4xl font-extrabold text-gray-900 leading-tight">
					Calculadora de Distribución Normal
				</h1>
				<p class="mt-2 text-lg text-gray-500">
					Implementación del Método de Simpson (API Flask)
				</p>
				<section
					id="links"
					class="mt-4 flex justify-center space-x-4"></section>
			</section>

			<form
				@submit.prevent="handleSubmit"
				class="p-8 bg-white shadow-2xl rounded-xl max-w-xl mx-auto space-y-6 border border-indigo-200">
				<h2 class="text-2xl font-bold text-indigo-700">
					Parámetros $\mu$ y $\sigma$
				</h2>

				<div class="grid grid-cols-2 gap-4">
					<input
						type="number"
						step="any"
						v-model.number="mu"
						required
						placeholder="Media (μ)"
						class="p-3 border rounded-md focus:ring-indigo-500" />
					<input
						type="number"
						step="any"
						v-model.number="sigma"
						required
						placeholder="Desv. Estándar (σ)"
						class="p-3 border rounded-md focus:ring-indigo-500" />
				</div>

				<div class="flex items-center space-x-6 pt-3 border-t border-gray-200">
					<span class="text-base font-semibold text-gray-800"
						>Tipo de Cálculo:</span
					>
					<label class="flex items-center space-x-2">
						<input
							type="radio"
							:checked="!isRange"
							@change="isRange = false"
							class="text-indigo-600" />
						<span>Límite Único</span>
					</label>
					<label class="flex items-center space-x-2">
						<input
							type="radio"
							:checked="isRange"
							@change="isRange = true"
							class="text-indigo-600" />
						<span>Rango</span>
					</label>
				</div>

				<div v-if="isRange" class="grid grid-cols-2 gap-4">
					<input
						type="number"
						step="any"
						v-model.number="x1"
						placeholder="Límite Inferior (x1)"
						class="p-3 border rounded-md" />
					<input
						type="number"
						step="any"
						v-model.number="x2"
						placeholder="Límite Superior (x2)"
						class="p-3 border rounded-md" />
				</div>
				<div v-else class="grid grid-cols-2 gap-4">
					<input
						type="number"
						step="any"
						v-model.number="x"
						placeholder="Valor de Corte (x)"
						class="p-3 border rounded-md" />
					<select v-model="calcType" class="p-3 border rounded-md bg-white">
						<option value="less_than">P($X \le x$)</option>
						<option value="greater_than">P($X \ge x$)</option>
					</select>
				</div>

				<button
					type="submit"
					:disabled="loading"
					class="w-full py-3 bg-indigo-600 text-white font-semibold rounded-lg hover:bg-indigo-700 disabled:opacity-50 transition">
					{{ loading ? "Calculando..." : "Obtener Probabilidad con Simpson" }}
				</button>

				<div
					v-if="error"
					class="p-3 bg-red-100 text-red-700 border border-red-400 rounded-md text-sm">
					{{ error }}
				</div>

				<div
					v-if="result"
					class="p-4 bg-green-50 border border-green-200 rounded-md space-y-2">
					<h3 class="text-xl font-bold text-green-700">Resultado</h3>

					<div v-if="result.type === 'single_limit'">
						<p class="font-semibold text-gray-800">
							Estandarización Z:
							<span class="font-mono bg-gray-100 px-2 py-0.5 rounded text-lg">{{
								result.z_score
							}}</span>
						</p>
						<p class="text-4xl font-extrabold text-indigo-800 pt-2">
							P = {{ result.probability }}
						</p>
					</div>
					<div v-else>
						<p class="font-semibold text-gray-800">
							Z-Scores: $Z_1$={{ result.z1_score }}, $Z_2$={{ result.z2_score }}
						</p>
						<p class="text-4xl font-extrabold text-indigo-800 pt-2">
							P = {{ result["P(x1 <= X <= x2)"] }}
						</p>
					</div>
				</div>
			</form>
		</main>
		<footer
			class="relative z-10 max-w-5xl mx-auto mt-12 text-center text-gray-400">
			Implementación Numérica (Método Simpson) - Vue 3 + Flask API
		</footer>
	</div>
</template>
