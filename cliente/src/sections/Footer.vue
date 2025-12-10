<script setup></script>
<template>
	<footer class="pt-10 text-white pb-4 footer-fade-in relative">
		<div
			class="w-full max-w-2xl mx-auto p-4 flex flex-col gap-4 md:gap-0 md:flex-row justify-between items-center">
			<a href="/" class="footer-logo"> Kevin </a>

			<nav>
				<ul class="flex flex-wrap gap-4 md:gap-6 justify-center items-center">
					<li class="footer-link-item" style="animation-delay: 0.1s">
						<a
							class="hover:text-yellow-300 transition-all duration-300 relative footer-link"
							href="/privacidad"
							>Privacidad</a
						>
					</li>
					<li class="footer-link-item" style="animation-delay: 0.2s">
						<a
							class="hover:text-yellow-300 transition-all duration-300 relative footer-link"
							href="/aviso-legal"
							>Aviso Legal</a
						>
					</li>
					<li class="footer-link-item" style="animation-delay: 0.3s">
						<a
							class="hover:text-yellow-300 transition-all duration-300 relative footer-link"
							href="/bases-legales"
							>Bases Legales</a
						>
					</li>
					<li class="footer-link-item" style="animation-delay: 0.4s">
						<a
							class="hover:text-yellow-300 transition-all duration-300 relative footer-link"
							href="/politica-de-cookies"
							>Política de Cookies</a
						>
					</li>
				</ul>
			</nav>
		</div>

		<div class="text-center footer-copyright text-yellow-200">
			<small
				class="hover:text-yellow-300 transition-colors duration-300"
				role="contentinfo"
				aria-label="Todos los derechos reservados para Salad Brands"
				aria-live="off"
				>© 2025 design by elkevin_ecu ·
				<a class="hover:underline" href="mailto:hola@bigibai.com"
					>Frontend: Vue.js 3 + Tailwind CSS | Backend: Flask API (Python)</a
				>
			</small>
		</div>
	</footer>
</template>
<style>
footer {
	background: linear-gradient(
		to bottom,
		transparent 0%,
		rgba(0, 0, 0, 0.6) 50%,
		rgba(0, 0, 0, 0.95) 100%
	);
}
.footer-link-item {
	animation: slideInLeft 0.5s ease-out backwards;
}

.footer-link::after {
	content: "";
	position: absolute;
	bottom: -2px;
	left: 0;
	width: 0;
	height: 2px;
	background: linear-gradient(90deg, #f8b134, #ffd700);
	transition: width 0.3s ease;
}

.footer-link:hover::after {
	width: 100%;
}
</style>
