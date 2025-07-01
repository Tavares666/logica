// Detecta o tema do usuário e ajusta automaticamente
function detectTheme() {
  const prefersDarkScheme = window.matchMedia("(prefers-color-scheme: dark)");
  if (prefersDarkScheme.matches) {
      document.documentElement.setAttribute("data-theme", "dark");
  } else {
      document.documentElement.setAttribute("data-theme", "light");
  }
}

// Chamada da função ao carregar a página
detectTheme();
